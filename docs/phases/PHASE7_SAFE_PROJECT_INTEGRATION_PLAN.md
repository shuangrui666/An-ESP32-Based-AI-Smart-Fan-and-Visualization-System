# PHASE 7：SmartFan 2.0 安全整合方案

- **阶段目标**：根据 PHASE1 至 PHASE6 审计结果，制定最终 GitHub 仓库的安全整合方案
- **生成日期**：2026-11-27
- **当前分支**：`review/pwm-fix-2026-11-25`
- **HEAD**：`a9112e3 fix(fan): sync PWM retry and startup handling`

---

## 一、已验证事实

### 1.1 九个工作区 Git 状态核实

| 工作区名称 | 当前分支 | HEAD | 本地分支 | 远程分支 | 修改文件 |
|---|---|---|---|---|---|
| SmartFan2_GitHub (主) | review/pwm-fix-2026-11-25 | a9112e3 | 7 | 4 | 7 |
| SmartFan2 | main | 833a35e | - | - | 2 |
| SmartFan2_backup_20261114 | main | 833a35e | - | - | - |
| SmartFan2_delivery | delivery-20261124 | f946125 | 7 | - | - |
| SmartFan2_EXP013_main_sync | docs/add-exp013-to-main | d79fd8f | - | - | 2 |
| SmartFan2_GitHub_backup_20261124 | main | d0d9865 | - | - | 6 |
| SmartFan2_GitHub_backup_before_sync_20261120 | **非 Git 仓库** | - | - | - | - |
| SmartFan2_PWM_FIX_20261127 | fix/pwm-error-handling-2026-11-27 | d79fd8f | - | - | 2 |
| SmartFan2_main_sync_check | delivery/integrated-2026-11-25 | 08e03c5 | - | - | - |

**关键发现**：
- `SmartFan2_GitHub_backup_before_sync_20261120` 不是 Git 仓库（可能已损坏或非正式备份）
- 主工作区当前在 `review/pwm-fix-2026-11-25` 分支，而非 `main`

### 1.2 实验编号完整性

- **EXP-001 至 EXP-009**：全部存在
- **EXP-010、EXP-011**：**不存在**（编号空缺，需确认是否遗漏）
- **EXP-012**：存在（GPIO6 初始化顺序问题）
- **EXP-013**：存在（PWM 五档位实机测试）
- **EXP-014**：存在（内容与 EXP-013 相同）

### 1.3 EXP-013/EXP-014/根目录副本对比

| 文件路径 | SHA-256 | 状态 |
|---|---|---|
| `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md` | `991A986303807C366C0D24F0464334D55969B836D89DB408F641AF6A49CE...` | ✅ 正常编码 |
| `experiment/evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md` | `991A986303807C366C0D24F0464334D55969B836D89DB408F641AF6A49CE...` | ✅ 内容同 EXP-013 |
| `EXP-013-01-pwm-five-gear-hardware-test.md` (根目录) | `5A3883E346BFCA12B4A64D3844DF90819D4353AE2AC8C6B1540871A5FE8C...` | ⚠️ **编码错误**（UTF-8 BOM 导致乱码） |

**结论**：
- EXP-013 与 EXP-014 内容完全相同（SHA-256 一致）
- 根目录副本存在编码问题，应删除或替换为正确版本

### 1.4 敏感信息检查

| 文件 | 状态 | 说明 |
|---|---|---|
| `src/communication/secrets.h.example` | ✅ 安全 | 模板文件，仅包含占位符 |
| `backend/smartfan.db` | ✅ 安全 | SQLite 数据库，无 password/secret/token/key/admin 关键词 |
| `.env.example` | ✅ 安全 | 示例文件 |
| `src/communication/secrets.h` | ⚠️ 未检查 | 若存在，需确认是否已加入 `.gitignore` |

### 1.5 第五阶段 PWM 修复状态

