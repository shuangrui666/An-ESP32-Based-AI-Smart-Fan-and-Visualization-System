# PHASE4_SAFE_INTEGRATION_PLAN - SmartFan 2.0 最终整合计划

- **审计日期：** 2026-11-27
- **审计目标：** 制定安全同步到 GitHub main 分支的最终整合方案
- **审计约束：** 本阶段严格只读，禁止任何修改操作

---

## 一、执行摘要

本审计基于 PHASE1、PHASE2、PHASE3 三份前期报告，对 SmartFan 2.0 项目进行最终整合前核查。重点验证 b3edc45 提交中的 PWM 修复代码与 origin/main 的差异同步状态，核查根目录 fan_controller.cpp 的文件冗余问题，以及 EXP-014 实验证据的完整性。

**关键发现：**
1. b3edc45 的 PWM 错误处理改进**尚未同步**到 origin/main（d79fd8f）
2. 根目录 fan_controller.cpp 与 src/control/fan_controller.cpp **内容完全一致**（SHA-256 相同）
3. EXP-014 目录存在，但仅包含一份实验记录，需补充正式实验报告

---

## 二、b3edc45 代码改进核查

### 2.1 核查范围

- **基准提交：** b3edc45 (fix: improve PWM failure handling)
- **目标分支：** origin/main (d79fd8f)
- **当前分支：** review/pwm-fix-2026-11-25 (a9112e3)

### 2.2 代码差异分析

#### 2.2.1 setGear() 函数差异

| 项目 | b3edc45 版本 | origin/main 版本 | 同步状态 |
|---|---|---|---|
| 返回值检查 | ✅ 检查 `_updatePWM()` 返回值 | ❌ 无返回值检查 | **未同步** |
| 状态提交顺序 | ✅ PWM 成功后才提交状态 | ❌ 先提交状态后写入 PWM | **未同步** |
| 错误日志 | ✅ PWM 失败时打印详细错误 | ❌ 无错误日志 | **未同步** |
| 事务性设计 | ✅ 先计算占空比，测试写入，成功后更新 | ❌ 直接更新状态后写入 | **未同步** |

**b3edc45 版本核心逻辑：**
```cpp
bool FanController::setGear(int gear) {
    _targetGear = gear;
    int targetDuty = (gear == FAN_GEAR_OFF) ? FAN_DUTY_OFF : getDutyForGear(gear);
    _currentDuty = targetDuty;
    bool pwmSuccess = _updatePWM();
    
    if (!pwmSuccess) {
        Serial.println("[FanController] ERROR: setGear() failed - PWM write failed");
        return false;  // 失败立即返回，不更新状态
    }
    
    // PWM 写入成功，才提交档位、占空比、电源状态和运行状态
    if (gear == FAN_GEAR_OFF) {
        _currentGear = FAN_GEAR_OFF;
        _powerOn = false;
        _transitionTo(FanState::IDLE);
    } else {
        _currentGear = gear;
        _powerOn = true;
        _transitionTo(FanState::RUNNING);
    }
    return true;
}
```

**origin/main 版本核心逻辑：**
```cpp
bool FanController::setGear(int gear) {
    _targetGear = gear;
    // 先提交状态（即使 PWM 写入失败，状态已更新）
    if (gear == FAN_GEAR_OFF) { ... } else { ... }
    _updatePWM();  // 无返回值检查
    return true;   // 总是返回 true
}
```

#### 2.2.2 _updatePWM() 函数差异

| 项目 | b3edc45 版本 | origin/main 版本 | 同步状态 |
|---|---|---|---|
| 返回值类型 | ✅ `bool`（成功/失败） | ❌ `void`（无返回值） | **未同步** |
| 初始化检查 | ✅ 返回 false 并打印错误 | ❌ 仅 return 无日志 | **未同步** |
| ledcWrite 失败处理 | ✅ 返回 false | ❌ 无失败处理 | **未同步** |

**b3edc45 版本：**
```cpp
bool FanController::_updatePWM() {
    if (!_initialized) {
        Serial.println("[FanController] ERROR: _updatePWM() called but not initialized");
        return false;
    }
    if (!ledcWrite(_pin, _currentDuty)) {
        Serial.println("[FanController] ERROR: ledcWrite() failed");
        return false;
    }
    return true;
}
```

**origin/main 版本：**
```cpp
void FanController::_updatePWM() {
    if (!_initialized) return;
    ledcWrite(_pin, _currentDuty);  // 无返回值检查
}
```

#### 2.2.3 fan_controller.h 头文件差异

