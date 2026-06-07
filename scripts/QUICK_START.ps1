# 快速启动脚本
$env:DB_HOST = 'localhost'
$env:DB_PORT = '3306'
$env:DB_USER = 'root'
$env:DB_PASSWORD = '20021210Ll'
$env:DB_NAME = 'agricultural_price_prediction'

Write-Host "启动后端..." -ForegroundColor Green
Start-Process -FilePath "python" -ArgumentList "app.py" -NoNewWindow

Write-Host "启动前端..." -ForegroundColor Green
Start-Sleep -Seconds 3
Set-Location frontend
Start-Process -FilePath "cmd" -ArgumentList "/k npm run dev" -NoNewWindow

Write-Host "系统启动完成！" -ForegroundColor Green
Write-Host "前端: http://localhost:5173" -ForegroundColor Cyan
Write-Host "后端: http://localhost:5000" -ForegroundColor Cyan
