"""
读取 ESP32 串口输出，验证 BACKEND_URL 配置
"""
import serial
import serial.tools.list_ports
import time
import sys

def find_esp32_port():
    """查找 ESP32 串口"""
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if 'COM6' in port.device or 'ESP32' in port.description.upper():
            return port.device
    return 'COM6'  # 默认

def read_serial(port='COM6', baudrate=115200, timeout=10):
    """读取串口输出"""
    try:
        ser = serial.Serial(port, baudrate=baudrate, timeout=timeout)
        print(f"✅ 已连接到 {port}")
        print("=" * 80)
        
        # 等待启动
        time.sleep(3)
        
        # 读取输出
        start_time = time.time()
        buffer = ""
        
        while time.time() - start_time < timeout:
            if ser.in_waiting > 0:
                char = ser.read().decode('utf-8', errors='ignore')
                buffer += char
                
                # 处理完整行
                while '\n' in buffer:
                    line, buffer = buffer.split('\n', 1)
                    print(line)
                    
                    # 检查关键信息
                    if 'BACKEND_URL' in line or 'backend' in line.lower() or '_backendURL' in line:
                        print(f"\n🔍 找到 BACKEND_URL 相关日志：{line}")
                    if 'Connecting to' in line:
                        print(f"\n🔍 Wi-Fi 连接：{line}")
                    if 'GET http' in line or 'POST http' in line:
                        print(f"\n🔍 HTTP 请求：{line}")
                    if 'smartfan001' in line:
                        print(f"\n🔍 设备 ID: {line}")
            
            time.sleep(0.01)
        
        print("=" * 80)
        print(f"✅ 读取完成 (共 {timeout} 秒)")
        
    except serial.SerialException as e:
        print(f"❌ 串口错误：{e}")
        print(f"请确认 ESP32 已连接到 {port}")
        sys.exit(1)
    finally:
        if ser.is_open:
            ser.close()

if __name__ == '__main__':
    port = find_esp32_port()
    print(f"📡 使用串口：{port}")
    print(f"📊 波特率：115200")
    print(f"⏱️  读取时长：15 秒\n")
    
    read_serial(port=port, timeout=15)