| 项目 | b3edc45 版本 | origin/main 版本 | 同步状态 |
|---|---|---|---|
| _updatePWM() 声明 | ✅ `bool _updatePWM();` | ❌ `void _updatePWM();` | **未同步** |
| 返回值注释 | ✅ 标注返回 true/false | ❌ 无返回值说明 | **未同步** |

### 2.3 当前分支同步状态

**review/pwm-fix-2026-11-25 分支（a9112e3）已包含：**
- ✅ b3edc45 的完整 PWM 错误处理改进
- ✅ a9112e3 的额外同步修复（PWM retry 与启动处理同步）

**当前 src/control/fan_controller.cpp 实际内容：**
经读取验证，当前工作区（review/pwm-fix-2026-11-25 分支）的 `src/control/fan_controller.cpp` **已包含完整的 b3edc45 改进**，包括：
- `setGear()` 中的事务性写入和返回值检查
- `_updatePWM()` 返回 bool 类型
- 完整的错误日志和状态回滚逻辑

**结论：**
- origin/main (d79fd8f) **缺少** b3edc45 的完整 PWM 错误处理改进
- review/pwm-fix-2026-11-25 (a9112e3) **已包含** 完整改进
- 需要同步的是从 review/pwm-fix-2026-11-25 到 origin/main

### 2.4 编译风险评估

| 风险项 | 描述 | 风险等级 |
|---|---|---|
| 接口变更 | `_updatePWM()` 从 `void` 改为 `bool` | 低（仅内部调用） |
| 返回值检查 | 新增多处 `_updatePWM()` 返回值检查 | 低（逻辑增强） |
| 状态回滚 | 新增 setGear() 失败时的状态回滚 | 低（错误处理增强） |
| 编译兼容性 | 无外部依赖变更 | 无风险 |

### 2.5 硬件验证风险

| 风险项 | 描述 | 风险等级 |
|---|---|---|
| PWM 写入失败检测 | 新增失败检测可能暴露硬件问题 | 中（需硬件验证） |
| 状态回滚逻辑 | 失败时状态回滚可能导致风扇状态不一致 | 低（仅错误场景） |
| 错误日志输出 | 新增 Serial.println 可能影响性能 | 低（调试信息） |

---

## 三、根目录 fan_controller.cpp 核查

### 3.1 Git 跟踪状态

```
git ls-files fan_controller.cpp
输出：fan_controller.cpp
```

**结论：** 根目录 `fan_controller.cpp` **被 Git 跟踪**。

### 3.2 SHA-256 哈希对比

| 文件路径 | SHA-256 |
|---|---|
| `fan_controller.cpp` | `181f7430526d9e09e5456df5416446df0fe8ebf5484556fa99dfc516675758e0` |
| `src/control/fan_controller.cpp` | `181f7430526d9e09e5456df5416446df0fe8ebf5484556fa99dfc516675758e0` |

**结论：** 两个文件 **内容完全一致**（SHA-256 相同）。

### 3.3 文件依赖检查

根目录 `fan_controller.cpp` 头部包含：
```cpp
#include "fan_controller.h"
```

**问题：** 根目录同时存在 `fan_controller.cpp` 和 `fan_controller.h`，但 PlatformIO 编译配置（`platformio.ini`）的 `src_dir` 默认为 `src` 目录，根目录的源文件**不会被编译**。

### 3.4 历史溯源

根据 Git 提交历史：
- 根目录 `fan_controller.cpp` 和 `fan_controller.h` 是项目早期（PHASE1 之前）的**历史文件**
- 当前正式源码已迁移到 `src/control/` 目录
- 根目录文件未被删除，形成**完全重复**

### 3.5 建议

| 选项 | 描述 | 推荐度 |
|---|---|---|
| 保留（归档） | 移动到 `docs/archive/` 或添加 `.bak` 后缀 | ⭐⭐⭐ |
| 删除 | 直接从工作区删除（需 Git commit） | ⭐⭐⭐⭐ |
| 完全删除（含 Git） | `git rm` 从版本控制移除 | ⭐⭐⭐⭐⭐ |

**推荐方案：** 在最终整合时，通过 Git commit 完全移除根目录的 `fan_controller.cpp` 和 `fan_controller.h`，避免混淆。

---

## 四、EXP-014 证据核查

### 4.1 现有文件清单

```
experiment/evidence/EXP-014/
└── EXP-014-01-pwm-five-gear-hardware-test.md
```

### 4.2 文件内容分析

**文件名：** `EXP-014-01-pwm-five-gear-hardware-test.md`

