#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
读取 ESP32-S3 串口数据
使用 COM6 端口，115200 波特率
"""

import serial
import serial.tools.list_ports
import time
import sys

def list_ports():
    """列出所有可用串口"""
    ports = serial.tools.list_ports.comports()
    print("\n可用串口列表:")
    print("=" * 50)
    for port in ports:
        print(f"  {port.device}: {port.description}")
    print("=" * 50)

def read_serial(port='COM6', baudrate=115200, timeout=10):
    """读取串口数据"""
    try:
        print(f"\n尝试打开串口：{port}, {baudrate}bps")
        ser = serial.Serial(port, baudrate=baudrate, timeout=timeout)
        print(f"串口 {port} 打开成功!")
        print(f"等待 2 秒后开始读取数据...\n")
        time.sleep(2)
        
        print("开始读取串口数据 (10 秒):")
        print("=" * 60)
        
        start_time = time.time()
        line_buffer = ""
        
        while time.time() - start_time < timeout:
            if ser.in_waiting > 0:
                char = ser.read(1).decode('utf-8', errors='ignore')
                if char == '\n':
                    if line_buffer.strip():
                        print(line_buffer)
                    line_buffer = ""
                else:
                    line_buffer += char
            else:
                time.sleep(0.01)
        
        print("=" * 60)
        print("读取完成")
        ser.close()
        
    except serial.SerialException as e:
        print(f"串口错误：{e}")
        sys.exit(1)
    except Exception as e:
        print(f"其他错误：{e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        port = sys.argv[1]
    else:
        port = 'COM6'
    
    list_ports()
    read_serial(port)
