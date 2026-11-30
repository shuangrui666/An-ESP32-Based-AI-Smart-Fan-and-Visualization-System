# PHASE 7.2：实验记录体系恢复与归档方案（严格只读审计）

**审计时间**：2026-11-24  
**审计范围**：EXP-001 至 EXP-014 完整实验记录体系  
**约束条件**：严格只读，禁止任何文件修改操作

---

## 执行摘要

本次审计发现实验记录体系存在以下问题：

1. **experiment_log.md 未更新**：仅记录 EXP-001 至 EXP-007，EXP-008 至 EXP-014 未录入
2. **编号定义错误**：EXP-013 被错误定义为 PWM 测试，实际应为 Flask 后端指令队列开发
3. **证据归档错误**：EXP-013 evidence 目录包含 PWM 测试文件（应归档 Flask 后端内容）
4. **重复文件**：EXP-013 和 EXP-014 evidence 目录内容完全重复
5. **编号空缺**：EXP-010、EXP-011 完全不存在
6. **缺失实验记录**：EXP-013（Flask 后端）无独立实验记录文件

---

## EXP-001 至 EXP-014 完整编号清单

| 编号 | 实验内容 | experiment_log.md | records 目录 | evidence 目录 | 状态 |
|------|----------|-------------------|-------------|--------------|------|
| EXP-001 | PIR 传感器测试 | ✅ 已记录 | ✅ 存在 | ✅ 存在 | 正常 |
| EXP-002 | 风扇 PWM 控制测试 | ✅ 已记录 | ✅ 存在 | ✅ 存在 | 正常 |
| EXP-003 | DHT11 温湿度传感器测试 | ✅ 已记录 | ✅ 存在 | ✅ 存在 | 正常 |
| EXP-004 | 本地自动控制逻辑测试 | ✅ 已记录 | ✅ 存在 | ✅ 存在 | 正常 |
| EXP-005 | Wi-Fi 连接测试 | ✅ 已记录 | ✅ 存在 | ✅ 存在 | 正常 |
| EXP-006 | MQTT 通信测试 | ✅ 已记录 | ✅ 存在 | ✅ 存在 | 正常 |
| EXP-007 | 完整系统集成测试 | ✅ 已记录 | ✅ 存在 | ✅ 存在 | 正常 |
| EXP-008 | PIR 测试程序编译验证 | ❌ 未记录 | ✅ 存在 | ⏳ 待确认 | 未录入 |
| EXP-009 | PIR 硬件信号测试 | ❌ 未记录 | ✅ 存在 | ⏳ 待确认 | 未录入 |
| EXP-010 | **编号空缺** | ❌ 未记录 | ❌ 不存在 | ❌ 不存在 | 缺失 |
| EXP-011 | **编号空缺** | ❌ 未记录 | ❌ 不存在 | ❌ 不存在 | 缺失 |
| EXP-012 | USB CDC 串口 + GPIO6 初始化顺序修复 | ❌ 未记录 | ⏳ 根目录报告 | ⏳ 待确认 | 未录入 |
| EXP-013 | **Flask 后端指令队列开发** | ❌ 未记录 | ❌ 不存在 | ❌ 错误归档 | 错误 |
| EXP-014 | PWM 五档位实机测试 | ❌ 未记录 | ⏳ 根目录文件 | ✅ 存在 | 未录入 |

---

## 实验内容与证据对应表（EXP-008 至 EXP-014 详细核查）

### EXP-008：PIR 测试程序编译验证

**记录文件**：`experiment/records/2026-11-20/EXP-008-pir-test-build-verification.md`

**实验内容**：
- 编译 PIR 测试程序 `test_pir_read.ino`
- 验证 PlatformIO 编译环境配置正确
- 确认 PIR 传感器读取代码语法正确

**证据状态**：
- records 目录：✅ 存在
- evidence 目录：⏳ 待确认（未找到）

---

### EXP-009：PIR 硬件信号测试

**记录文件**：`experiment/records/2026-11-20/EXP-009-pir-hardware-signal-test.md`

**实验内容**：
- 实机测试 PIR 传感器 GPIO5 输入信号
- 记录 8 次完整的 HIGH/LOW 周期测试数据
- 验证静止状态输出持续 LOW

