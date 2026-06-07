@echo off
chcp 65001 >nul
title 农产品价格预测系统 - 前端 (Frontend)
echo ========================================
echo 启动前端服务 (Vue.js on port 5173)
echo ========================================
cd frontend
npm run dev
pause