- **提交记录**：
  - `a9112e3` (HEAD) fix(fan): sync PWM retry and startup handling
  - `b3edc45` fix(fan): improve PWM failure handling
- **分支基准**：`main` (d0d9865)
- **代码差异**：无未提交修改（`git diff HEAD src/control/fan_controller.cpp` 为空）
- **状态**：✅ 已提交到 `review/pwm-fix-2026-11-25` 分支

### 1.6 Git 跟踪状态

**已跟踪文件**（部分）：
- `README.md`
- `src/control/fan_controller.cpp/h`
- `src/sensors/dht_sensor.cpp/h`
- `src/communication/wifi_manager.cpp/h`
- `src/sensors/pir_sensor.cpp/h`
- `src/ai/ai_interface.cpp`
- `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md`
- 多个课程文档和实验记录

**未跟踪文件**（30+ 个）：
- 所有 PHASE 报告（PHASE1 至 PHASE6）
- 所有修复报告（DEF-001、DEF-002）
- 所有验证报告（COMPILATION_VERIFICATION、CONFIG_AUDIT 等）
- 根目录副本 `EXP-013-01-pwm-five-gear-hardware-test.md`
- `backend/`、`frontend/` 目录
- 多个构建日志（`build_log_*.txt`）

---

## 二、风险识别

### 2.1 高风险

| 风险 | 影响 | 建议操作 |
|---|---|---|
| **根目录存在编码错误的 EXP-013 副本** | 可能导致混淆、错误提交 | 删除或替换为正确版本 |
| **30+ 个未跟踪报告文件** | 项目资产分散、难以管理 | 统一纳入 Git 或归档 |
| **SmartFan2_GitHub_backup_before_sync_20261120 非 Git 仓库** | 备份不可用 | 确认是否可删除 |

### 2.2 中风险

| 风险 | 影响 | 建议操作 |
|---|---|---|
| **EXP-010、EXP-011 缺失** | 实验编号不连续 | 确认是否遗漏或编号错误 |
| **EXP-013 与 EXP-014 内容完全相同** | 重复实验记录 | 确认 EXP-014 是否为误创建 |
| **主分支为 `review/pwm-fix-2026-11-25` 而非 `main`** | 分支管理混乱 | 确认是否应合并回 main |

### 2.3 低风险

| 风险 | 影响 | 建议操作 |
|---|---|---|
| **多个工作区存在** | 状态分散、难以维护 | 清理或归档不需要的备份 |
| **secrets.h 若存在未加入 .gitignore** | 可能泄露敏感信息 | 检查并确认 |

---

## 三、推荐整合方案

### 3.1 方案 A：保守整合（推荐）

**目标**：保留所有资产，统一整理到主仓库

**操作步骤**：

1. **清理重复/错误文件**
   - 删除根目录 `EXP-013-01-pwm-five-gear-hardware-test.md`（编码错误）
   - 确认 EXP-014 是否保留（若为误创建则删除）

2. **纳入未跟踪报告**
   - 将所有 PHASE 报告、修复报告、验证报告加入 Git
   - 建议创建 `reports/` 目录统一存放

3. **分支整合**
   - 将 `review/pwm-fix-2026-11-25` 合并到 `main`
   - 删除已合并的临时分支

4. **工作区清理**
   - 删除 `SmartFan2_GitHub_backup_before_sync_20261120`（非 Git 仓库）
   - 保留 1-2 个主要备份即可

5. **更新 .gitignore**
   - 确认 `secrets.h`、`*.db`、构建产物已加入忽略列表

**预期结果**：
- 单一主仓库包含所有资产
- 分支结构清晰
- 无重复/错误文件

### 3.2 方案 B：最小化整合

**目标**：仅修复关键问题，保持现状

**操作步骤**：

1. 删除根目录编码错误的 EXP-013 副本
2. 确认 EXP-010/EXP-011 缺失原因
3. 检查 `.gitignore` 配置

**预期结果**：
- 仅修复最严重问题
- 保留现有工作区和分支结构