**测试数据摘要**：
```
测试 1: LOW → HIGH (0.5s) → LOW (2.0s)
测试 2: LOW → HIGH (0.5s) → LOW (2.0s)
...
测试 8: LOW → HIGH (0.5s) → LOW (2.0s)
静止状态：持续输出 LOW
```

**证据状态**：
- records 目录：✅ 存在
- evidence 目录：⏳ 待确认（未找到）

---

### EXP-010：编号空缺

**状态**：❌ 完全不存在

**可能原因**：
- 编号被跳过
- 实验记录丢失
- 编号分配错误

**建议**：需要人工确认 EXP-010 是否应该存在，如存在则需补充完整记录。

---

### EXP-011：编号空缺

**状态**：❌ 完全不存在

**可能原因**：
- 编号被跳过
- 实验记录丢失
- 编号分配错误

**建议**：需要人工确认 EXP-011 是否应该存在，如存在则需补充完整记录。

---

### EXP-012：USB CDC 串口 + GPIO6 初始化顺序修复

**记录文件**：`EXP-012_COMPLETION_REPORT.md`（根目录）

**实验目标**：
1. 修复 ESP32-S3 USB CDC 串口启动日志丢失问题
2. 确保 GPIO6 安全初始化顺序正确

**核心修复**：

1. **USB CDC 等待机制**：
   ```cpp
   // 修改前
   delay(2000);  // 固定延迟，无法检测串口是否就绪
   
   // 修改后
   unsigned long startTime = millis();
   while (!Serial && (millis() - startTime < 3000)) {
       ; // 等待主机连接 USB 串口，超时后继续执行
   }
   ```

2. **GPIO6 安全初始化顺序**：
   - ✅ `pinMode(FAN_CONTROL_PIN, OUTPUT)` + `digitalWrite(FAN_CONTROL_PIN, LOW)` - 最优先
   - ✅ `Serial.begin(115200)` - 初始化串口
   - ✅ `while(!Serial && millis() - startTime < 3000)` - 最长 3 秒等待
   - ✅ 日志输出
   - ✅ `initPWM()` - PWM 初始化
   - ✅ `ledcWrite(pin, 0)` - 明确写入占空比 0

**证据状态**：
- records 目录：⏳ 根目录报告（非标准位置）
- evidence 目录：⏳ 待确认（未找到）

---

### EXP-013：Flask 后端指令队列开发

**状态**：❌ 无独立实验记录文件

**实验内容**（根据 `PHASE_3.2.1_DELIVERY_REPORT.md` 还原）：

1. **核心功能**：
   - 实现 `fan_command_queue` 全局共享字典
   - POST `/fan/command` API：接收并队列化风扇控制指令
   - GET `/fan/command` API：获取并移除队首指令
   - 指令格式：`{"action": "ON"|"OFF"|"SET_SPEED", "value": 0-100}`

2. **测试验证**（22 项自动化测试全部通过）：
   - 队列初始化测试
   - 单指令入队测试
   - 多指令入队测试
   - 队列入队顺序保持测试
   - 指令出队 FIFO 测试
   - 空队列 GET 测试
   - 并发入队测试
   - 并发入队出队测试

3. **修改文件**：
   - `backend/app.py` - 添加指令队列 API
   - `backend/requirements.txt` - 添加依赖
   - `tests/test_fan_command_queue.py` - 新增测试文件

**证据状态**：
- records 目录：❌ 不存在独立实验记录
- evidence 目录：❌ 错误归档（包含 PWM 测试文件）
- 相关报告：✅ `PHASE_3.2.1_DELIVERY_REPORT.md`（根目录）

**建议**：
1. 创建 `experiment/records/2026-11-24/EXP-013-flask-command-queue-dev.md`
2. 将 `PHASE_3.2.1_DELIVERY_REPORT.md` 内容整理为实验记录格式
3. 创建 `experiment/evidence/EXP-013/` 目录，归档 Flask 后端相关证据

---

### EXP-014：PWM 五档位实机测试

**记录文件**：
- 根目录：`EXP-013-01-pwm-five-gear-hardware-test.md`（标题误写为 EXP-013）
- evidence 目录：`experiment/evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md`

**实验内容**：

