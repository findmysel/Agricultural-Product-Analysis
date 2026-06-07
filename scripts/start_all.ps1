# 启动后端和前端的PowerShell脚本

Write-Host "========================================" -ForegroundColor Green
Write-Host "启动农产品价格预测系统" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

# 获取当前目录
$rootDir = Get-Location

# 启动后端
Write-Host "`n[1/2] 启动后端服务 (Flask)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$rootDir'; python app.py" -WindowStyle Normal

# 等待后端启动
Start-Sleep -Seconds 3

# 启动前端
Write-Host "[2/2] 启动前端服务 (Vue.js)..." -ForegroundColor Cyan
$frontendDir = Join-Path $rootDir "frontend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$frontendDir'; npm run dev" -WindowStyle Normal

Write-Host "`n========================================" -ForegroundColor Green
Write-Host "启动完成！" -ForegroundColor Green
Write-Host "后端: http://localhost:5000" -ForegroundColor Yellow
Write-Host "前端: http://localhost:5173" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Green

# 保持主窗口打开
Read-Host "按Enter键关闭此窗口"
