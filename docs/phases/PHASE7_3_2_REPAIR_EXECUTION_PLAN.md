# PHASE 7.3.2：实验记录修复执行方案

**编制日期**: 2026-11-28  
**前置核验**: PHASE 7.3.1、PHASE 7.3.1.1  
**任务类型**: 只读核查 + 方案编制（不执行任何修复）

---

## 执行摘要

根据 PHASE 7.3.1 和 PHASE 7.3.1.1 的核验结果，编制本次实验记录修复执行方案。

**核心发现**：
1. EXP-010 远程真实存在，本地工作区缺失（非伪造）
2. EXP-011 远程和本地都不存在，符合"不补造"规范
3. EXP-013 存在编号重复使用问题（records 和 evidence 各一个不同文件）
4. EXP-014 是本地重复副本（远程不存在，文件内部标题仍写"EXP-013"）
5. experiment_log.md 本地滞后（EXP-007 vs 远程 EXP-013）
6. DEF-001 是故障修复报告，不是独立 EXP-011 实验记录

---

## 一、核查问题对照表

### 1.1 EXP-011 与 DEF-001 的关系

| 核查项 | 结果 |
|---|---|
| DEF-001 文件位置 | 根目录 `DEF-001_REPAIR_REPORT.md` |
| DEF-001 内容性质 | LEDC 初始化检查返修报告（代码修复记录） |
| 是否独立实验记录 | ❌ 否，是故障修复报告 |
| 是否应计入 EXP-011 | ❌ 不应计入 |
| EXP-011 远程状态 | 不存在（符合"不补造"规范） |
| EXP-011 本地状态 | 不存在 |

**结论**：DEF-001 是故障修复报告，不是独立实验记录。EXP-011 编号不存在是正常状态，不应补造。

---

### 1.2 EXP-013 evidence 的 Git 状态和引用

| 核查项 | 结果 |
|---|---|
| evidence 文件路径 | `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md` |
| Git 历史提交 | ✅ 存在（d79fd8f origin/main, ebc3625 本地） |
| 当前 Git 状态 | `M experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md` |
| 文件内容 | PWM 五档位实机测试记录 |
| experiment_log.md 引用 | ✅ 远程引用 `EXP-013_PHASE_3.2.1_BACKEND_COMMAND_QUEUE.md` |

**问题**：
- evidence 中的 EXP-013 文件（PWM 五档位测试）与 records 中的 EXP-013 文件（Phase 3.2.1 指令队列）**不是同一个实验**
- experiment_log.md 只引用了 Phase 3.2.1 的 EXP-013，未引用 PWM 测试的 EXP-013

---

### 1.3 EXP-014 本地重复文件

| 核查项 | 结果 |
|---|---|
| 本地文件路径 | `EXP-013-01-pwm-five-gear-hardware-test.md`（根目录） |
| Git 状态 | `??`（未追踪文件） |
| 文件内容 | PWM 五档位实机测试（日期 2026-11-26） |
| 文件内部标题 | ❌ 仍写"EXP-013"（非 EXP-014） |
| 远程状态 | 不存在 |

**问题**：
- 该文件是 EXP-013 evidence 的**本地重复副本**（未提交到 Git）
- 文件内部标题仍写"EXP-013"，造成编号混乱
- 根据 PHASE 7.3.1，该记录应使用 EXP-014 编号

---

### 1.4 根目录 PWM 测试记录

| 核查项 | 结果 |
|---|---|
| 根目录文件 | `EXP-013-01-pwm-five-gear-hardware-test.md` |
| Git 状态 | `??`（未追踪文件） |
| 与 evidence 对比 | 内容相同，是重复副本 |
| 是否应保留 | ❌ 应删除或移动到 evidence 目录 |

**问题**：根目录不应存放实验证据文件，应统一归档到 `experiment/evidence/` 或 `experiment/records/`。

---

### 1.5 EXP-010 恢复准备

| 核查项 | 结果 |
|---|---|
| 远程文件路径 | `records/2026-11-22/EXP-010-esp32s3-fan-controller-build-fix.md` |
| 远程内容 | 主程序 FanController 兼容性修复与编译验证 |
| 本地工作区 | ❌ 缺失（未检出或已删除） |
| 本地 experiment_log.md | ✅ 远程存在 EXP-010 记录 |
| 是否伪造 | ❌ 否，远程真实存在 |

**结论**：EXP-010 远程真实存在，本地缺失是检出范围或工作区问题，非记录伪造。

---

