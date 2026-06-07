# 启动京津冀农产品价格预测系统（使用 MySQL）
# Launch Agricultural Price Prediction System with MySQL

Write-Host "`n╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║  京津冀农产品价格预测及可视化分析系统                      ║" -ForegroundColor Cyan
Write-Host "║  使用 MySQL 数据库启动脚本                                 ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan

# 设置 MySQL 环境变量
Write-Host "`n[1/3] 设置 MySQL 数据库连接..." -ForegroundColor Green
$env:DB_HOST = 'localhost'
$env:DB_PORT = '3306'
$env:DB_USER = 'root'
$env:DB_PASSWORD = '20021210Ll'
$env:DB_NAME = 'agricultural_price_prediction'
$env:FLASK_ENV = 'development'
Write-Host "✓ MySQL 数据库连接已配置" -ForegroundColor Green

# 测试数据库连接
Write-Host "`n测试数据库连接..." -ForegroundColor Yellow
python -c "
import mysql.connector
try:
    conn = mysql.connector.connect(
        host='$($env:DB_HOST)',
        user='$($env:DB_USER)',
        password='$($env:DB_PASSWORD)'
    )
    print('✓ 数据库连接成功')
    conn.close()
except Exception as e:
    print(f'✗ 数据库连接失败: {e}')
    exit(1)
" -ErrorAction Stop

# 启动后端
Write-Host "`n[2/3] 启动后端服务..." -ForegroundColor Green
Write-Host "后端地址: http://localhost:5000" -ForegroundColor Yellow

Push-Location
$backendCmd = @"
`$env:DB_HOST = 'localhost'
`$env:DB_PORT = '3306'
`$env:DB_USER = 'root'
`$env:DB_PASSWORD = '20021210Ll'
`$env:DB_NAME = 'agricultural_price_prediction'
`$env:FLASK_ENV = 'development'
python app.py
"@
$backendProcess = Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendCmd -PassThru
Write-Host "✓ 后端已启动 (PID: $($backendProcess.Id))" -ForegroundColor Green
Pop-Location

Start-Sleep -Seconds 3

# 启动前端
Write-Host "`n[3/3] 启动前端服务..." -ForegroundColor Green
Write-Host "前端地址: http://localhost:5173" -ForegroundColor Yellow

Push-Location frontend
$frontendCmd = @"
npm run dev
"@
$frontendProcess = Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCmd -PassThru
Write-Host "✓ 前端已启动 (PID: $($frontendProcess.Id))" -ForegroundColor Green
Pop-Location

Start-Sleep -Seconds 5

Write-Host "`n╔════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                  系统启动完成！                            ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Green

Write-Host "`n📱 访问地址:" -ForegroundColor Cyan
Write-Host "  🌐 前端应用: http://localhost:5173" -ForegroundColor Yellow
Write-Host "  📡 后端 API: http://localhost:5000/api" -ForegroundColor Yellow
Write-Host "  🏥 健康检查: http://localhost:5000/api/health" -ForegroundColor Yellow

Write-Host "`n📋 功能菜单:" -ForegroundColor Cyan
Write-Host "  📊 仪表板: http://localhost:5173/dashboard" -ForegroundColor Gray
Write-Host "  📈 数据管理: http://localhost:5173/data" -ForegroundColor Gray
Write-Host "  🔮 价格预测: http://localhost:5173/prediction" -ForegroundColor Gray
Write-Host "  📉 数据分析: http://localhost:5173/analysis" -ForegroundColor Gray
Write-Host "  🤖 模型管理: http://localhost:5173/models" -ForegroundColor Gray
Write-Host "  ⚙️  系统设置: http://localhost:5173/settings" -ForegroundColor Gray

Write-Host "`n💾 数据库信息:" -ForegroundColor Cyan
Write-Host "  主机: localhost" -ForegroundColor Gray
Write-Host "  端口: 3306" -ForegroundColor Gray
Write-Host "  用户: root" -ForegroundColor Gray
Write-Host "  数据库: agricultural_price_prediction" -ForegroundColor Gray

Write-Host "`n⚠️  关闭说明:" -ForegroundColor Yellow
Write-Host "  关闭此窗口后，后端和前端服务也将关闭" -ForegroundColor Gray
Write-Host "  或按 Ctrl+C 停止前端服务" -ForegroundColor Gray

Write-Host "`n系统已准备就绪，请在浏览器中访问前端地址！`n" -ForegroundColor Green