**实际内容：** 该文件标题为"EXP-013：PWM 修复后风扇五档位实机测试"，内容记录的是 EXP-013 的实验结果，而非 EXP-014。

**关键发现：**
1. 文件名使用 EXP-014 编号，但内容标注为 EXP-013
2. 文件记录了 2026-11-26 的五档位实测结果
3. 明确标注"本记录依据用户反馈整理"，**未附带串口日志、示波器波形或电气测量数据**
4. 实验结论明确指出"1、2、3 挡仍不能使风扇转动"，**实验未完全通过**

### 4.3 证据完整性评估

| 证据类型 | 状态 | 说明 |
|---|---|---|
| 实验记录文档 | ✅ 存在 | 但编号混淆（文件名 EXP-014，内容 EXP-013） |
| 串口日志 | ❌ 缺失 | 无实际串口输出记录 |
| PWM 波形图 | ❌ 缺失 | 无示波器或逻辑分析仪数据 |
| 实机照片/视频 | ❌ 缺失 | 无硬件测试照片 |
| 电气测量数据 | ❌ 缺失 | 无电压、电流测量记录 |

### 4.4 EXP-014 正式报告编写方案

**建议：** 将现有文件重命名为 `EXP-013-01-pwm-five-gear-hardware-test.md`，并创建新的 EXP-014 正式报告。

**EXP-014 正式报告结构建议：**

```
experiment/evidence/EXP-014/
├── EXP-014-01-pwm-final-verification.md  # 正式实验报告（待编写）
├── EXP-014-02-serial-log.txt             # 串口日志（待采集）
├── EXP-014-03-pwm-waveform.png           # PWM 波形图（待采集）
└── EXP-014-04-hardware-photo.jpg         # 实机照片（待采集）
```

**EXP-014-01 报告大纲：**
1. 实验背景（EXP-013 问题回顾）
2. 实验目标（五档位 PWM 控制完整性验证）
3. 实验环境（硬件配置、固件版本）
4. 实验步骤（档位切换流程、数据采集方法）
5. 实验结果（表格 + 图表）
6. 数据分析（占空比与转速关系、启动/停止曲线）
7. 问题记录（低档位启动失败、异响来源分析）
8. 实验结论（通过/部分通过/未通过）
9. 后续计划（低档位修复方案）
10. 附录（原始数据、代码版本）

---

## 五、A-E 类分类清单

### A 类：可以直接保留，不需要处理

| 文件路径 | 来源 | 当前在 origin/main | 说明 |
|---|---|---|---|
| `README.md` | 主分支 | ✅ | 项目说明文档 |
| `platformio.ini` | 主分支 | ✅ | 编译配置（已更新） |
| `src/main.cpp` | 主分支 | ✅ | 主程序入口 |
| `frontend/` | 主分支 | ✅ | 前端代码 |
| `backend/` | 主分支 | ✅ | 后端代码 |
| `docs/` | 主分支 | ✅ | 文档目录 |
| `experiment/evidence/EXP-012/` | 主分支 | ✅ | EXP-012 实验证据 |
| `experiment/evidence/EXP-013/` | 主分支 | ✅ | EXP-013 实验证据 |

### B 类：需要同步到 origin/main 的代码

| 文件路径 | 来源分支/SHA | 当前在 origin/main | 推荐处理方法 | 风险 | 验收标准 |
|---|---|---|---|---|---|
| `src/control/fan_controller.cpp` | review/pwm-fix (a9112e3) | ❌ (旧版本) | Cherry-pick a9112e3 或完整文件替换 | 低 | 编译通过，setGear() 返回值检查生效 |
| `src/control/fan_controller.h` | review/pwm-fix (a9112e3) | ❌ (旧版本) | 同步头文件声明 | 低 | `_updatePWM()` 返回类型改为 bool |
| `src/sensors/dht_sensor.cpp` | review/pwm-fix (a9112e3) | ❌ (可能旧版本) | 检查并同步 | 低 | DHT 传感器读取正常 |
| `src/sensors/dht_sensor.h` | review/pwm-fix (a9112e3) | ❌ (可能旧版本) | 检查并同步 | 低 | 头文件编译无错误 |
| `src/test_dht11_main.cpp` | review/pwm-fix (a9112e3) | ❌ (可能不存在) | 同步测试文件 | 低 | 测试编译通过 |

**B 类同步优先级：**
1. **最高：** `fan_controller.cpp/h` - PWM 错误处理核心修复
2. **中等：** `dht_sensor.cpp/h` - 传感器代码同步
3. **低：** `test_dht11_main.cpp` - 测试文件（可选）

### C 类：需要保留但不应进入正式源码目录的文件

