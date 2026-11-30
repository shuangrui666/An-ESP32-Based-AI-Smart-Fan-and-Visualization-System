# EXP-013：Flask 后端指令队列 API 测试证据

- **实验日期：** 2026-11-23
- **项目：** ESP32-S3 AI Smart Fan
- **实验对象：** Flask 后端指令队列系统
- **测试类型：** 自动化单元测试
- **测试框架：** Python unittest

## 1. 测试概述

本次测试验证 Phase 3.2.1 Flask 后端指令队列的核心功能，包括指令创建、状态管理、模式切换、ACK 确认等 22 项测试用例。

## 2. 测试文件

- **测试脚本：** `backend/test_command_queue.py`
- **测试结果：** `backend/test_results.json`
- **被测代码：** `backend/app.py`

## 3. 测试环境与依赖

| 依赖项 | 版本 |
|---|---|
| Python | 待确认 |
| Flask | 待确认 |
| unittest | 内置 |

## 4. 测试用例清单

### 4.1 指令创建与 ID 生成（3 项）

| 用例编号 | 测试内容 | 预期结果 |
|---|---|---|
| TC-013-01 | 创建有效风扇控制指令 | 返回唯一 command_id，状态为 pending |
| TC-013-02 | 创建指令时验证档位范围（0-5） | 档位超出范围返回错误 |
| TC-013-03 | 创建指令时验证模式（AUTO/MANUAL） | 无效模式返回错误 |

### 4.2 指令状态机（6 项）

| 用例编号 | 测试内容 | 预期结果 |
|---|---|---|
| TC-013-04 | 新创建指令状态为 pending | 状态正确 |
| TC-013-05 | 指令被 ESP32 获取后状态为 executing | 状态流转正确 |
| TC-013-06 | ESP32 返回成功 ACK 后状态为 success | 状态流转正确 |
| TC-013-07 | ESP32 返回失败 ACK 后状态为 failed | 状态流转正确 |
| TC-013-08 | 指令超过 5 分钟有效期后状态为 expired | 过期处理正确 |
| TC-013-09 | 手动取消指令后状态为 cancelled | 取消操作正确 |

### 4.3 AUTO/MANUAL 模式管理（3 项）

| 用例编号 | 测试内容 | 预期结果 |
|---|---|---|
| TC-013-10 | 切换至 AUTO 模式 | 模式更新成功 |
| TC-013-11 | 切换至 MANUAL 模式 | 模式更新成功 |
| TC-013-12 | 查询当前模式 | 返回正确模式值 |

### 4.4 ACK 确认机制（4 项）

| 用例编号 | 测试内容 | 预期结果 |
|---|---|---|
| TC-013-13 | ESP32 首次发送 ACK | ACK 被接受，指令状态更新 |
| TC-013-14 | ESP32 重复发送相同 ACK | 重复 ACK 被忽略，不重复处理 |
| TC-013-15 | ESP32 发送未知 command_id 的 ACK | 返回错误 |
| TC-013-16 | ESP32 发送已过期指令的 ACK | 返回错误 |

### 4.5 指令查询与队列管理（3 项）

| 用例编号 | 测试内容 | 预期结果 |
|---|---|---|
| TC-013-17 | 查询 pending 状态指令 | 返回队列头部指令 |
| TC-013-18 | 查询指定 command_id 的指令详情 | 返回完整指令信息 |
| TC-013-19 | 查询所有指令列表 | 返回所有指令（含历史） |

### 4.6 线程安全（3 项）

| 用例编号 | 测试内容 | 预期结果 |
|---|---|---|
| TC-013-20 | 并发创建多条指令 | 每条指令 ID 唯一，无冲突 |
| TC-013-21 | 并发 ACK 同一指令 | 只有一个 ACK 被接受 |
| TC-013-22 | 并发查询和更新指令状态 | 数据一致性保持 |

## 5. 测试结果摘要

| 统计项 | 数值 |
|---|---|
| 测试用例总数 | 22 |
| 通过数量 | 22 |
| 失败数量 | 0 |
| 跳过数量 | 0 |
| 通过率 | 100% |

## 6. 测试输出样例

### 6.1 创建指令请求/响应

```http
POST /api/command/create HTTP/1.1
Content-Type: application/json

{
  "gear": 3,
  "mode": "MANUAL"
}

HTTP/1.1 200 OK
{
  "command_id": "cmd_20261123_abc123",
  "status": "pending",
  "gear": 3,
  "mode": "MANUAL",
  "created_at": "2026-11-23T10:30:00Z",
  "expires_at": "2026-11-23T10:35:00Z"
}
```

### 6.2 ESP32 获取指令请求/响应

```http
GET /api/command/poll HTTP/1.1

HTTP/1.1 200 OK
{
  "command_id": "cmd_20261123_abc123",
  "status": "executing",
  "gear": 3,
  "mode": "MANUAL"
}
```

### 6.3 ESP32 发送 ACK 请求/响应

```http
POST /api/command/ack HTTP/1.1
Content-Type: application/json

{
  "command_id": "cmd_20261123_abc123",
  "success": true
}

HTTP/1.1 200 OK
{
  "status": "success",
  "message": "ACK received"
}
```

## 7. 测试证据边界

- 本记录依据 Phase 3.2.1 交付摘要编写
- 测试结果为交付方报告，未独立复测
- 原始测试输出（`test_results.json`）待交叉归档
- 当前指令队列为内存存储，Flask 进程重启会丢失数据

## 8. 后续待补充证据

1. 原始 `test_results.json` 完整内容
2. 实际 API 调用的 curl 命令示例
3. Flask 服务器日志（包含请求/响应）
4. 指令队列内存结构的快照
5. 并发测试的具体执行方式

## 9. 结论

Phase 3.2.1 后端指令队列的 22 项自动化测试全部通过，确认实现了：
- 唯一 command_id 生成
- 完整的指令状态机（6 种状态）
- AUTO/MANUAL 模式管理
- 重复 ACK 处理
- 线程安全保护

但本阶段仅为后端基础，不代表端到端控制链路已完成。

---
**记录状态：** 测试证据归档中；待补充原始测试输出
