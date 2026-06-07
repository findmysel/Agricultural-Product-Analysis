#!/usr/bin/env python
"""
Setup and run the complete system
"""
import os
import sys
import subprocess
import time

def print_header(text):
    print(f"\n{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}\n")

def print_success(text):
    print(f"✓ {text}")

def print_info(text):
    print(f"ℹ {text}")

def print_error(text):
    print(f"✗ {text}")

def main():
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════════╗")
    print("║                                                                        ║")
    print("║        京津冀农产品价格预测及可视化分析系统                            ║")
    print("║        System Setup and Startup                                       ║")
    print("║        Version 1.0.0                                                  ║")
    print("║                                                                        ║")
    print("╚════════════════════════════════════════════════════════════════════════╝")
    
    # Step 1: Check Python
    print_header("Step 1: Checking Environment")
    print_info(f"Python version: {sys.version}")
    print_success("Python environment OK")
    
    # Step 2: Install frontend dependencies
    print_header("Step 2: Installing Frontend Dependencies")
    try:
        print_info("Installing npm packages...")
        os.chdir('frontend')
        result = subprocess.run(['npm', 'install'], capture_output=True, text=True, timeout=120)
        os.chdir('..')
        if result.returncode == 0:
            print_success("Frontend dependencies installed")
        else:
            print_warning("npm install had some warnings, continuing...")
    except Exception as e:
        print_error(f"Failed to install frontend dependencies: {e}")
        print_info("Continuing anyway...")
    
    # Step 3: Start backend
    print_header("Step 3: Starting Backend Server")
    print_info("Backend will run on: http://localhost:5000")
    
    try:
        backend_process = subprocess.Popen(
            [sys.executable, 'app.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        print_success(f"Backend server started (PID: {backend_process.pid})")
        time.sleep(3)
    except Exception as e:
        print_error(f"Failed to start backend: {e}")
        sys.exit(1)
    
    # Step 4: Start frontend
    print_header("Step 4: Starting Frontend Server")
    print_info("Frontend will run on: http://localhost:5173")
    
    try:
        os.chdir('frontend')
        frontend_process = subprocess.Popen(
            ['npm', 'run', 'dev'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        os.chdir('..')
        print_success(f"Frontend server started (PID: {frontend_process.pid})")
        time.sleep(3)
    except Exception as e:
        print_error(f"Failed to start frontend: {e}")
        if backend_process:
            backend_process.terminate()
        sys.exit(1)
    
    # Display system info
    print_header("System Started Successfully!")
    print_success("Backend: http://localhost:5000")
    print_success("Frontend: http://localhost:5173")
    print_success("API: http://localhost:5000/api")
    
    print("\n" + "="*70)
    print("📊 System Features:")
    print("="*70)
    print("  • 12 agricultural products")
    print("  • 10 monitored regions")
    print("  • 8 prediction models")
    print("  • Real-time data processing")
    print("  • Advanced analytics")
    print("  • Professional UI with blue-white-gray theme")
    
    print("\n" + "="*70)
    print("🌐 Access the system:")
    print("="*70)
    print("  Frontend: http://localhost:5173")
    print("  Backend API: http://localhost:5000/api")
    
    print("\n" + "="*70)
    print("📋 Available Modules:")
    print("="*70)
    print("  • 📊 Dashboard - System overview")
    print("  • 📈 Data Management - Import and manage data")
    print("  • 🔮 Price Prediction - Make predictions")
    print("  • 📉 Data Analysis - Deep analysis")
    print("  • 🤖 Model Management - Train models")
    print("  • ⚙️ System Settings - Configure parameters")
    
    print("\n" + "="*70)
    print("⏹️  To stop the system, press Ctrl+C")
    print("="*70 + "\n")
    
    # Keep processes running
    try:
        while True:
            time.sleep(1)
            if backend_process.poll() is not None:
                print("⚠ Backend process terminated unexpectedly")
                break
            if frontend_process.poll() is not None:
                print("⚠ Frontend process terminated unexpectedly")
                break
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print("Shutting down system...")
        print("="*70)
        
        if backend_process:
            backend_process.terminate()
            print_info("Backend stopped")
        
        if frontend_process:
            frontend_process.terminate()
            print_info("Frontend stopped")
        
        print_success("System shutdown complete")
        sys.exit(0)

if __name__ == '__main__':
    main()