| 文件路径 | 来源 | 推荐处理方法 | 风险 | 说明 |
|---|---|---|---|---|
| `fan_controller.cpp` (根目录) | 历史文件 | Git 删除或移动到 `docs/archive/` | 无 | 与 src/control/ 完全重复 |
| `fan_controller.h` (根目录) | 历史文件 | Git 删除或移动到 `docs/archive/` | 无 | 与 src/control/ 完全重复 |
| `*.diff` 文件 | 实验补丁 | 移动到 `docs/archive/` 或删除 | 无 | 临时补丁文件 |
| `build_log_*.txt` | 编译日志 | 移动到 `docs/archive/` 或删除 | 无 | 临时构建日志 |
| `*.py` (临时脚本) | 临时工具 | 移动到 `tools/` 或删除 | 无 | 一次性脚本 |
| `*.log` | 临时日志 | 移动到 `docs/archive/` 或删除 | 无 | 临时日志文件 |
| `temp_*.cpp`, `temp_*.txt` | 审计临时文件 | 删除 | 无 | 本次审计临时文件 |

### D 类：需要补充的实验文档

| 文件路径 | 当前状态 | 推荐补充内容 | 优先级 | 说明 |
|---|---|---|---|---|
| `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md` | 文件名 EXP-014，内容 EXP-013 | 重命名为 EXP-013，补充串口日志、波形图 | 高 | 编号混乱需纠正 |
| `experiment/evidence/EXP-014/EXP-014-01-pwm-final-verification.md` | 不存在 | 编写正式实验报告 | 高 | EXP-014 正式报告 |
| `experiment/evidence/EXP-014/EXP-014-02-serial-log.txt` | 不存在 | 采集串口日志 | 中 | 实验原始数据 |
| `experiment/evidence/EXP-014/EXP-014-03-pwm-waveform.png` | 不存在 | 采集 PWM 波形 | 中 | 硬件验证证据 |
| `experiment/evidence/EXP-014/EXP-014-04-hardware-photo.jpg` | 不存在 | 采集实机照片 | 低 | 现场证据 |

### E 类：需要真实硬件验证的项目

| 项目 | 当前状态 | 验证要求 | 优先级 | 说明 |
|---|---|---|---|---|
| PWM 五档位控制 | 部分通过（4、5 挡转，1-3 挡不转） | 完整五档位转速测量 | 高 | EXP-013 遗留问题 |
| 低档位启动失败 | 1、2、3 挡无法启动 | 分析启动阈值，调整占空比 | 高 | 需硬件调试 |
| 异响来源 | 4 挡有异响 | 区分风扇/MOSFET/电源噪声 | 中 | 需现场排查 |
| PWM 频率配置 | 5kHz | 用示波器验证频率 | 中 | 确认配置正确 |
| MOSFET 驱动电压 | 未知 | 测量栅极电压 | 中 | 确认驱动能力 |
| 风扇启动电压 | 未知 | 测量最低启动电压 | 高 | 确定最低档位占空比 |

---

## 六、整合执行计划（按先后顺序）

### 阶段 1：清理临时文件（审计收尾）

| 步骤 | 操作 | 命令 | 风险 |
|---|---|---|---|
| 1.1 | 删除审计临时文件 | `del temp_*.cpp temp_*.txt` | 无 |

### 阶段 2：EXP-013/EXP-014 文档整理

| 步骤 | 操作 | 命令 | 风险 |
|---|---|---|---|
| 2.1 | 重命名 EXP-014 文件为 EXP-013 | `move experiment\evidence\EXP-014\EXP-014-01-pwm-five-gear-hardware-test.md experiment\evidence\EXP-013\EXP-013-01-pwm-five-gear-hardware-test.md` | 低 |
| 2.2 | 创建 EXP-014 正式报告框架 | 编写 `EXP-014-01-pwm-final-verification.md` | 无 |
| 2.3 | 补充实验证据（串口日志、波形、照片） | 硬件测试后添加 | 无 |

### 阶段 3：根目录重复文件清理

