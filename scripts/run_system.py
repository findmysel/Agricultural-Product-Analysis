#!/usr/bin/env python
"""
Complete system startup script for Agricultural Price Prediction System
Starts both backend API and frontend development server
"""
import os
import sys
import subprocess
import time
import signal
from pathlib import Path

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")

def print_error(text):
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print_header("Checking Python Version")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print_success(f"Python {version.major}.{version.minor}.{version.micro} detected")
        return True
    else:
        print_error(f"Python 3.8+ required, but {version.major}.{version.minor} found")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print_header("Checking Dependencies")
    
    try:
        import flask
        print_success("Flask installed")
    except ImportError:
        print_error("Flask not installed. Run: pip install -r requirements.txt")
        return False
    
    try:
        import vue
        print_success("Vue.js dependencies available")
    except ImportError:
        print_warning("Vue.js dependencies not checked (requires npm)")
    
    return True

def setup_environment():
    """Setup environment variables"""
    print_header("Setting Up Environment")
    
    env_file = Path('.env')
    if not env_file.exists():
        print_warning(".env file not found, using .env.example as template")
        env_example = Path('.env.example')
        if env_example.exists():
            with open(env_example, 'r') as f:
                content = f.read()
            with open(env_file, 'w') as f:
                f.write(content)
            print_success(".env file created from .env.example")
        else:
            print_error(".env.example not found")
            return False
    else:
        print_success(".env file found")
    
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()
    
    return True

def init_database():
    """Initialize database"""
    print_header("Initializing Database")
    
    try:
        result = subprocess.run(
            [sys.executable, 'init_db.py'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print_success("Database initialized successfully")
            return True
        else:
            print_error(f"Database initialization failed: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print_error("Database initialization timed out")
        return False
    except Exception as e:
        print_error(f"Error initializing database: {str(e)}")
        return False

def start_backend():
    """Start Flask backend server"""
    print_header("Starting Backend Server")
    
    try:
        print_info("Starting Flask API server on http://localhost:5000")
        process = subprocess.Popen(
            [sys.executable, 'app.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        time.sleep(2)
        
        if process.poll() is None:
            print_success("Backend server started successfully")
            return process
        else:
            stdout, stderr = process.communicate()
            print_error(f"Backend server failed to start: {stderr}")
            return None
    except Exception as e:
        print_error(f"Error starting backend: {str(e)}")
        return None

def start_frontend():
    """Start Vue.js frontend development server"""
    print_header("Starting Frontend Server")
    
    frontend_dir = Path('frontend')
    if not frontend_dir.exists():
        print_error("Frontend directory not found")
        return None
    
    try:
        print_info("Starting Vue.js development server on http://localhost:5173")
        process = subprocess.Popen(
            ['npm', 'run', 'dev'],
            cwd=str(frontend_dir),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        time.sleep(3)
        
        if process.poll() is None:
            print_success("Frontend server started successfully")
            return process
        else:
            stdout, stderr = process.communicate()
            print_error(f"Frontend server failed to start: {stderr}")
            return None
    except FileNotFoundError:
        print_error("npm not found. Please install Node.js and npm")
        return None
    except Exception as e:
        print_error(f"Error starting frontend: {str(e)}")
        return None

def main():
    """Main function"""
    print_header("Agricultural Price Prediction System - Startup")
    
    # Check prerequisites
    if not check_python_version():
        sys.exit(1)
    
    if not check_dependencies():
        sys.exit(1)
    
    if not setup_environment():
        sys.exit(1)
    
    if not init_database():
        print_warning("Database initialization failed, continuing anyway...")
    
    # Start servers
    backend_process = start_backend()
    if not backend_process:
        print_error("Failed to start backend server")
        sys.exit(1)
    
    frontend_process = start_frontend()
    if not frontend_process:
        print_warning("Failed to start frontend server, backend is running")
    
    # Print system information
    print_header("System Started Successfully")
    print_info("Backend API: http://localhost:5000")
    print_info("Frontend: http://localhost:5173")
    print_info("Press Ctrl+C to stop the system")
    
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

