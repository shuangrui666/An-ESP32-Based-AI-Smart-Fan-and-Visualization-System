# SmartFan 2.0 项目资产整理 - 第一阶段只读核查报告

**生成时间**: 2026-11-27  
**核查范围**: 本地 8 个工作区  
**核查类型**: 只读增量核查（严格禁止任何修改操作）

---

## 一、工作区存在性核查总表

| # | 工作区路径 | 存在状态 | Git 仓库 | 当前分支 | HEAD 提交 | 远程地址 |
|---|-----------|---------|---------|---------|----------|---------|
| 1 | `E:\PlatformIOProjects\SmartFan2` | ✅ 存在 | ✅ 是 | `main` | `833a35e` | 未配置 |
| 2 | `E:\PlatformIOProjects\SmartFan2_backup_20261114` | ✅ 存在 | ❓ 未检查 | - | - | - |
| 3 | `E:\PlatformIOProjects\SmartFan2_delivery` | ✅ 存在 | ✅ 是 | `delivery-20261124` | `f946125` | `origin` (GitHub) |
| 4 | `E:\PlatformIOProjects\SmartFan2_EXP013_main_sync` | ✅ 存在 | ✅ 是 | `docs/add-exp013-to-main` | `d79fd8f` | `origin` (GitHub) |
| 5 | `E:\PlatformIOProjects\SmartFan2_GitHub` | ✅ 存在 | ✅ 是 | `review/pwm-fix-2026-11-25` | `a9112e3` | `origin` (GitHub) |
| 6 | `E:\PlatformIOProjects\SmartFan2_GitHub_backup_20261124` | ✅ 存在 | ✅ 是 | `main` | `未检查` | `origin` (GitHub) |
| 7 | `E:\PlatformIOProjects\SmartFan2_GitHub_backup_before_sync_20261120` | ✅ 存在 | ❌ 非 Git 仓库 | - | - | - |
| 8 | `E:\PlatformIOProjects\SmartFan2_main_sync_check` | ✅ 存在 | ✅ 是 | `delivery/integrated-2026-11-25` | `08e03c5` | `origin` (GitHub) |

**说明**:
- 工作区 7 被确认为纯文件备份（非 git 仓库），预期行为
- 工作区 2 未进行 git 状态检查，可能为早期备份

---

## 二、远程分支对照表

**远程仓库**: `origin` (GitHub)

| 远程分支名称 | 对应本地分支 | 最新提交 | 说明 |
|-------------|-------------|---------|------|
| `origin/main` | `main` | `d79fd8f` | 主开发分支 |
| `origin/review/pwm-fix-2026-11-25` | `review/pwm-fix-2026-11-25` | `a9112e3` | PWM 修复审查分支 |
| `origin/docs/reconcile-2026-11-19` | - | - | 文档 reconciling 分支（已过期） |

---

## 三、各工作区分支与 HEAD 状态

| 工作区 | 本地分支列表 | 当前分支 | HEAD 提交 | 与远程 main 关系 |
|--------|-------------|---------|----------|----------------|
| **SmartFan2_GitHub** | `main`, `delivery-20261124`, `delivery/integrated-2026-11-25`, `docs/add-exp013-to-main`, `local-delivery-save-20261124`, `review/pwm-fix-2026-11-25` | `review/pwm-fix-2026-11-25` | `a9112e3` | **领先 3 提交** |
| **SmartFan2_delivery** | 同上 | `delivery-20261124` | `f946125` | **落后于 main** |
| **SmartFan2_EXP013_main_sync** | 同上 | `docs/add-exp013-to-main` | `d79fd8f` | **与 main 同步** |
| **SmartFan2_main_sync_check** | 同上 | `delivery/integrated-2026-11-25` | `08e03c5` | **落后 main 1 提交** |
| **SmartFan2** | - | `main` | `833a35e` | 无远程，本地旧版本 |

---

## 四、独有提交清单

### 4.1 SmartFan2_GitHub 领先远程 main 的提交（3 个）

| 提交哈希 | 提交信息 | 说明 |
|---------|---------|------|
| `a9112e3` | fix(fan): sync PWM retry and startup handling | PWM 失败处理同步 |
| `35e5ad6` | Add files via upload | 文件上传 |
| `ebc3625` | docs(experiment): record EXP-013 PWM five-gear hardware test | EXP-013 五挡位硬件测试记录 |
| `b3edc45` | fix(fan): improve PWM failure handling | PWM 失败处理改进 |

**这些提交位于分支**: `review/pwm-fix-2026-11-25`

### 4.2 SmartFan2_delivery 领先远程 main 的提交

**无** - 该工作区当前落后于远程 main 分支

### 4.3 SmartFan2_EXP013_main_sync 独有提交

