# PHASE 7.3.3.2：删除文件恢复性与 Git 暂存内容专项审计

- **审计日期：** 2026-11-28
- **审计范围：** PHASE 7.3.3 实验记录修复执行结果的补充核查
- **审计分支：** `review/pwm-fix-2026-11-25`
- **HEAD 提交：** `a9112e3` (fix(fan): sync PWM retry and startup handling)

---

## 执行摘要

本次审计针对 PHASE 7.3.3 实验记录修复过程中涉及的删除文件恢复性与 Git 暂存内容进行专项核查。审计结果确认：

1. **删除文件恢复性**：根目录 `EXP-013-01-pwm-five-gear-hardware-test.md` 从未被提交到 Git 历史，无法从 Git 恢复；两个工作区备份中也不存在该文件。
2. **PWM 文件内容审计**：EXP-013 和 EXP-014 evidence 文件内容完全一致（除标题外），确认为同一实验的重复归档。
3. **Git 暂存状态**：已暂存文件为 EXP-010 和 EXP-013 的独立记录（从远程检出）；未暂存文件包含代码修改和文档修改。
4. **实验记录编号**：EXP-013 和 EXP-014 定义已纠正；EXP-011 不存在为正常状态，未补造。

---

## 任务 1：删除文件恢复性检查

### 检查对象

根目录文件：`EXP-013-01-pwm-five-gear-hardware-test.md`

### 检查结果

| 恢复途径 | 检查结果 | 说明 |
|---|---|---|
| Git 历史（`git log --all --full-history`） | ❌ 不存在 | Git 历史中从未提交过该路径文件 |
| Git 提交内容（`git show ebc3625`） | ❌ 不存在 | ebc3625 创建的是 `experiment/evidence/EXP-013/` 目录下的文件 |
| Git 提交内容（`git show d79fd8f`） | ❌ 不存在 | d79fd8f 创建的是 `experiment/evidence/EXP-013/` 目录下的文件 |
| SmartFan2 工作区备份 | ❌ 不存在 | 工作区中无根目录原文件副本 |
| SmartFan2_backup_20261114 工作区 | ❌ 不存在 | 备份工作区中无根目录原文件副本 |
| Windows 回收站 | 未检查 | 需手动检查 |
| VS Code Local History | 未检查 | 需手动检查 |

### 关键发现

1. **文件从未提交**：ebc3625 和 d79fd8f 两个提交创建的都是 `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md`，而非根目录文件。
2. **可能原因**：
   - 该文件可能从未创建（用户可能直接在正确位置创建文件）
   - 或者文件创建后已被删除且未提交
3. **恢复建议**：如需进一步恢复，可检查：
   - Windows 回收站（`C:\Users\神双睿\AppData\Local\Microsoft\Windows\Explorer`）
   - VS Code Local History（`.vscode/history` 或系统还原点）

---

## 任务 2：三份 PWM 文件内容审计比较

### 检查对象

1. 根目录原文件：`EXP-013-01-pwm-five-gear-hardware-test.md`（不存在）
2. EXP-013 evidence：`experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md`
3. EXP-014 evidence：`experiment/evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md`

### 内容对比结果

| 对比项 | EXP-013 evidence | EXP-014 evidence | 是否一致 |
|---|---|---|---|
| 标题 | "EXP-013：PWM 修复后风扇五档位实机测试" | "EXP-014：PWM 修复后风扇五档位实机测试" | ❌ 仅标题不同 |
| 实验日期 | 2026-11-26 | 2026-11-26 | ✅ 完全一致 |
| 实验对象 | ESP32-S3、MOSFET 驱动模块、5V USB 风扇 | ESP32-S3、MOSFET 驱动模块、5V USB 风扇 | ✅ 完全一致 |
| PWM 配置 | GPIO6, 5 kHz, 8-bit | GPIO6, 5 kHz, 8-bit | ✅ 完全一致 |
| 编译结果 | 5 个环境全部成功（相同耗时） | 5 个环境全部成功（相同耗时） | ✅ 完全一致 |
| 五档位实测 | 1-3 挡未通过，4 挡部分通过，5 挡通过 | 1-3 挡未通过，4 挡部分通过，5 挡通过 | ✅ 完全一致 |
| 实验结论 | 5 条结论（相同内容） | 5 条结论（相同内容） | ✅ 完全一致 |
| 后续待验证 | 5 项待验证事项（相同内容） | 5 项待验证事项（相同内容） | ✅ 完全一致 |
| 证据边界 | 相同说明 | 相同说明 | ✅ 完全一致 |

### 审计结论

