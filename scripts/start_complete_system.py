#!/usr/bin/env python
"""
Complete system startup script - Backend + Frontend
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
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}  {text}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")

def print_error(text):
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")

def check_prerequisites():
    """Check if all prerequisites are installed"""
    print_header("Checking Prerequisites")
    
    # Check Python
    print_info("Checking Python...")
    if sys.version_info < (3, 8):
        print_error(f"Python 3.8+ required, but {sys.version_info.major}.{sys.version_info.minor} found")
        return False
    print_success(f"Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Check Node.js
    print_info("Checking Node.js...")
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        print_success(f"Node.js {result.stdout.strip()} detected")
    except FileNotFoundError:
        print_warning("Node.js not found (optional for backend-only mode)")
    
    # Check npm
    print_info("Checking npm...")
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
        print_success(f"npm {result.stdout.strip()} detected")
    except FileNotFoundError:
        print_warning("npm not found (optional for backend-only mode)")
    
    return True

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
        print_success("Backend server started (PID: {})".format(backend_process.pid))
        time.sleep(2)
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
        print_success("Frontend server started (PID: {})".format(frontend_process.pid))
        time.sleep(3)
        return frontend_process
    except Exception as e:
        print_error(f"Failed to start frontend: {e}")
        os.chdir('..')
        return None

def main():
    """Main function"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║  京津冀农产品价格预测及可视化分析系统                      ║")
    print("║  Complete System Startup                                   ║")
    print("║  Version 1.0.0                                             ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    # Check prerequisites
    if not check_prerequisites():
        sys.exit(1)
    
    # Start backend
    backend_process = start_backend()
    if not backend_process:
        print_error("Failed to start backend server")
        sys.exit(1)
    
    # Start frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print_warning("Failed to start frontend server, but backend is running")
    
    # Print system information
    print_header("System Started Successfully")
    print_info("Backend API: http://localhost:5000")
    print_info("Frontend: http://localhost:5173")
    print_info("Press Ctrl+C to stop the system\n")
    
    # Keep processes running
    try:
        while True:
            time.sleep(1)
            if backend_process and backend_process.poll() is not None:
                print_error("Backend process terminated unexpectedly")
                break
            if frontend_process and frontend_process.poll() is not None:
                print_warning("Frontend process terminated")
    except KeyboardInterrupt:
        print_header("Shutting Down System")
        
        if backend_process:
            print_info("Stopping backend server...")
            backend_process.terminate()
            try:
                backend_process.wait(timeout=5)
                print_success("Backend server stopped")
            except subprocess.TimeoutExpired:
                backend_process.kill()
                print_warning("Backend server force killed")
        
        if frontend_process:
            print_info("Stopping frontend server...")
            frontend_process.terminate()
            try:
                frontend_process.wait(timeout=5)
                print_success("Frontend server stopped")
            except subprocess.TimeoutExpired:
                frontend_process.kill()
                print_warning("Frontend server force killed")
        
        print_success("System shutdown complete")
        sys.exit(0)

if __name__ == '__main__':
    main()

