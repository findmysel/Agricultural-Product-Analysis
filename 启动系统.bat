@echo off
chcp 65001 >nul
echo ========================================
echo 京津冀农产品价格预测系统
echo Agricultural Price Prediction System
echo ========================================
echo.
echo 注意：此脚本为可选辅助工具
echo 推荐使用手动启动方式（见部署指南）
echo.
echo 按任意键继续使用此脚本，或关闭窗口...
pause >nul
echo.

REM 检查当前路径
cd /d "%~dp0"
if not "%CD%"=="D:\Projects\2N24" (
    echo 警告：当前路径不是 D:\Projects\2N24
    echo 当前路径：%CD%
    echo.
    echo 按任意键继续，或关闭窗口取消...
    pause >nul
)

echo 正在启动后端服务器...
start "后端服务器 - Backend Server" cmd /k "py app.py"
timeout /t 5 /nobreak >nul

echo 正在启动前端服务器...
cd frontend
start "前端服务器 - Frontend Server" cmd /k "npm run dev"
cd ..

timeout /t 3 /nobreak >nul
echo.
echo ========================================
echo 系统启动完成！System Started!
echo ========================================
echo 前端地址 Frontend: http://localhost:5173
echo 后端地址 Backend:  http://localhost:5000
echo ========================================
echo.
echo 提示：请勿关闭弹出的两个命令窗口
echo Note: Do not close the two command windows
echo.
echo 按任意键打开浏览器...
pause >nul

start http://localhost:5173

echo.
echo 按任意键关闭此窗口...
pause >nul