**无** - 该工作区 HEAD (`d79fd8f`) 与远程 main 同步

### 4.4 SmartFan2_main_sync_check 领先远程 main 的提交

**无** - 该工作区落后于远程 main 1 个提交

---

## 五、落后于远程 main 的情况

| 工作区 | 当前分支 | 落后提交数 | 落后提交 |
|--------|---------|-----------|---------|
| SmartFan2_delivery | `delivery-20261124` | 36+ | 主要为文档更新提交 |
| SmartFan2_main_sync_check | `delivery/integrated-2026-11-25` | 1 | `d79fd8f docs(experiment): add EXP-013 five-gear hardware test` |

---

## 六、未提交文件清单

### 6.1 SmartFan2_GitHub（主工作区）

**未跟踪文件数量**: 63 个

**主要未跟踪文件类别**:
- 报告文件（25 个 MD 文件在根目录）:
  - `AUTO_FAN_CONTROL_IMPLEMENTATION.md`
  - `BACKEND_HTTP_VERIFICATION.md`
  - `DEF-001_REPAIR_REPORT.md`
  - `DEF-002_COMMAND_POLLING_ARCHITECTURE_FIX.md`
  - `DEPLOYMENT_REPORT.md`
  - `EXP-012_COMPLETION_REPORT.md`
  - `FRONTEND_FIX_REPORT.md`
  - `FRONTEND_MANUAL_CONTROL_DEBUG_REPORT.md`
  - `FRONTEND_MANUAL_CONTROL_TEST_GUIDE.md`
  - `MANUAL_CONTROL_FINAL_FIX_REPORT.md`
  - `MANUAL_CONTROL_FIX_REPORT.md`
  - `PHASE_3.2.1_DELIVERY_REPORT.md`
  - `PHASE_3.2.2_DELIVERY_REPORT.md`
  - `PROJECT_COMPLETE.md`
  - 等...

- 测试源代码:
  - `src/test_dht11_main.cpp`
  - `src/test_fan_simple.cpp`
  - `src/test_mosfet_standalone.cpp`
  - `src/test_pir_main.cpp`

- 后端代码: `backend/` 目录
- 前端代码: `frontend/` 目录
- 实验审计: `experiment/audits/`
- AI 模块: `src/ai/`
- 通信模块: `src/communication/`
- 控制模块: `src/control/`

**未暂存修改**:
- `platformio.ini`
- `src/sensors/dht_sensor.cpp`
- `src/sensors/dht_sensor.h`
- `src/test_dht11_main.cpp`
- `src/main.cpp`
- `src/control/fan_controller.cpp` (新增)
- `src/control/fan_controller.h` (新增)

### 6.2 SmartFan2（原始工作区）

**未跟踪文件数量**: 12 个

**未暂存修改**:
- `platformio.ini`
- `src/main.cpp`

### 6.3 SmartFan2_delivery

**未跟踪文件数量**: 0 个（工作区干净）

---

## 七、版本差异分析

### 7.1 最近 5 次提交变更统计（SmartFan2_GitHub）

| 文件 | 变更类型 | 说明 |
|------|---------|------|
| `README.md` | 修改 | 文档更新 |
| `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md` | 新增 | EXP-013 五挡位测试证据 |
| `experiment/audits/2026-11-20/EXP-008-pir-test-build-verification.md` | 新增 | EXP-008 PIR 测试构建验证 |
| `experiment/audits/2026-11-20/EXP-009-pir-hardware-signal-test.md` | 新增 | EXP-009 PIR 硬件信号测试 |
| `fan_controller.cpp` | 新增 | 风扇控制器实现 (621 行) |
| `platformio.ini` | 修改 | 配置更新 |
| `src/control/fan_controller.cpp` | 新增 | 风扇控制器源码 |
| `src/control/fan_controller.h` | 新增 | 风扇控制器头文件 |
| `src/main.cpp` | 修改 | 主程序更新 |
| `src/sensors/dht_sensor.cpp/h` | 修改 | DHT 传感器驱动 |
| `src/test_dht11_main.cpp` | 修改 | DHT11 测试程序 |

**总计**: 12 个文件，2338 行新增，47 行删除

### 7.2 同名文件内容差异识别

**需要进一步核查的文件**:
- `platformio.ini` - 在 SmartFan2、SmartFan2_GitHub、SmartFan2_delivery 中均有修改
- `src/main.cpp` - 多个工作区存在不同版本
- `src/sensors/dht_sensor.cpp/h` - EXP-012 相关修改

---

## 八、实验资料分布

### 8.1 实验证据目录结构

