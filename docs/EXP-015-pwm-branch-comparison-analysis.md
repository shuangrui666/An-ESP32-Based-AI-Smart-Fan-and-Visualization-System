# EXP-015: PWM 控制代码分支对比分析

**实验日期**: 2026-11-28  
**实验目标**: 对比 `review/pwm-fix-2026-11-25` 和 `fix/pwm-error-handling-2026-11-27` 两个分支的代码差异，确定最终实施方案  
**关联实验**: EXP-013 (Flask 后端指令队列开发), EXP-014 (PWM 五档位实机测试)

---

## 一、执行摘要

经过完整代码审查，**版本 A (`review/pwm-fix-2026-11-25`) 明显优于版本 B**，理由如下：

1. ✅ **完整的错误处理机制**：检查所有 `ledcWrite()` 返回值
2. ✅ **状态一致性保障**：使用 `_pendingDuty` 机制，失败时不更新内部状态
3. ✅ **故障恢复能力**：3 次重试失败后进入 `PWM_ERROR` 状态，提供 `resetPwmError()` 接口
4. ✅ **清晰的错误传播**：返回值和状态码让调用方感知失败

**版本 B 是版本 A 的简化/回退版本**，没有任何额外改进。

---

## 二、核心差异总览

| 对比项 | 版本 A (review/pwm-fix-2026-11-25) | 版本 B (fix/pwm-error-handling-2026-11-27) |
|--------|-----------------------------------|-------------------------------------------|
| **PWM 错误处理** | ✅ 完整重试机制（3 次阈值） | ❌ 无错误处理 |
| **状态枚举** | 5 种（含 `PWM_ERROR`） | 4 种（无 `PWM_ERROR`） |
| **成员变量** | 12 个（含 `_pendingDuty`、`_retryPending`、`_pwmErrorCount`） | 9 个（简化版） |
| **`_updatePWM()` 返回值** | `bool`（成功/失败） | `void`（无返回） |
| **软启动错误处理** | ✅ 失败重试，保存 `_pendingDuty` | ❌ 直接写入，无失败处理 |
| **软停止错误处理** | ✅ 失败重试，保存 `_pendingDuty` | ❌ 直接写入，无失败处理 |
| **推荐度** | ⭐⭐⭐⭐⭐ | ⭐⭐ |

---

## 三、详细代码差异

### 3.1 头文件差异

**版本 A 新增内容：**

```cpp
// PWM 失败阈值
#define MAX_PWM_ERRORS 3  // 连续失败 3 次进入故障状态

enum class FanState {
    IDLE,
    SOFT_START,
    RUNNING,
    SOFT_STOP,
    PWM_ERROR       // ← 新增：PWM 故障状态
};

// 成员变量新增
int _pendingDuty;        // 待写入占空比（PWM 失败时保存）
bool _retryPending;      // 待重试标记
uint8_t _pwmErrorCount;  // PWM 连续失败计数器
int _startDuty;          // 软启动起始占空比

// 方法新增
void resetPwmError();    // 重置 PWM 错误状态

// _updatePWM 返回值改变
bool _updatePWM();       // ← 改为返回 bool
```

### 3.2 `_updatePWM()` 函数差异

| 方面 | 版本 A | 版本 B |
|------|-------|-------|
| **错误检测** | ✅ 检查 `ledcWrite()` 返回值 | ❌ 忽略返回值 |
| **错误传播** | ✅ 返回 `bool` 给调用方 | ❌ 无法感知失败 |
| **初始化失败** | ✅ 返回 `false` | ❌ 静默失败 |
| **可靠性** | 高（可捕获硬件故障） | 低（无法发现失败） |

### 3.3 软启动/软停止差异

**版本 A 的关键改进：**

```cpp
// 1. 优先处理待重试
if (_retryPending) {
    if (!_updatePWM()) {
        _pwmErrorCount++;
        return;  // ← 不更新状态，下次重试
    }
    _retryPending = false;
}

// 2. 从成功值开始计算
int startDuty = _currentDuty;  // ← 而不是从理论值推算
_pendingDuty = newDuty;
if (!_updatePWM()) {
    _retryPending = true;
    _pwmErrorCount++;
    return;
}
_currentDuty = _pendingDuty;
```

**版本 B 的问题：**
- 即使 PWM 写入失败也会更新 `_currentDuty`，导致**软件状态与硬件不一致**
- 线性插值从理论值推算，可能产生占空比跳变

---

## 四、关键问题验证

### 4.1 重试机制是否会造成死循环？

**答案：不会。**