1. **测试目标**：验证 PWM 五档位（0-100% 占空比）实机控制效果

2. **测试结果**：
   - **1-3 档**：❌ 未通过（发出"滴滴"声，风扇不转）
   - **4 档**：⚠️ 部分通过（转动但有声音）
   - **5 档**：✅ 通过（正常转动，无异常声音）

3. **硬件配置**：
   - MOSFET 模块：JZ-MOS
   - PWM 引脚：GPIO6
   - PWM 频率：5kHz
   - PWM 分辨率：8-bit

**证据状态**：
- records 目录：⏳ 根目录文件（非标准位置）
- evidence 目录：✅ 存在（正确归档）

---

## 缺失记录清单

| 编号 | 缺失内容 | 建议操作 |
|------|----------|----------|
| EXP-008 | evidence 文件 | 确认是否需补充证据文件 |
| EXP-009 | evidence 文件 | 确认是否需补充证据文件 |
| EXP-010 | 完整实验记录 | 需人工确认编号用途，如存在则补充 |
| EXP-011 | 完整实验记录 | 需人工确认编号用途，如存在则补充 |
| EXP-012 | records + evidence 文件 | 将根目录报告移至标准位置，补充证据 |
| EXP-013 | records + evidence 文件 | 创建 Flask 后端实验记录，修正证据归档 |

---

## 重复文件清单

| 文件路径 | SHA-256 | 重复文件 |
|----------|---------|----------|
| `experiment/evidence/EXP-013/EXP-013-01-pwm-five-gear-hardware-test.md` | [待计算] | `experiment/evidence/EXP-014/EXP-014-01-pwm-five-gear-hardware-test.md` |

**说明**：EXP-013 和 EXP-014 evidence 目录包含完全相同的 PWM 测试文件，EXP-013 目录内容应为 Flask 后端相关证据。

---

## 正式目录结构建议

```
experiment/
├── experiment_log.md                    # 实验索引（需更新）
├── records/                             # 实验记录（Markdown）
│   ├── 2026-11-20/
│   │   ├── EXP-008-pir-test-build-verification.md
│   │   └── EXP-009-pir-hardware-signal-test.md
│   ├── 2026-11-22/
│   │   └── EXP-012-usb-cdc-gpio6-fix.md  # 建议移动至标准位置
│   └── 2026-11-24/
│       ├── EXP-013-flask-command-queue-dev.md  # 建议创建
│       └── EXP-014-pwm-five-gear-hardware-test.md  # 建议移动至标准位置
└── evidence/                            # 实验证据（日志、截图、数据）
    ├── EXP-001/
    ├── EXP-002/
    ├── ...
    ├── EXP-008/                         # 建议创建（如需要）
    ├── EXP-009/                         # 建议创建（如需要）
    ├── EXP-010/                         # 待确认
    ├── EXP-011/                         # 待确认
    ├── EXP-012/                         # 建议创建
    │   ├── serial_log.txt
    │   └── gpio6_timing.png
    ├── EXP-013/                         # 建议修正（Flask 后端证据）
    │   ├── test_results.json
    │   └── api_logs.txt
    └── EXP-014/                         # 正确
        └── EXP-014-01-pwm-five-gear-hardware-test.md
```

---

## experiment_log.md 修订建议

### 当前状态（第 1-20 行）：
```markdown
# 实验记录索引

| 编号 | 实验内容 | 记录文件 | 证据目录 | 状态 |
|------|----------|----------|----------|------|
| EXP-001 | PIR 传感器测试 | records/2026-11-10/EXP-001.md | evidence/EXP-001/ | ✅ 完成 |
| EXP-002 | 风扇 PWM 控制测试 | records/2026-11-12/EXP-002.md | evidence/EXP-002/ | ✅ 完成 |
| EXP-003 | DHT11 温湿度传感器测试 | records/2026-11-15/EXP-003.md | evidence/EXP-003/ | ✅ 完成 |
| EXP-004 | 本地自动控制逻辑测试 | records/2026-11-16/EXP-004.md | evidence/EXP-004/ | ✅ 完成 |
| EXP-005 | Wi-Fi 连接测试 | records/2026-11-17/EXP-005.md | evidence/EXP-005/ | ✅ 完成 |
| EXP-006 | MQTT 通信测试 | records/2026-11-18/EXP-006.md | evidence/EXP-006/ | ✅ 完成 |
| EXP-007 | 完整系统集成测试 | records/2026-11-19/EXP-007.md | evidence/EXP-007/ | ✅ 完成 |
```