| 工作区 | EXP-005 | EXP-008~012 | EXP-013 | EXP-014 | 总计 |
|--------|---------|------------|---------|---------|------|
| SmartFan2_GitHub | ✅ evidence/EXP-005 | ✅ experiment/evidence/ | ✅ experiment/evidence/EXP-013/ | ✅ experiment/ | 28 个证据文件 |
| SmartFan2_EXP013_main_sync | - | - | - | ✅ experiment/ (61 个文件) | 61 个文件 |
| SmartFan2_delivery | - | - | - | - | 已清理 |

### 8.2 实验编号文档分布

**EXP-013 相关**:
- `SmartFan2_GitHub/experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md`
- `SmartFan2_EXP013_main_sync` - 同步工作区，分支 `docs/add-exp013-to-main`

**EXP-014 相关**:
- `SmartFan2_EXP013_main_sync/experiment/system_test_log.md` - 有 EXP-014 实验记录修改
- `SmartFan2_EXP013_main_sync/experiment/experiment_log.md` - 有 EXP-014 相关更新

**EXP-008~012 相关**:
- `SmartFan2_GitHub/experiment/audits/2026-11-20/` - PIR 测试构建验证和硬件信号测试

---

## 九、重要发现

### 9.1 潜在重复工作区

| 工作区对 | 相似性 | 建议 |
|---------|-------|------|
| SmartFan2_GitHub_backup_20261124 vs SmartFan2_GitHub | 高度相似（16 个 MD 文件相同） | 需进一步内容对比确认是否可删除 |
| SmartFan2_GitHub_backup_before_sync_20261120 | 纯文件备份（非 git） | 可能为同步前快照，需确认用途 |

### 9.2 未同步的提交

1. **SmartFan2_GitHub 的 PWM 修复分支** (`review/pwm-fix-2026-11-25`) 领先 main 分支 3 个提交，包含重要的 PWM 失败处理改进
2. **SmartFan2_delivery** 落后 main 分支 36+ 个提交，主要为文档更新
3. **SmartFan2_main_sync_check** 落后 main 分支 1 个提交（EXP-013 文档）

### 9.3 实验资料完整性

- **EXP-005**: 仅在 `evidence/EXP-005/` 有独立目录
- **EXP-008~012**: 集中在 `experiment/audits/2026-11-20/`
- **EXP-013**: 已同步到 main 分支，有独立证据目录
- **EXP-014**: 仅在 SmartFan2_EXP013_main_sync 工作区有记录，**尚未同步到 main**

### 9.4 未提交的重要修改

**SmartFan2_GitHub 工作区**:
- `fan_controller.cpp/h` - 完整的风扇控制器实现（621+243 行）
- 大量测试代码未提交
- 后端/前端完整代码未提交

---

## 十、风险与注意事项

### 10.1 高风险项

1. **EXP-014 实验记录仅在同步工作区** - 可能遗漏到主仓库
2. **PWM 修复分支未合并到 main** - 关键控制逻辑改进未生效
3. **主工作区 63 个未跟踪文件** - 可能包含未备份的重要代码

### 10.2 中风险项

1. **多个工作区存在同名不同内容文件** - 需确认哪个版本为权威
2. **原始工作区 SmartFan2 有未提交修改** - 可能丢失
3. **备份工作区用途不明** - 可能包含重要历史版本

### 10.3 低风险项

1. **文档更新未同步** - 主要为历史文档归档
2. **测试代码分散** - 不影响生产代码

---

## 十一、建议后续操作

### 11.1 第二阶段核查建议

1. **内容差异对比**: 对同名文件进行 MD5/SHA256 校验，识别真正重复 vs 内容不同的文件
2. **EXP-014 同步**: 确认 EXP-014 实验记录是否需要合并到 main
3. **PWM 修复合并**: 评估 `review/pwm-fix-2026-11-25` 分支是否可以合并
4. **备份清理评估**: 确认各备份工作区的保留价值

### 11.2 禁止执行的操作（当前阶段）

- ❌ 不移动、复制、删除任何文件
- ❌ 不执行 git reset、git clean
- ❌ 不执行 merge、rebase、cherry-pick
- ❌ 不切换分支
- ❌ 不执行 build、upload
- ❌ 不执行 commit、push
- ❌ 不创建新的工作区

---

## 附录 A：核查命令记录

```bash
# 工作区存在性检查
cd E:\PlatformIOProjects\SmartFan2_* && git status

# 分支与 HEAD 检查
git branch -a && git rev-parse HEAD

# 与远程 main 的提交差异
git log --oneline origin/main..HEAD  # 领先提交
git log --oneline HEAD..origin/main  # 落后提交

# 未跟踪文件统计
git status --porcelain | findstr /c:"??" | find /c /v ""

# 文件变更统计
git diff --stat HEAD~5
```

---

**报告生成完成**  
**下一阶段**: 等待用户确认后进行内容差异深度对比
