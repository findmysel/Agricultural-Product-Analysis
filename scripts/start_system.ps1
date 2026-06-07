# Start the complete system

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                                                                            ║" -ForegroundColor Green
Write-Host "║        京津冀农产品价格预测及可视化分析系统                                ║" -ForegroundColor Green
Write-Host "║        System Startup                                                     ║" -ForegroundColor Green
Write-Host "║                                                                            ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""

# Start backend
Write-Host "【启动后端服务】" -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
Write-Host ""
Write-Host "启动后端服务器..." -ForegroundColor Yellow
Start-Process python -ArgumentList "simple_backend.py" -NoNewWindow
Write-Host "✓ 后端服务已启动 (http://localhost:5000)" -ForegroundColor Green
Write-Host ""

# Wait for backend to start
Start-Sleep -Seconds 3

# Start frontend
Write-Host "【启动前端服务】" -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
Write-Host ""
Write-Host "启动前端开发服务器..." -ForegroundColor Yellow
Push-Location frontend
Start-Process npm -ArgumentList "run", "dev" -NoNewWindow
Pop-Location
Write-Host "✓ 前端服务已启动 (http://localhost:5173)" -ForegroundColor Green
Write-Host ""

# Wait for frontend to start
Start-Sleep -Seconds 3

# Display system info
Write-Host "【系统启动完成】" -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
Write-Host ""
Write-Host "✅ 后端服务: http://localhost:5000" -ForegroundColor Green
Write-Host "✅ 前端应用: http://localhost:5173" -ForegroundColor Green
Write-Host "✅ API接口: http://localhost:5000/api" -ForegroundColor Green
Write-Host ""

Write-Host "【功能模块】" -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
Write-Host ""
Write-Host "📊 仪表板 - 系统概览和关键指标" -ForegroundColor White
Write-Host "📈 数据管理 - 导入、查看、清洗数据" -ForegroundColor White
Write-Host "🔮 价格预测 - 单品和批量预测" -ForegroundColor White
Write-Host "📉 数据分析 - 趋势、波动、对比分析" -ForegroundColor White
Write-Host "🤖 模型管理 - 模型训练和评估" -ForegroundColor White
Write-Host "⚙️ 系统设置 - 参数配置和监控" -ForegroundColor White
Write-Host ""

Write-Host "【设计特点】" -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
Write-Host ""
Write-Host "✨ 蓝白灰配色方案 - 专业、清爽、易用" -ForegroundColor Yellow
Write-Host "✨ 响应式布局 - 自适应各种屏幕" -ForegroundColor Yellow
Write-Host "✨ 流畅交互 - 平滑的动画效果" -ForegroundColor Yellow
Write-Host "✨ 完整功能 - 展示所有核心模块" -ForegroundColor Yellow
Write-Host ""

Write-Host "【访问地址】" -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
Write-Host ""
Write-Host "前端应用: http://localhost:5173" -ForegroundColor Green
Write-Host "后端API: http://localhost:5000/api" -ForegroundColor Green
Write-Host ""

Write-Host "系统已准备好！请在浏览器中访问前端应用。" -ForegroundColor Green
Write-Host ""