**理由：**
1. ✅ **有限重试次数**：`_pwmErrorCount` 计数器，达到 `MAX_PWM_ERRORS=3` 后进入 `PWM_ERROR` 状态
2. ✅ **状态隔离**：进入 `PWM_ERROR` 状态后，`update()` 不再执行软启动/软停止逻辑
3. ✅ **手动恢复**：需要调用 `resetPwmError()` 或 `setGear()` 才能退出故障状态
4. ✅ **无递归调用**：重试逻辑在 `update()` 的同一层级

### 4.2 返回值和错误传播是否合理？

**答案：完全合理。**

| 函数 | 返回值 | 错误传播 |
|------|--------|---------|
| `_updatePWM()` | `bool` | 直接返回 `false` |
| `setGear()` | `bool` | 失败时返回 `false`，设置 `_retryPending` |
| `_handleSoftStart()` | `void` | 失败时 `return`，不更新状态 |
| `_handleSoftStop()` | `void` | 失败时 `return`，不更新状态 |

### 4.3 安全行为验证

| 场景 | 版本 A | 版本 B |
|------|-------|-------|
| **`begin()` 初始化失败** | ✅ 返回 `false`，后续操作全部失败 | ✅ 返回 `false`，但 `_updatePWM()` 静默返回 |
| **`ledcWrite()` 失败** | ✅ 返回 `false`，累计错误计数，达阈值进入 `PWM_ERROR` | ❌ 忽略失败，状态不一致 |
| **ESP32 重启** | ✅ `begin()` 重新初始化，从 `IDLE` 状态开始 | ✅ 同上 |
| **GPIO 被占用** | ✅ `ledcAttach()` 失败，返回 `false` | ✅ 同上 |

---

## 五、测试证据

| 测试项目 | 版本 A | 版本 B | 测试证据 |
|---------|-------|-------|---------|
| **PWM 五档硬件测试** | ❓ 未明确 | ✅ EXP-014 已测试 | `EXP-014-01-pwm-five-gear-hardware-test.md` |
| **PWM 错误重试** | ❓ 未测试 | ❌ 无此功能 | 无测试证据 |
| **软启动/软停止** | ✅ 已实现 | ✅ 已实现 | EXP-014 记录 |
| **`ledcWrite()` 失败处理** | ✅ 代码实现 | ❌ 无实现 | 代码审查 |

**结论：**
- 版本 A 的**重试机制仅有代码依据，尚无实测证据**
- 版本 B 的简化版本经过了 EXP-014 的五档测试，但**未覆盖错误场景**

---

## 六、合并建议

### 6.1 推荐方案

**使用版本 A (`review/pwm-fix-2026-11-25`) 作为主分支代码**

### 6.2 潜在冲突

1. `src/control/fan_controller.cpp` - 版本 A 完整，main 无此文件
2. `src/control/fan_controller.h` - 版本 A 完整，main 无此文件
3. `src/main.cpp` - 需要确认是否已集成 `fan_controller` 的调用

### 6.3 测试项目建议

**已完成：**
- ✅ PWM 五档风速测试（EXP-014）
- ✅ 软启动/软停止功能测试（EXP-014）

**待补充：**
- ⚠️ 模拟 PWM 写入失败（如断开 GPIO），验证重试机制
- ⚠️ 连续失败 3 次，验证 `PWM_ERROR` 状态进入
- ⚠️ 调用 `resetPwmError()`，验证故障恢复
- ⚠️ 快速连续调用 `setGear()`，验证状态一致性

---

## 七、结论

### 7.1 哪个版本更可靠？

**版本 A 更可靠**，理由：
1. ✅ 完整的错误检测（检查所有 `ledcWrite()` 返回值）
2. ✅ 状态一致性保障（使用 `_pendingDuty` 机制）
3. ✅ 故障恢复能力（3 次重试失败后进入 `PWM_ERROR`）
4. ✅ 清晰的错误传播（返回值和状态码）

### 7.2 版本 B 是否有值得保留的改进？

**答案：无。** 版本 B 是版本 A 的简化版本，没有任何额外改进。

### 7.3 最终建议

**推荐方案：使用版本 A (`review/pwm-fix-2026-11-25`) 作为主实现。**

**下一步：**
1. 将版本 A 合并到 `main` 分支
2. 补充 PWM 错误场景的硬件测试
3. 考虑添加错误注入测试框架

---

**实验记录者**: AI Assistant  
**审核状态**: 待硬件验证（错误场景）  
**关联文档**: 
- `smartfan2-fan-controller-verification.md`
- `smartfan2-pwm-branch-comparison.md`
- `EXP-014-01-pwm-five-gear-hardware-test.md`