### 1.6 experiment_log.md 本地与远程对比

| 项目 | 本地 | 远程 |
|---|---|---|
| 最后记录编号 | EXP-007 | EXP-013 |
| 缺失实验 | EXP-008 至 EXP-013 | - |
| 本地文件路径 | `experiment/experiment_log.md` | 同上 |
| Git 状态 | `M experiment/experiment_log.md` | - |

**缺失实验清单**：
- EXP-008：PIR 测试程序编译验证
- EXP-009：PIR GPIO5 硬件信号测试
- EXP-010：主程序 FanController 兼容性修复与编译
- EXP-012：GPIO6 / MOSFET 风扇连续运行测试
- EXP-013：Phase 3.2.1 Flask 指令队列

---

## 二、修复优先级排序

### 优先级 P0：紧急修复（影响实验编号系统完整性）

| 优先级 | 问题 | 影响 | 修复操作 |
|---|---|---|---|
| P0-01 | EXP-013 编号重复使用 | 两个不同实验使用同一编号 | 将 PWM 测试重命名为 EXP-014 |
| P0-02 | EXP-014 文件内部标题仍写 EXP-013 | 编号混乱 | 修改文件内部标题为 EXP-014 |
| P0-03 | 根目录重复副本 | 文件位置不规范 | 删除或移动到 evidence 目录 |

### 优先级 P1：重要修复（影响实验索引完整性）

| 优先级 | 问题 | 影响 | 修复操作 |
|---|---|---|---|
| P1-01 | experiment_log.md 缺失 EXP-008 至 EXP-013 | 索引不完整 | 追加缺失实验记录 |
| P1-02 | EXP-010 本地工作区缺失 | 无法本地查阅 | 检出远程文件 |

### 优先级 P2：次要修复（影响文档规范性）

| 优先级 | 问题 | 影响 | 修复操作 |
|---|---|---|---|
| P2-01 | DEF-001 可能被误认为 EXP-011 | 编号混淆 | 添加说明注释 |
| P2-02 | EXP-013 evidence 未在 log 中引用 | 索引不完整 | 添加交叉引用说明 |

---

## 三、详细操作步骤（只读操作）

### 3.1 P0-01：将 PWM 测试重命名为 EXP-014

**目标文件**：`experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md`

**操作步骤**：
1. 创建新目录：`experiment/evidence/EXP-014/`
2. 复制文件到 `experiment/evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md`
3. 修改文件内部所有"EXP-013"为"EXP-014"
4. 验证修改完成后，删除原文件（或保留并标记为废弃）

**注意事项**：
- 修改前备份原文件
- 只修改文件内部标题和编号，不修改实验内容
- Git 提交时说明"EXP-013 编号纠错：PWM 测试应为 EXP-014"

---

### 3.2 P0-02：修改文件内部标题

**目标文件**：`experiment/evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md`

**修改内容**：
- 标题：`# EXP-013：PWM 修复后风扇五档位实机测试` → `# EXP-014：PWM 修复后风扇五档位实机测试`
- 文件内所有"EXP-013" → "EXP-014"

**注意事项**：
- 实验日期（2026-11-26）保持不变
- 实验内容保持不变
- 只修改编号和标题

---

### 3.3 P0-03：处理根目录重复副本

**目标文件**：`EXP-013-01-pwm-five-gear-hardware-test.md`（根目录）

**操作选项**：
- 选项 A（推荐）：删除根目录副本（因 evidence 目录已有正式归档）
- 选项 B：移动到 `experiment/evidence/EXP-013/` 并标记为"本地备份"

**注意事项**：
- 删除前确认 evidence 目录文件已完整
- 如选择保留，应添加说明注释

---

### 3.4 P1-01：追加缺失实验记录到 experiment_log.md

**目标文件**：`experiment/experiment_log.md`

**需追加记录**（从远程获取）：

