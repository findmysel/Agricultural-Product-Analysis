#!/usr/bin/env python
"""
Frontend startup script for Agricultural Price Prediction System
"""
import os
import sys
import subprocess
import time
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def print_success(text):
    print(f"✓ {text}")

def print_info(text):
    print(f"ℹ {text}")

def print_error(text):
    print(f"✗ {text}")

def check_node():
    """Check if Node.js is installed"""
    print_header("Checking Node.js Installation")
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        version = result.stdout.strip()
        print_success(f"Node.js {version} detected")
        return True
    except FileNotFoundError:
        print_error("Node.js not found. Please install Node.js from https://nodejs.org/")
        return False

def check_npm():
    """Check if npm is installed"""
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
        version = result.stdout.strip()
        print_success(f"npm {version} detected")
        return True
    except FileNotFoundError:
        print_error("npm not found")
        return False

def install_dependencies():
    """Install frontend dependencies"""
    print_header("Installing Frontend Dependencies")
    
    frontend_dir = Path('frontend')
    if not frontend_dir.exists():
        print_error("frontend directory not found")
        return False
    
    os.chdir(frontend_dir)
    
    try:
        print_info("Installing npm packages...")
        subprocess.run(['npm', 'install'], check=True)
        print_success("Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print_error("Failed to install dependencies")
        return False
    finally:
        os.chdir('..')

def start_frontend():
    """Start frontend development server"""
    print_header("Starting Frontend Development Server")
    
    frontend_dir = Path('frontend')
    if not frontend_dir.exists():
        print_error("frontend directory not found")
        return False
    
    os.chdir(frontend_dir)
    
    try:
        print_info("Starting Vite development server...")
        print_info("Frontend will be available at: http://localhost:5173")
        print_info("Press Ctrl+C to stop the server\n")
        
        subprocess.run(['npm', 'run', 'dev'])
        return True
    except KeyboardInterrupt:
        print("\n\nFrontend server stopped")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to start frontend: {e}")
        return False
    finally:
        os.chdir('..')

def main():
    """Main function"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║  京津冀农产品价格预测及可视化分析系统                      ║")
    print("║  Frontend Development Server                               ║")
    print("║  Version 1.0.0                                             ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    # Check prerequisites
    if not check_node():
        sys.exit(1)
    
    if not check_npm():
        sys.exit(1)
    
    # Ask for setup
    response = input("\n是否安装依赖? (y/n): ").lower()
    if response == 'y':
        if not install_dependencies():
            sys.exit(1)
    
    # Start frontend
    if not start_frontend():
        sys.exit(1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n系统已退出")
        sys.exit(0)

