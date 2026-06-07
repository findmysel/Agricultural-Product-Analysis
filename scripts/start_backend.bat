@echo off
chcp 65001 >nul
title 农产品价格预测系统 - 后端 (Backend)
echo ========================================
echo 启动后端服务 (Flask on port 5000)
echo ========================================
python app.py
pause