1. **内容完全重复**：EXP-013 和 EXP-014 evidence 文件内容完全一致，仅标题中的实验编号不同。
2. **重复归档**：确认为同一实验（2026-11-26 PWM 五档位实机测试）的重复归档。
3. **编号纠正**：
   - 原文件内部标题误写为"EXP-013"
   - 经校正后该实验已更正为 EXP-014
   - 当前 EXP-013 仅用于 Phase 3.2.1 Flask 后端指令队列（2026-11-23）

---

## 任务 3：Git 暂存与未暂存内容审计

### Git 状态概览

| 状态 | 文件数量 | 说明 |
|---|---|---|
| 已暂存（`git diff --cached`） | 2 | EXP-010、EXP-013 独立记录（从远程检出） |
| 未暂存（`git diff`） | 7 | README.md、experiment_log.md、platformio.ini、main.cpp、dht_sensor.cpp/h、test_dht11_main.cpp、EXP-013 evidence |
| 未追踪（`??`） | 大量 | EXP-014 evidence、各类报告、临时文件等 |

### 已暂存文件详情

| 文件 | 变更类型 | 内容说明 |
|---|---|---|
| `experiment/records/2026-11-22/EXP-010-esp32s3-fan-controller-build-fix.md` | 新增 | 主程序 FanController 兼容性修复与编译验证记录 |
| `experiment/records/2026-11-23/EXP-013_PHASE_3.2.1_BACKEND_COMMAND_QUEUE.md` | 新增 | Phase 3.2.1 Flask 后端指令队列测试记录 |

### 未暂存文件详情

| 文件 | 变更类型 | 变更内容摘要 |
|---|---|---|
| `README.md` | 修改 | 末尾增加空行（3 行变更） |
| `experiment/experiment_log.md` | 修改 | 新增 EXP-007 到 EXP-014 记录，包含 EXP-011 不补造说明和 EXP-013 编号说明（12 行变更） |
| `platformio.ini` | 修改 | 新增编译配置标志、新增 MOSFET 和风扇测试环境（44 行变更） |
| `src/main.cpp` | 修改 | 主要代码变更（455 行变更，包含 PWM 控制逻辑、远程指令执行等） |
| `src/sensors/dht_sensor.cpp` | 修改 | DHT11 初始化注释更新（7 行变更） |
| `src/sensors/dht_sensor.h` | 修改 | 头文件注释更新（4 行变更） |
| `src/test_dht11_main.cpp` | 修改 | DHT11 测试注释更新（8 行变更） |
| `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md` | 修改 | 仅行尾换行符变化（LF → CRLF） |

### platformio.ini 变更详情

**新增编译标志**：
```ini
-D ARDUINO_USB_CDC_ON_BOOT=1
-D DEVICE_ID=\"smartfan001\"
-D BACKEND_URL=\"http://192.168.137.1:5000\"
```

**新增测试环境**：
- `env:mosfet-standalone-test`：MOSFET 独立测试环境
- `env:fan-simple-test`：风扇简单测试环境（独立循环模式）

**变更说明**：
- 注释从"主固件：编译 main.cpp 和各功能模块目录；不编译独立测试入口"改为"源码过滤：仅编译 main.cpp，排除测试文件"
- 新增两个独立测试环境，用于硬件验证和故障排查

### main.cpp 变更详情

主要变更包括：
- PWM 控制逻辑改进
- 远程指令执行与 ACK 机制
- 温度控制阈值配置
- PIR 自动控制系统
- 状态机实现（IDLE, SOFT_START, RUNNING, SOFT_STOP）

### EXP-013 evidence 文件变更

**变更类型**：仅行尾换行符变化（LF → CRLF）

**说明**：这是 Git 在 Windows 环境下的自动换行符转换，不影响文件内容。

---

## 任务 4：实验记录编号和引用关系检查

### 实验编号定义

| 实验编号 | 日期 | 实验名称 | 状态 |
|---|---|---|---|
| EXP-010 | 2026-11-22 | 主程序 FanController 兼容性修复与编译 | completed |
| EXP-011 | - | - | **不存在（正常状态）** |
| EXP-012 | 2026-11-22 | GPIO6 / MOSFET 风扇连续运行测试 | completed |
| EXP-013 | 2026-11-23 | Phase 3.2.1 Flask 指令队列 | completed |
| EXP-014 | 2026-11-26 | PWM 修复后风扇五档位实机测试 | completed（部分档位验证） |

### EXP-011 状态说明

> **编号 EXP-011 在当前仓库中没有对应独立记录，因此本索引不补造该编号。**