```markdown
| EXP-008 | 2026-11-20 | PIR 测试程序编译验证 | completed（编译；未上板） | [EXP-008](records/2026-11-20/EXP-008-pir-test-build-verification.md) | 编译成功；该记录本身未烧录，后续硬件测试见 EXP-009 |
| EXP-009 | 2026-11-20 | PIR GPIO5 硬件信号测试 | completed（初步信号测试） | [EXP-009](records/2026-11-20/EXP-009-pir-hardware-signal-test.md) | 烧录成功并观察到 8 次 HIGH/LOW 周期及静止 LOW；未做距离/角度标定或 OUT 电压测量 |
| EXP-010 | 2026-11-22 | 主程序 FanController 兼容性修复与编译 | completed（编译验证） | [EXP-010](records/2026-11-22/EXP-010-esp32s3-fan-controller-build-fix.md) | ESP32-S3 主环境编译成功；不代表 PWM、PIR 联动或实体风扇已由主程序验证 |
| EXP-012 | 2026-11-22 | GPIO6 / MOSFET 风扇连续运行测试 | completed（独立程序、基本开关） | [EXP-012](records/2026-11-22/EXP-012-esp32s3-mosfet-fan-continuous-run-test.md) | 用户观察到 OFF/ON 周期与 100% 连续运行；中间占空比、电气测量和正式固件集成未验证 |
| EXP-013 | 2026-11-23 | Phase 3.2.1 Flask 指令队列 | completed（软件交付/测试摘要） | [EXP-013](records/2026-11-23/EXP-013_PHASE_3.2.1_BACKEND_COMMAND_QUEUE.md) | 指令状态机、AUTO/MANUAL 和 22 项自动化测试结果已归档；不是实体控制验收 |
| EXP-014 | 2026-11-26 | PWM 修复后风扇五档位实机测试 | completed（部分通过） | [EXP-014](evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md) | 4 档和 5 档风扇转动；1、2、3 档仅异响；待调查低档位启动问题 |
```

**注意事项**：
- EXP-011 不补造（符合规范）
- EXP-014 记录指向修正后的证据文件
- 实验日期和状态保持原样

---

### 3.5 P1-02：检出远程 EXP-010 文件

**操作步骤**：
```bash
# 从远程分支检出 EXP-010 记录文件
git checkout origin/main -- experiment/records/2026-11-22/EXP-010-esp32s3-fan-controller-build-fix.md
```

**验证**：
- 文件应存在于 `experiment/records/2026-11-22/`
- 内容应与远程一致

---

### 3.6 P2-01：DEF-001 添加说明注释

**目标文件**：`DEF-001_REPAIR_REPORT.md`

**操作**：在文件开头添加说明注释：

```markdown
> **说明**：DEF-001 是故障修复报告，不是独立实验记录。EXP-011 编号在当前仓库中没有对应记录，符合"不补造"规范。
```

---

### 3.7 P2-02：EXP-013 evidence 交叉引用

**目标文件**：`experiment/experiment_log.md`

**操作**：在 EXP-013 记录后添加说明：

```markdown
> **补充说明**：EXP-013 编号在 `experiment/evidence/EXP-013/` 中另有 PWM 五档位测试记录（已更正为 EXP-014），两者为不同实验。
```

---

## 四、风险评估

### 4.1 高风险操作（需严格避免）

| 操作 | 风险 | 防护措施 |
|---|---|---|
| 删除实验记录 | 证据丢失 | 只删除重复副本，保留正式归档 |
| 修改实验内容 | 历史篡改 | 只修改编号和标题，不修改实验结果 |
| 补造 EXP-011 | 伪造记录 | 严格遵守"不补造"规范 |
| git merge/rebase/reset | 历史混乱 | 本阶段禁止执行任何 git 写操作 |

### 4.2 中风险操作（需谨慎执行）

| 操作 | 风险 | 防护措施 |
|---|---|---|
| 重命名 EXP-013 为 EXP-014 | 引用断裂 | 先创建新文件，验证后再删除原文件 |
| 更新 experiment_log.md | 索引错误 | 逐行核对远程内容，确保准确复制 |

### 4.3 低风险操作

| 操作 | 风险 | 防护措施 |
|---|---|---|
| 添加说明注释 | 无实质风险 | 保持注释简洁明确 |

---

## 五、预期结果

### 5.1 修复完成后应达到的状态

1. ✅ EXP-013 编号唯一指向 Phase 3.2.1 指令队列实验
2. ✅ EXP-014 正确指向 PWM 五档位实机测试
3. ✅ experiment_log.md 包含 EXP-001 至 EXP-014（除 EXP-011 外）所有记录
4. ✅ 根目录无实验证据重复副本
5. ✅ DEF-001 明确标注为故障修复报告，非实验记录
6. ✅ 所有实验记录编号与文件内容一致

### 5.2 验证清单

| 验证项 | 验证方法 |
|---|---|
| EXP-013 编号唯一性 | 搜索项目中所有"EXP-013"，确认仅指向 Phase 3.2.1 |
| EXP-014 编号正确性 | 检查 PWM 测试文件内部标题和引用 |
| experiment_log.md 完整性 | 核对 EXP-001 至 EXP-014（除 EXP-011）是否全部存在 |
| 根目录清理 | 确认无实验证据重复副本 |
| DEF-001 说明 | 确认添加"非实验记录"说明 |