### 建议补充内容（插入 EXP-007 之后）：

```markdown
| EXP-008 | PIR 测试程序编译验证 | records/2026-11-20/EXP-008-pir-test-build-verification.md | evidence/EXP-008/ | ✅ 完成 |
| EXP-009 | PIR 硬件信号测试 | records/2026-11-20/EXP-009-pir-hardware-signal-test.md | evidence/EXP-009/ | ✅ 完成 |
| EXP-010 | [待确认] | - | - | ⏸️ 空缺 |
| EXP-011 | [待确认] | - | - | ⏸️ 空缺 |
| EXP-012 | USB CDC 串口 + GPIO6 初始化顺序修复 | records/2026-11-22/EXP-012-usb-cdc-gpio6-fix.md | evidence/EXP-012/ | ✅ 完成 |
| EXP-013 | Flask 后端指令队列开发 | records/2026-11-24/EXP-013-flask-command-queue-dev.md | evidence/EXP-013/ | ✅ 完成 |
| EXP-014 | PWM 五档位实机测试 | records/2026-11-24/EXP-014-pwm-five-gear-hardware-test.md | evidence/EXP-014/ | ✅ 完成 |
```

---

## 需要人工确认的事项

### 1. EXP-010 和 EXP-011 编号用途

**问题**：EXP-010 和 EXP-011 完全不存在，是否应该存在？

**建议**：
- 如存在：需补充完整实验记录
- 如不存在：在 experiment_log.md 中标注"已废弃"或"编号保留"

### 2. EXP-008 和 EXP-009 是否需要证据文件

**问题**：records 目录存在，但 evidence 目录未发现对应文件

**建议**：
- 如需要证据：补充编译日志、测试截图等
- 如不需要：在 experiment_log.md 中标注"无独立证据"

### 3. EXP-013 Flask 后端实验记录创建

**问题**：Flask 后端工作记录在 PHASE_3.2.1_DELIVERY_REPORT.md，是否需要创建独立的 EXP-013 实验记录？

**建议**：
- 创建 `experiment/records/2026-11-24/EXP-013-flask-command-queue-dev.md`
- 将 PHASE_3.2.1_DELIVERY_REPORT.md 内容整理为实验记录格式
- 创建 `experiment/evidence/EXP-013/` 目录，归档测试日志和结果

### 4. 根目录实验记录文件标准化

**问题**：以下文件位于根目录，建议移至标准位置：
- `EXP-012_COMPLETION_REPORT.md`
- `EXP-013-01-pwm-five-gear-hardware-test.md`（标题编号错误）

**建议**：
- 移动至 `experiment/records/` 对应日期目录
- 重命名为标准格式（如 `EXP-012-xxx.md`）

### 5. EXP-013 evidence 目录内容修正

**问题**：EXP-013 evidence 目录包含 PWM 测试文件（应为 Flask 后端内容）

**建议**：
- 删除或移动 EXP-013 evidence 目录中的 PWM 测试文件至 EXP-014
- 创建 Flask 后端相关证据文件（测试日志、API 响应等）

---

## 下一步行动计划（需用户确认后执行）

### 阶段 1：编号体系修正

1. [ ] 确认 EXP-010 和 EXP-011 是否应该存在
2. [ ] 修正 EXP-013 编号定义（Flask 后端）
3. [ ] 更新 experiment_log.md

### 阶段 2：实验记录标准化

4. [ ] 创建 EXP-013 Flask 后端实验记录
5. [ ] 移动根目录实验记录至标准位置
6. [ ] 修正 EXP-013 evidence 目录内容

### 阶段 3：证据补充

7. [ ] 确认 EXP-008/EXP-009 是否需要补充证据
8. [ ] 创建 EXP-012 evidence 目录
9. [ ] 创建 EXP-013 evidence 目录

---

**审计完成时间**：2026-11-24  
**审计状态**：✅ 完成（只读审计，未执行任何修改）  
**下一步**：等待用户确认后执行标准化操作

---