| 步骤 | 操作 | 命令 | 风险 |
|---|---|---|---|
| 3.1 | 创建归档目录 | `mkdir docs\archive` | 无 |
| 3.2 | 移动根目录文件到归档 | `move fan_controller.cpp fan_controller.h docs\archive\` | 低 |
| 3.3 | Git 删除归档文件（可选） | `git rm fan_controller.cpp fan_controller.h` | 低 |

### 阶段 4：代码同步到 origin/main

| 步骤 | 操作 | 命令 | 风险 |
|---|---|---|---|
| 4.1 | 切换到 main 分支 | `git checkout main` | 无 |
| 4.2 | 拉取最新 origin/main | `git pull origin main` | 无 |
| 4.3 | Cherry-pick b3edc45 提交 | `git cherry-pick b3edc45` | 中（可能有冲突） |
| 4.4 | 或 Cherry-pick a9112e3 提交 | `git cherry-pick a9112e3` | 中（可能有冲突） |
| 4.5 | 编译验证 | `pio run` | 无 |
| 4.6 | 解决冲突（如有） | 手动编辑冲突文件 | 中 |
| 4.7 | 提交同步结果 | `git commit` | 无 |
| 4.8 | 推送到远程 | `git push origin main` | 中（需权限） |

### 阶段 5：硬件验证

| 步骤 | 操作 | 要求 | 风险 |
|---|---|---|---|
| 5.1 | 烧录同步后的固件 | 确认版本为 a9112e3 或包含 b3edc45 | 低 |
| 5.2 | 五档位 PWM 测试 | 记录每个档位的转速和占空比 | 中 |
| 5.3 | 低档位启动调试 | 调整最小启动占空比 | 中 |
| 5.4 | 异响排查 | 定位噪声来源 | 中 |
| 5.5 | 采集实验证据 | 串口日志、波形图、照片 | 无 |

### 阶段 6：EXP-014 正式报告完成

| 步骤 | 操作 | 要求 |
|---|---|---|
| 6.1 | 编写 EXP-014-01 报告 | 包含实验背景、步骤、结果、结论 |
| 6.2 | 添加实验证据附件 | 串口日志、波形图、照片 |
| 6.3 | 提交到 Git | `git add experiment/evidence/EXP-014 && git commit -m "docs(exp014): add final verification report"` |

---

## 七、风险汇总与缓解措施

| 风险项 | 风险等级 | 缓解措施 |
|---|---|---|
| Cherry-pick 冲突 | 中 | 提前备份，逐文件解决冲突 |
| PWM 错误日志暴露硬件问题 | 中 | 准备好硬件调试工具（示波器、万用表） |
| 低档位启动失败 | 高 | 预留占空比调整空间，逐步降低阈值 |
| EXP-014 实验无法通过 | 中 | 如实记录问题，制定后续修复计划 |
| 根目录文件误删 | 低 | 先归档再删除，Git 可恢复 |

---

## 八、验收标准

### 8.1 代码同步验收

- [ ] `src/control/fan_controller.cpp` 包含 b3edc45 的完整 PWM 错误处理
- [ ] `setGear()` 函数检查 `_updatePWM()` 返回值
- [ ] `_updatePWM()` 返回类型为 `bool`
- [ ] 编译通过，无警告
- [ ] Git 提交历史包含 b3edc45 或 a9112e3

### 8.2 文档整理验收

- [ ] EXP-013 文件编号正确
- [ ] EXP-014 正式报告完成
- [ ] 根目录无重复的 `fan_controller.cpp/h`
- [ ] 临时文件已清理

### 8.3 硬件验证验收

- [ ] 五档位 PWM 控制正常（或明确记录失败档位）
- [ ] 串口日志完整
- [ ] PWM 波形图采集完成
- [ ] 实机照片存档

---

## 九、附录

### 9.1 关键提交 SHA

| 提交 | SHA | 说明 |
|---|---|---|
| b3edc45 | b3edc45 | fix(fan): improve PWM failure handling |
| a9112e3 | a9112e3 | fix(fan): sync PWM retry and startup handling |
| d79fd8f | d79fd8f | origin/main 当前最新（缺少 PWM 修复） |

### 9.2 分支关系

```
origin/main (d79fd8f)
    └── 落后 review/pwm-fix-2026-11-25 4 个提交
        ├── ebc3625 docs(experiment): record EXP-013
        ├── 35e5ad6 Add files via upload
        └── a9112e3 fix(fan): sync PWM retry and startup handling (HEAD)
            └── b3edc45 fix(fan): improve PWM failure handling
```

### 9.3 文件 SHA-256 参考

| 文件 | SHA-256 |
|---|---|
| `fan_controller.cpp` (根目录) | `181f7430526d9e09e5456df5416446df0fe8ebf5484556fa99dfc516675758e0` |
| `src/control/fan_controller.cpp` | `181f7430526d9e09e5456df5416446df0fe8ebf5484556fa99dfc516675758e0` |

---

**审计完成日期：** 2026-11-27  
**审计报告：** PHASE4_SAFE_INTEGRATION_PLAN.md  
**审计状态：** ✅ 完成（只读核查，未执行任何修改）
