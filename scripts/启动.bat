@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ========================================
echo 启动农产品价格预测系统
echo ========================================
echo.

echo [1/2] 启动后端服务 (Flask - Port 5000)...
start "后端服务" cmd /k python app.py

timeout /t 3 /nobreak

echo [2/2] 启动前端服务 (Vue.js - Port 5173)...
start "前端服务" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo 启动完成！
echo 后端: http://localhost:5000
echo 前端: http://localhost:5173
echo ========================================
pause
