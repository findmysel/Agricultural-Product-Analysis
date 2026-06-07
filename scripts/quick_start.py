#!/usr/bin/env python
"""
Quick start script for Agricultural Price Prediction System
Provides interactive setup and startup options
"""
import os
import sys
import subprocess
from pathlib import Path

def print_banner():
    """Print system banner"""
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║  京津冀农产品价格预测及可视化分析系统                      ║
    ║  Agricultural Price Prediction & Visualization System      ║
    ║  Version 1.0.0                                             ║
    ╚════════════════════════════════════════════════════════════╝
    """)

def check_prerequisites():
    """Check if all prerequisites are installed"""
    print("\n[1/4] 检查系统环境...")
    
    # Check Python
    if sys.version_info < (3, 8):
        print("✗ Python 3.8+ required")
        return False
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Check pip
    try:
        subprocess.run(['pip', '--version'], capture_output=True, check=True)
        print("✓ pip found")
    except:
        print("✗ pip not found")
        return False
    
    # Check npm
    try:
        subprocess.run(['npm', '--version'], capture_output=True, check=True)
        print("✓ npm found")
    except:
        print("✗ npm not found (optional, but required for frontend)")
    
    return True

def install_dependencies():
    """Install Python and Node dependencies"""
    print("\n[2/4] 安装依赖...")
    
    # Install Python dependencies
    print("  安装Python依赖...")
    try:
        subprocess.run(
            [sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'],
            check=True
        )
        print("✓ Python依赖安装完成")
    except subprocess.CalledProcessError:
        print("✗ Python依赖安装失败")
        return False
    
    # Install Node dependencies
    frontend_dir = Path('frontend')
    if frontend_dir.exists():
        print("  安装Node依赖...")
        try:
            subprocess.run(
                ['npm', 'install'],
                cwd=str(frontend_dir),
                check=True
            )
            print("✓ Node依赖安装完成")
        except subprocess.CalledProcessError:
            print("✗ Node依赖安装失败")
            return False
    
    return True

def setup_environment():
    """Setup environment variables"""
    print("\n[3/4] 配置环境...")
    
    env_file = Path('.env')
    if not env_file.exists():
        print("  创建.env文件...")
        env_example = Path('.env.example')
        if env_example.exists():
            with open(env_example, 'r') as f:
                content = f.read()
            with open(env_file, 'w') as f:
                f.write(content)
            print("✓ .env文件已创建")
        else:
            print("✗ .env.example不存在")
            return False
    else:
        print("✓ .env文件已存在")
    
    return True

def init_database():
    """Initialize database"""
    print("\n[4/4] 初始化数据库...")
    
    try:
        subprocess.run(
            [sys.executable, 'init_db.py'],
            check=True,
            timeout=30
        )
        print("✓ 数据库初始化完成")
        return True
    except subprocess.TimeoutExpired:
        print("✗ 数据库初始化超时")
        return False
    except subprocess.CalledProcessError:
        print("✗ 数据库初始化失败")
        return False

def show_menu():
    """Show main menu"""
    print("\n" + "="*60)
    print("请选择操作:")
    print("="*60)
    print("1. 启动完整系统 (后端 + 前端)")
    print("2. 仅启动后端服务")
    print("3. 仅启动前端服务")
    print("4. 运行系统测试")
    print("5. 查看系统信息")
    print("6. 退出")
    print("="*60)

def start_full_system():
    """Start full system"""
    print("\n启动完整系统...")
    try:
        subprocess.run([sys.executable, 'run_system.py'])
    except KeyboardInterrupt:
        print("\n系统已停止")

def start_backend():
    """Start backend only"""
    print("\n启动后端服务...")
    print("后端服务运行在: http://localhost:5000")
    print("按 Ctrl+C 停止服务")
    try:
        subprocess.run([sys.executable, 'app.py'])
    except KeyboardInterrupt:
        print("\n后端服务已停止")

def start_frontend():
    """Start frontend only"""
    print("\n启动前端服务...")
    print("前端服务运行在: http://localhost:5173")
    print("按 Ctrl+C 停止服务")
    try:
        frontend_dir = Path('frontend')
        subprocess.run(['npm', 'run', 'dev'], cwd=str(frontend_dir))
    except KeyboardInterrupt:
        print("\n前端服务已停止")

def run_tests():
    """Run system tests"""
    print("\n运行系统测试...")
    try:
        subprocess.run([sys.executable, 'test_system.py'])
    except Exception as e:
        print(f"测试失败: {e}")

def show_system_info():
    """Show system information"""
    print("\n" + "="*60)
    print("系统信息")
    print("="*60)
    print("系统名称: 京津冀农产品价格预测及可视化分析系统")
    print("版本: 1.0.0")
    print("后端框架: Flask 2.3.3")
    print("前端框架: Vue.js 3.3")
    print("数据库: MySQL 8.0")
    print("缓存: Redis 5.0")
    print("\n主要功能:")
    print("  • 多源数据采集与融合")
    print("  • 特征工程与数据预处理")
    print("  • 多种机器学习模型训练")
    print("  • 价格预测与趋势分析")
    print("  • 可视化展示与决策支持")
    print("\n访问地址:")
    print("  • 前端: http://localhost:5173")
    print("  • 后端API: http://localhost:5000/api")
    print("  • API文档: http://localhost:5000/api/info")
    print("="*60)

def main():
    """Main function"""
    print_banner()
    
    # Check prerequisites
    if not check_prerequisites():
        print("\n✗ 系统环境检查失败")
        sys.exit(1)
    
    # Ask for setup
    response = input("\n是否进行初始化设置? (y/n): ").lower()
    if response == 'y':
        if not install_dependencies():
            print("\n✗ 依赖安装失败")
            sys.exit(1)
        
        if not setup_environment():
            print("\n✗ 环境配置失败")
            sys.exit(1)
        
        if not init_database():
            print("\n⚠ 数据库初始化失败，请检查MySQL和Redis是否运行")
    
    # Main loop
    while True:
        show_menu()
        choice = input("请输入选项 (1-6): ").strip()
        
        if choice == '1':
            start_full_system()
        elif choice == '2':
            start_backend()
        elif choice == '3':
            start_frontend()
        elif choice == '4':
            run_tests()
        elif choice == '5':
            show_system_info()
        elif choice == '6':
            print("\n感谢使用本系统!")
            sys.exit(0)
        else:
            print("✗ 无效选项")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n系统已退出")
        sys.exit(0)

