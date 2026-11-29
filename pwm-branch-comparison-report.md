# PWM 修复分支对比报告

**生成时间**: 2026-11-28  
**当前分支**: `review/pwm-fix-2026-11-25`

---

## 1. 分支概览

| 分支名 | 提交数 (vs main) | 最新提交 | 包含 PWM 代码 |
|--------|----------------|---------|-------------|
| `review/pwm-fix-2026-11-25` | 4 个 | `a9112e3` fix(fan): sync PWM retry and startup handling | ✅ |
| `local-delivery-save-20261124` | 1 个 | `b3edc45` fix(fan): improve PWM failure handling | ✅ |
| `fix/pwm-error-handling-2026-11-27` | 56 个 | `d79fd8f` docs(experiment): add EXP-013 five-gear hardware test | ❌ |
| `delivery-20261124` | 24 个 | `f946125` docs: update frontend and backend implementation status | ❌ |

---

## 2. 各分支提交历史详情

### 2.1 review/pwm-fix-2026-11-25 (推荐分支)
```
a9112e3 fix(fan): sync PWM retry and startup handling  ← 最新修复
35e5ad6 Add files via upload
ebc3625 docs(experiment): record EXP-013 PWM five-gear hardware test
b3edc45 fix(fan): improve PWM failure handling  ← 继承自 local-delivery-save-20261124
```

**特点**:
- 包含最完整的 PWM 修复逻辑
- 在 `local-delivery-save-20261124` 基础上增加了 PWM 重试同步和启动处理
- 包含 EXP-013 实验记录文档

### 2.2 local-delivery-save-20261124
```
b3edc45 fix(fan): improve PWM failure handling
```

**特点**:
- 基础 PWM 故障处理修复
- 与 `review/pwm-fix-2026-11-25` 的 `src/main.cpp` **无差异**
- 缺少后续的 PWM 同步修复

### 2.3 fix/pwm-error-handling-2026-11-27 (分支名误导)
```
d79fd8f docs(experiment): add EXP-013 five-gear hardware test
08e03c5 docs: estimate borrowed hardware cost in smart fan BOM
36cd09e Add files via upload
4abdab2 docs: clarify lab-loaned components and project cost accounting
... (共 56 个文档更新提交)
c28ba92 docs: record ESP32-S3 fan controller build fixes
```

**特点**:
- **分支名包含"pwm-error-handling"但实际无 PWM 代码修复**
- 56 个提交全部为文档更新
- 包含 EXP-013 实验记录，但无代码层面的 PWM 修复
- `src/main.cpp` 与 `review/pwm-fix-2026-11-25` 有**显著差异**，缺少 PWM 控制逻辑

### 2.4 delivery-20261124
```
f946125 docs: update frontend and backend implementation status
3afb97d docs: archive ESP32 build verification logs
3952f45 docs: archive historical frontend versions
2fefcec chore: consolidate SmartFan project files and evidence
... (共 24 个提交，全部为文档/归档)
c28ba92 docs: record ESP32-S3 fan controller build fixes
```

**特点**:
- 24 个提交全部为文档更新和文件整理
- **无 PWM 代码修复**
- `src/main.cpp` 与 `review/pwm-fix-2026-11-25` 有**显著差异**，缺少 PWM 控制逻辑

---

## 3. src/main.cpp 代码差异总结

### 3.1 有 PWM 代码的分支
- ✅ `review/pwm-fix-2026-11-25`
- ✅ `local-delivery-save-20261124` (与上述分支 main.cpp 完全相同)

**包含的关键功能**:
1. **PWM 风扇控制逻辑**
   - LEDC API 配置
   - 5 档风速控制 (0-100% 占空比)
   - PWM 错误处理与重试机制

2. **状态机实现**
   - `IDLE` → `SOFT_START` → `RUNNING` → `SOFT_STOP`
   - 软启动/软停止平滑过渡

3. **PIR + 温度联动控制**
   - `TEMP_START_THRESHOLD=28℃` / `TEMP_STOP_THRESHOLD=26℃`
   - AUTO/MANUAL 模式切换
   - `handlePIRAndFanControl()` 函数

4. **远程指令处理 (Phase 3.2.2)**
   - `executeCommand()` 执行指令
   - `handleRemoteCommand()` 轮询与 ACK

### 3.2 无 PWM 代码的分支
- ❌ `fix/pwm-error-handling-2026-11-27`
- ❌ `delivery-20261124`

**缺失功能**:
- 无 PWM 风扇控制逻辑
- 无状态机实现
- 无 PIR+ 温度联动控制
- 仅有基础框架和文档

---

## 4. 关键发现

1. **分支命名误导**: `fix/pwm-error-handling-2026-11-27` 分支名虽含"pwm-error-handling"，但实际只包含文档更新，**无任何 PWM 代码修复**。

2. **有效修复分支**: 只有 `review/pwm-fix-2026-11-25` 和 `local-delivery-save-20261124` 包含 PWM 代码修复。

3. **最佳选择**: `review/pwm-fix-2026-11-25` 是最完整的版本：
   - 继承 `local-delivery-save-20261124` 的基础 PWM 修复
   - 额外增加 PWM 重试同步和启动处理
   - 包含 EXP-013 实验记录

4. **文档分支**: `delivery-20261124` 和 `fix/pwm-error-handling-2026-11-27` 主要用于文档归档，不含代码修复。

---

## 5. 推荐建议

### 5.1 代码部署
**推荐使用**: `review/pwm-fix-2026-11-25`

理由:
- 包含最完整的 PWM 修复逻辑
- 已同步最新的 PWM 重试和启动处理
- 有完整的实验记录文档支持

### 5.2 分支清理建议
考虑删除或重命名误导性的分支:
- `fix/pwm-error-handling-2026-11-27` - 建议重命名为 `docs/exp013-archive` 或类似名称，避免混淆

---

## 6. 附录：Git 命令参考

```bash
# 查看所有分支
git branch -a

# 比较两个分支的 main.cpp 差异
git diff review/pwm-fix-2026-11-25..local-delivery-save-20261124 -- src/main.cpp
git diff review/pwm-fix-2026-11-25..fix/pwm-error-handling-2026-11-27 -- src/main.cpp
git diff review/pwm-fix-2026-11-25..delivery-20261124 -- src/main.cpp

# 查看各分支独有的提交
git log --oneline main..review/pwm-fix-2026-11-25
git log --oneline main..local-delivery-save-20261124
git log --oneline main..fix/pwm-error-handling-2026-11-27
git log --oneline main..delivery-20261124

# 切换到推荐分支
git checkout review/pwm-fix-2026-11-25
```

---

**报告结束**