**审计结论**：EXP-011 不存在为正常状态，符合"不补造"规范。

### EXP-013 编号说明

> **EXP-013 编号说明**：EXP-013 编号曾被重复用于两个不同实验。原 PWM 五档位测试（2026-11-26）的独立记录文件内部标题误写为"EXP-013"，经校正后该实验已更正为 EXP-014。当前 EXP-013 仅用于 Phase 3.2.1 Flask 后端指令队列（2026-11-23）。

**审计结论**：
- EXP-013 编号纠错已完成
- 原 PWM 五档位测试已更正为 EXP-014
- experiment_log.md 中已添加编号说明

### 失效链接检查

| 链接 | 目标文件 | 状态 |
|---|---|---|
| EXP-010 | `records/2026-11-22/EXP-010-esp32s3-fan-controller-build-fix.md` | ✅ 存在（已暂存） |
| EXP-012 | `records/2026-11-22/EXP-012-esp32s3-mosfet-fan-continuous-run-test.md` | ✅ 存在 |
| EXP-013 | `records/2026-11-23/EXP-013_PHASE_3.2.1_BACKEND_COMMAND_QUEUE.md` | ✅ 存在（已暂存） |
| EXP-014 | `evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md` | ✅ 存在（未追踪） |

### 歧义引用检查

| 引用位置 | 引用内容 | 是否歧义 | 处理状态 |
|---|---|---|---|
| experiment_log.md | EXP-013 编号说明 | ❌ 已说明 | ✅ 已添加澄清 |
| EXP-013 evidence | 标题"EXP-013：PWM 修复后风扇五档位实机测试" | ⚠️ 待更正 | 待确认是否需更新标题为 EXP-014 |

### 引用关系图

```
EXP-010 (编译修复) ──→ 独立记录
EXP-011 (不存在) ──→ 不补造
EXP-012 (GPIO6 测试) ──→ 独立记录
EXP-013 (后端指令队列) ──→ 独立记录（已暂存）
EXP-014 (PWM 五档位测试) ──→ evidence 文件（未追踪）
                         └──→ EXP-013 evidence 重复归档（内容相同）
```

---

## 审计结论与建议

### 审计结论

1. **删除文件恢复性**：根目录原文件从未提交到 Git 历史，无法从 Git 恢复；两个工作区备份中也不存在。
2. **内容重复性**：EXP-013 和 EXP-014 evidence 文件内容完全一致，确认为同一实验的重复归档。
3. **Git 暂存状态**：已暂存文件为 EXP-010 和 EXP-013 的独立记录；未暂存文件包含代码修改和文档修改。
4. **实验记录编号**：EXP-013 和 EXP-014 定义已纠正；EXP-011 不存在为正常状态。

### 待处理事项

| 事项 | 优先级 | 建议操作 |
|---|---|---|
| EXP-013 evidence 标题更正 | 中 | 考虑将 EXP-013 evidence 文件标题更新为"EXP-013：Phase 3.2.1 Flask 后端指令队列测试"，以与 EXP-013 独立记录保持一致 |
| EXP-014 evidence 暂存 | 低 | 将 EXP-014 evidence 文件暂存并提交，确保实验证据归档完整 |
| 重复归档清理 | 低 | 考虑删除 EXP-013 evidence 文件（PWM 五档位测试），保留 EXP-014 evidence 作为唯一证据 |
| 未暂存代码变更审查 | 高 | 审查 main.cpp 等文件的未暂存变更，确认是否为预期修改 |

### 审计范围限制

- 未检查 Windows 回收站和 VS Code Local History
- 未审查未暂存代码变更的技术正确性
- 未检查其他未追踪文件的完整性

---

## 附录：Git 状态快照

### 当前分支信息

```
Branch: review/pwm-fix-2026-11-25
HEAD: a9112e3 (fix(fan): sync PWM retry and startup handling)
origin/main: d79fd8f
```

### 未暂存变更统计

```
 README.md                    |   3 +-                                          
 experiment/experiment_log.md |  12 +-                                          
 platformio.ini               |  44 ++++-                                       
 src/main.cpp                 | 455 +++++++++++++++++++++++++++++++++++++++---- 
 src/sensors/dht_sensor.cpp   |   7 +-                                          
 src/sensors/dht_sensor.h     |   4 +-                                          
 src/test_dht11_main.cpp      |   8 +-                                          
 7 files changed, 485 insertions(+), 48 deletions(-)
```

---

**审计完成日期：** 2026-11-28  
**审计人员：** Qwen Code  
**审计状态：** ✅ 完成
