#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
启动前后端系统的脚本
"""
import subprocess
import time
import sys
import os

def main():
    print("\n" + "="*70)
    print("  京津冀农产品价格预测及可视化分析系统")
    print("  启动前后端服务")
    print("="*70 + "\n")
    
    # 启动后端
    print("📌 启动后端服务...")
    backend_process = subprocess.Popen(
        [sys.executable, 'simple_backend.py'],
        cwd=os.getcwd()
    )
    
    # 等待后端启动
    time.sleep(3)
    
    # 启动前端
    print("📌 启动前端服务...")
    frontend_process = subprocess.Popen(
        ['npm', 'run', 'dev'],
        cwd=os.path.join(os.getcwd(), 'frontend')
    )
    
    print("\n" + "="*70)
    print("✅ 系统已启动！")
    print("="*70)
    print("\n📍 访问地址:")
    print("   前端: http://localhost:5173")
    print("   后端: http://localhost:5000")
    print("   API:  http://localhost:5000/api")
    print("\n💡 按 Ctrl+C 停止系统\n")
    
    try:
        backend_process.wait()
        frontend_process.wait()
    except KeyboardInterrupt:
        print("\n\n🛑 正在停止系统...")
        backend_process.terminate()
        frontend_process.terminate()
        backend_process.wait()
        frontend_process.wait()
        print("✅ 系统已停止")
        sys.exit(0)

if __name__ == '__main__':
    main()

