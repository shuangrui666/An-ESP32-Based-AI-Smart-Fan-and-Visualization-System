"""
端到端命令链路测试
验证：前端 POST 创建命令 → 后端 GET 获取命令 的完整流程
"""

import requests
import json
import time

# 配置
BACKEND_URL = "http://127.0.0.1:5000"
DEVICE_ID = "smartfan001"

def test_end_to_end_command():
    """测试完整的命令链路"""
    
    print("=" * 60)
    print("端到端命令链路测试")
    print("=" * 60)
    
    # 步骤 1: POST 创建命令
    print("\n[步骤 1] 创建命令 (POST /api/fan/command)")
    command_payload = {
        "mode": "manual",
        "gear": 3,
        "esp32_id": DEVICE_ID
    }
    
    print(f"请求数据：{json.dumps(command_payload, indent=2)}")
    
    try:
        post_response = requests.post(
            f"{BACKEND_URL}/api/fan/command",
            json=command_payload,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"响应状态码：{post_response.status_code}")
        post_result = post_response.json()
        print(f"响应数据：{json.dumps(post_result, indent=2)}")
        
        if post_response.status_code != 200 or post_result.get("status") != "success":
            print("❌ POST 创建命令失败")
            return False
        
        command_id = post_result.get("command_id")
        print(f"✅ 命令创建成功，command_id: {command_id}")
        
    except Exception as e:
        print(f"❌ POST 请求失败：{e}")
        return False
    
    # 等待一小段时间，确保命令已经入队
    time.sleep(0.5)
    
    # 步骤 2: GET 获取命令
    print("\n[步骤 2] 获取待执行命令 (GET /api/fan/command?esp32_id=smartfan001)")
    
    try:
        get_response = requests.get(
            f"{BACKEND_URL}/api/fan/command",
            params={"esp32_id": DEVICE_ID}
        )
        
        print(f"响应状态码：{get_response.status_code}")
        get_result = get_response.json()
        print(f"响应数据：{json.dumps(get_result, indent=2)}")
        
        if get_response.status_code != 200 or get_result.get("status") != "success":
            print("❌ GET 获取命令失败")
            return False
        
        command = get_result.get("command")
        
        if command is None:
            print("❌ GET 返回 command 为 null - 这就是问题所在!")
            print(f"   后端日志可能显示：{{'command': null, 'message': 'No pending commands'}}")
            return False
        
        # 验证获取的命令与创建的是同一个
        if command.get("command_id") != command_id:
            print(f"❌ 命令 ID 不匹配！创建：{command_id}, 获取：{command.get('command_id')}")
            return False
        
        if command.get("gear") != 3:
            print(f"❌ 档位不匹配！预期：3, 获取：{command.get('gear')}")
            return False
        
        print(f"✅ 命令获取成功，验证通过!")
        print(f"   command_id: {command.get('command_id')}")
        print(f"   mode: {command.get('mode')}")
        print(f"   gear: {command.get('gear')}")
        print(f"   remaining_ttl_ms: {command.get('remaining_ttl_ms')}")
        
        # 步骤 3: 再次 GET，确认命令已经被标记为 executing
        print("\n[步骤 3] 再次获取命令 (应返回 null，因为已被标记为 executing)")
        get_response2 = requests.get(
            f"{BACKEND_URL}/api/fan/command",
            params={"esp32_id": DEVICE_ID}
        )
        get_result2 = get_response2.json()
        print(f"响应数据：{json.dumps(get_result2, indent=2)}")
        
        if get_result2.get("command") is not None:
            print("⚠️  注意：第二次 GET 仍然返回命令，说明状态没有正确更新")
        else:
            print("✅ 第二次 GET 返回 null，命令状态已正确更新为 executing")
        
        return True
        
    except Exception as e:
        print(f"❌ GET 请求失败：{e}")
        return False

if __name__ == "__main__":
    success = test_end_to_end_command()
    print("\n" + "=" * 60)
    if success:
        print("✅ 端到端测试通过!")
    else:
        print("❌ 端到端测试失败 - 需要修复后端代码")
    print("=" * 60)