---

## 六、证据清单

### 6.1 核验证据

| 证据编号 | 文件/来源 | 说明 |
|---|---|---|
| E-7.3.2-01 | PHASE7_3_1_RECONSTRUCTION_REPORT.md | PHASE 7.3.1 核验报告 |
| E-7.3.2-02 | PHASE7_3_1_1_REMOTE_RECONCILIATION_REPORT.md | PHASE 7.3.1.1 远程交叉核验报告 |
| E-7.3.2-03 | .temp_EXP010_remote.txt | 远程 EXP-010 完整内容 |
| E-7.3.2-04 | .temp_log_remote.txt | 远程 experiment_log.md 完整内容 |
| E-7.3.2-05 | DEF-001_REPAIR_REPORT.md | 故障修复报告完整内容 |
| E-7.3.2-06 | EXP-013-01-pwm-five-gear-hardware-test.md | 根目录重复副本内容 |
| E-7.3.2-07 | Git 状态输出 | EXP-013 evidence 和 EXP-014 的 Git 状态 |

### 6.2 Git 状态证据

```
# EXP-013 evidence 的 Git 历史
git log --oneline --all -- experiment/evidence/EXP-013/
d79fd8f origin/main: EXP-013 evidence 首次提交
ebc3625 本地：docs(experiment): record EXP-013 PWM five-gear hardware test

# EXP-014 的 Git 状态
git status --short EXP-013-01-pwm-five-gear-hardware-test.md
?? EXP-013-01-pwm-five-gear-hardware-test.md  # 未追踪文件

# experiment_log.md 状态
git status --short experiment/experiment_log.md
M experiment/experiment_log.md  # 已修改
```

---

## 七、执行时间表（建议）

| 阶段 | 操作 | 预计耗时 | 优先级 |
|---|---|---|---|
| 准备 | 备份所有相关文件 | 10 分钟 | - |
| P0-01 | 创建 EXP-014 目录并复制文件 | 5 分钟 | P0 |
| P0-02 | 修改文件内部编号 | 10 分钟 | P0 |
| P0-03 | 处理根目录重复副本 | 5 分钟 | P0 |
| P1-01 | 更新 experiment_log.md | 15 分钟 | P1 |
| P1-02 | 检出远程 EXP-010 文件 | 5 分钟 | P1 |
| P2-01 | 添加 DEF-001 说明注释 | 5 分钟 | P2 |
| P2-02 | 添加 EXP-013 交叉引用 | 5 分钟 | P2 |
| 验证 | 执行验证清单 | 15 分钟 | - |
| **总计** | - | **75 分钟** | - |

---

## 八、后续工作

### 8.1 PHASE 7.3.3：修复执行

- 按本方案执行所有修复操作
- 每完成一项立即验证
- 生成修复执行报告

### 8.2 PHASE 7.3.4：修复验证

- 验证所有修复是否按预期完成
- 检查 Git 提交是否规范
- 确认无副作用

### 8.3 PHASE 7.3.5：归档与总结

- 生成最终核验报告
- 更新项目文档
- 记录经验教训

---

## 附录：远程 EXP-010 完整内容

详见 `.temp_EXP010_remote.txt`，内容包括：
- 实验目的：修复 LEDC API 兼容性、PIR 引脚定义和格式字符串警告
- 编译结果：SUCCESS，无警告
- 资源占用：RAM 14.4%，Flash 30.5%
- 验证范围：仅编译验证，未进行硬件测试

---

## 附录：EXP-013 与 EXP-014 关系说明

| 项目 | EXP-013 | EXP-014 |
|---|---|---|
| 实验名称 | Phase 3.2.1 Flask 指令队列 | PWM 修复后风扇五档位实机测试 |
| 实验日期 | 2026-11-23 | 2026-11-26 |
| 实验类型 | 软件测试（后端指令队列） | 硬件测试（实机风扇控制） |
| 记录位置 | `experiment/records/2026-11-23/` | `experiment/evidence/EXP-014/` |
| Git 提交 | - | ebc3625 |
| 状态 | completed（软件测试） | completed（部分通过） |

**问题根源**：EXP-013 编号被重复用于两个完全不同的实验，造成索引混乱。

---

**编制人**：AI Assistant  
**审核状态**：待用户确认  
**执行状态**：待执行