### 3.3 方案 C：重构整合

**目标**：重新规划目录结构，全面整理

**操作步骤**：

1. 按方案 A 清理重复/错误文件
2. 重新规划目录结构（参考 PHASE6 盘点结果）
3. 移动文件到新目录结构
4. 更新所有引用路径
5. 合并分支、清理工作区

**预期结果**：
- 完全重构的项目结构
- 清晰的资产分类
- 需要大量测试验证

---

## 四、需要用户批准的操作

### 4.1 必须批准

| 操作 | 风险等级 | 说明 |
|---|---|---|
| 删除根目录 `EXP-013-01-pwm-five-gear-hardware-test.md` | 低 | 编码错误，内容已存在于正确位置 |
| 确认 EXP-014 是否保留 | 中 | 内容与 EXP-013 完全相同 |
| 确认 EXP-010/EXP-011 是否遗漏 | 中 | 实验编号不连续 |

### 4.2 建议批准

| 操作 | 风险等级 | 说明 |
|---|---|---|
| 将所有报告文件加入 Git | 低 | 统一资产管理 |
| 合并 `review/pwm-fix-2026-11-25` 到 `main` | 中 | 分支整合 |
| 删除非 Git 仓库备份 | 低 | 清理无效备份 |
| 清理多余工作区 | 中 | 减少维护复杂度 |

### 4.3 可选操作

| 操作 | 风险等级 | 说明 |
|---|---|---|
| 重新规划目录结构 | 高 | 需要全面测试验证 |
| 创建归档仓库 | 低 | 保留历史快照 |

---

## 五、下一步行动建议

### 5.1 立即执行（用户批准后）

1. **删除错误文件**
   ```bash
   rm EXP-013-01-pwm-five-gear-hardware-test.md
   ```

2. **确认 EXP-014 状态**
   - 若为误创建：删除 `experiment/evidence/EXP-014/` 目录
   - 若有特殊意义：保留并补充说明

3. **补充实验编号**
   - 若 EXP-010/EXP-011 遗漏：从备份恢复
   - 若编号错误：更新文档说明

### 5.2 短期执行（1-2 周内）

1. **纳入所有报告到 Git**
   ```bash
   git add PHASE*.md DEF-*.md *_REPORT.md
   git commit -m "docs: add phase audit and verification reports"
   ```

2. **更新 .gitignore**
   - 确认敏感文件和构建产物已忽略

3. **分支整合**
   ```bash
   git checkout main
   git merge review/pwm-fix-2026-11-25
   ```

### 5.3 长期执行（1 个月内）

1. **工作区清理**
   - 保留主工作区和 1 个备份
   - 删除其他临时工作区

2. **文档完善**
   - 更新 README 说明项目结构
   - 补充实验编号说明

---

## 六、总结

### 6.1 已验证事实

- ✅ 9 个工作区 Git 状态已核实
- ✅ EXP-010/EXP-011 确实不存在（编号空缺）
- ✅ EXP-013 与 EXP-014 内容完全相同
- ✅ 根目录 EXP-013 副本存在编码错误
- ✅ secrets.h.example 为安全模板
- ✅ 数据库无敏感信息
- ✅ 第五阶段 PWM 修复已提交

### 6.2 尚未验证事项

- ⏳ EXP-010/EXP-011 缺失原因
- ⏳ EXP-014 创建意图
- ⏳ secrets.h 是否存在及是否已忽略
- ⏳ 各工作区内容一致性

### 6.3 主要风险

- 🔴 根目录编码错误文件
- 🟡 30+ 未跟踪报告
- 🟡 分支结构混乱
- 🟡 多余工作区

### 6.4 推荐方案

**方案 A（保守整合）**：在保留所有资产的前提下，清理错误文件、统一报告管理、整合分支、清理工作区。

---

**生成时间**：2026-11-27  
**审核状态**：等待用户批准  
**下一步**：用户审核方案并批准需要执行的操作
