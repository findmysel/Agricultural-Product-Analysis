@echo off
chcp 65001 >nul
echo ========================================
echo 项目交付前清理脚本
echo Project Delivery Cleanup Script
echo ========================================
echo.
echo 此脚本将清理不应交付给客户的文件
echo This script will clean files that should not be delivered
echo.
echo 将要删除的内容：
echo - Python缓存文件 (__pycache__)
echo - 前端依赖包 (node_modules)
echo - 日志文件 (logs/*.log)
echo - 个人配置文件 (.env)
echo - 调试脚本 (check_database.py)
echo.
echo 按任意键继续，或关闭窗口取消...
pause >nul

echo.
echo 开始清理...
echo.

REM 删除Python缓存
echo [1/6] 删除Python缓存...
if exist "__pycache__" rd /s /q "__pycache__"
if exist "api\__pycache__" rd /s /q "api\__pycache__"
if exist "models\__pycache__" rd /s /q "models\__pycache__"
if exist "data_collection\__pycache__" rd /s /q "data_collection\__pycache__"
if exist "feature_engineering\__pycache__" rd /s /q "feature_engineering\__pycache__"
if exist "services\__pycache__" rd /s /q "services\__pycache__"
echo    ✓ Python缓存已删除

REM 删除前端依赖
echo [2/6] 删除前端依赖包...
if exist "frontend\node_modules" rd /s /q "frontend\node_modules"
echo    ✓ 前端依赖包已删除

REM 清空日志文件
echo [3/6] 清空日志文件...
if exist "logs" (
    del /q "logs\*.log" 2>nul
    echo    ✓ 日志文件已清空
) else (
    echo    ✓ 日志目录不存在
)

REM 删除.env文件（保留.env.example）
echo [4/6] 删除个人配置文件...
if exist ".env" (
    del /q ".env"
    echo    ✓ .env文件已删除
) else (
    echo    ✓ .env文件不存在
)

REM 删除调试脚本
echo [5/6] 删除调试脚本...
if exist "check_database.py" del /q "check_database.py"
if exist "部署修改影响分析.md" del /q "部署修改影响分析.md"
echo    ✓ 调试文件已删除

REM 删除SQLite数据库文件（如果存在）
echo [6/6] 删除临时数据库文件...
if exist "*.db" del /q "*.db"
echo    ✓ 临时文件已删除

echo.
echo ========================================
echo 清理完成！
echo ========================================
echo.
echo 项目已准备好交付给客户
echo Project is ready for delivery
echo.
echo 请确认以下文件存在：
echo - 客户部署指南.md
echo - 启动系统.bat
echo - .env.example
echo - README.md
echo.
echo 按任意键关闭...
pause >nul
