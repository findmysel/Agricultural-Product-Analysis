#!/usr/bin/env python
"""
Complete system startup with data initialization
"""
import os
import sys
import subprocess
import time
import signal
from pathlib import Path

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}  {text}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")

def print_error(text):
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")

def init_database():
    """Initialize database with sample data"""
    print_header("Initializing Database with Sample Data")
    
    try:
        print_info("Running database initialization...")
        result = subprocess.run(
            [sys.executable, 'init_with_data.py'],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print(result.stdout)
            print_success("Database initialized successfully")
            return True
        else:
            print_error("Database initialization failed")
            print(result.stderr)
            return False
    except subprocess.TimeoutExpired:
        print_error("Database initialization timed out")
        return False
    except Exception as e:
        print_error(f"Database initialization error: {e}")
        return False

def start_backend():
    """Start backend server"""
    print_header("Starting Backend Server")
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
        return backend_process
    except Exception as e:
        print_error(f"Failed to start backend: {e}")
        return None

def start_frontend():
    """Start frontend development server"""
    print_header("Starting Frontend Server")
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
        return frontend_process
    except Exception as e:
        print_error(f"Failed to start frontend: {e}")
        os.chdir('..')
        return None

def main():
    """Main function"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════════╗")
    print("║                                                                        ║")
    print("║        京津冀农产品价格预测及可视化分析系统                            ║")
    print("║        Complete System Startup with Data Initialization               ║")
    print("║        Version 1.0.0                                                  ║")
    print("║                                                                        ║")
    print("╚════════════════════════════════════════════════════════════════════════╝")
    
    # Step 1: Initialize database
    if not init_database():
        print_error("Failed to initialize database. Exiting.")
        sys.exit(1)
    
    # Step 2: Start backend
    backend_process = start_backend()
    if not backend_process:
        print_error("Failed to start backend. Exiting.")
        sys.exit(1)
    
    # Step 3: Start frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print_error("Failed to start frontend. Exiting.")
        if backend_process:
            backend_process.terminate()
        sys.exit(1)
    
    # Display system info
    print_header("System Started Successfully")
    print_success("Backend: http://localhost:5000")
    print_success("Frontend: http://localhost:5173")
    print_success("API: http://localhost:5000/api")
    
    print("\n" + "="*70)
    print("📊 System Features:")
    print("="*70)
    print("  • 12 agricultural products")
    print("  • 10 monitored regions")
    print("  • 8 prediction models")
    print("  • 90 days of historical data")
    print("  • Real-time weather data")
    print("  • Advanced analytics")
    print("\n" + "="*70)
    print("🌐 Access the system:")
    print("="*70)
    print("  Frontend: http://localhost:5173")
    print("  Backend API: http://localhost:5000/api")
    print("\n" + "="*70)
    print("⏹️  To stop the system, press Ctrl+C")
    print("="*70 + "\n")
    
    # Keep processes running
    try:
        while True:
            time.sleep(1)
            if backend_process.poll() is not None:
                print_warning("Backend process terminated unexpectedly")
                break
            if frontend_process.poll() is not None:
                print_warning("Frontend process terminated unexpectedly")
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

