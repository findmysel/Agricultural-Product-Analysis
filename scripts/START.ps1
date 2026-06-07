# Windows PowerShell 启动脚本
# 启动京津冀农产品价格预测系统前后端

Write-Host "`n" -ForegroundColor Green
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║  京津冀农产品价格预测及可视化分析系统                      ║" -ForegroundColor Cyan
Write-Host "║  启动脚本 (Windows PowerShell)                             ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host "`n"

# 获取当前目录
$projectRoot = Get-Location
Write-Host "项目路径: $projectRoot" -ForegroundColor Yellow

# 检查 Python
Write-Host "`n[1/4] 检查 Python..." -ForegroundColor Cyan
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Python 未找到，请先安装 Python 3.8 或以上版本" -ForegroundColor Red
    exit 1
}

# 检查 npm
Write-Host "`n[2/4] 检查 npm..." -ForegroundColor Cyan
$npmVersion = npm --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ npm $npmVersion" -ForegroundColor Green
} else {
    Write-Host "✗ npm 未找到，请先安装 Node.js" -ForegroundColor Yellow
}

# 安装后端依赖
Write-Host "`n[3/4] 检查后端依赖..." -ForegroundColor Cyan
$propsFile = "requirements.txt"
if (Test-Path $propsFile) {
    Write-Host "✓ 依赖文件存在，使用现有依赖" -ForegroundColor Green
} else {
    Write-Host "⚠ 未找到 requirements.txt" -ForegroundColor Yellow
}

# 安装前端依赖
Write-Host "`n[4/4] 检查前端依赖..." -ForegroundColor Cyan
$frontendPath = Join-Path $projectRoot "frontend"
$nodeModulesPath = Join-Path $frontendPath "node_modules"
if (Test-Path $nodeModulesPath) {
    Write-Host "✓ 前端依赖已安装" -ForegroundColor Green
} else {
    Write-Host "⚠ 前端依赖未安装，正在安装..." -ForegroundColor Yellow
    Push-Location $frontendPath
    npm install
    Pop-Location
}

Write-Host "`n" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "准备启动系统..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan

# 启动后端
Write-Host "`n[A] 启动后端服务..." -ForegroundColor Green
Write-Host "后端地址: http://localhost:5000" -ForegroundColor Cyan
$backendProcess = Start-Process python -ArgumentList "app.py" -WindowStyle Normal -PassThru
Write-Host "✓ 后端已启动 (PID: $($backendProcess.Id))" -ForegroundColor Green

# 等待后端启动
Start-Sleep -Seconds 3

# 启动前端
Write-Host "`n[B] 启动前端服务..." -ForegroundColor Green
Write-Host "前端地址: http://localhost:5173" -ForegroundColor Cyan
Push-Location $frontendPath
$frontendProcess = Start-Process npm -ArgumentList "run","dev" -WindowStyle Normal -PassThru
Pop-Location
Write-Host "✓ 前端已启动 (PID: $($frontendProcess.Id))" -ForegroundColor Green

# 等待前端启动
Start-Sleep -Seconds 5

Write-Host "`n" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host "系统启动完成！" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Green

Write-Host "`n访问地址:" -ForegroundColor Cyan
Write-Host "  前端: http://localhost:5173" -ForegroundColor Yellow
Write-Host "  后端: http://localhost:5000/api" -ForegroundColor Yellow
Write-Host "  API 健康检查: http://localhost:5000/api/health" -ForegroundColor Yellow

Write-Host "`n功能菜单:" -ForegroundColor Cyan
Write-Host "  📊 仪表板: http://localhost:5173/dashboard" -ForegroundColor Yellow
Write-Host "  📈 数据管理: http://localhost:5173/data" -ForegroundColor Yellow
Write-Host "  🔮 价格预测: http://localhost:5173/prediction" -ForegroundColor Yellow
Write-Host "  📉 数据分析: http://localhost:5173/analysis" -ForegroundColor Yellow
Write-Host "  🤖 模型管理: http://localhost:5173/models" -ForegroundColor Yellow
Write-Host "  ⚙️  系统设置: http://localhost:5173/settings" -ForegroundColor Yellow

Write-Host "`n控制信息:" -ForegroundColor Cyan
Write-Host "  后端日志: logs/app.log" -ForegroundColor Yellow
Write-Host "  关闭系统: 关闭两个命令行窗口 或 按 Ctrl+C" -ForegroundColor Yellow

Write-Host "`n提示:" -ForegroundColor Yellow
Write-Host "  - 如果需要修改端口，请编辑 config.py 和 vite.config.js" -ForegroundColor Gray
Write-Host "  - 初次使用建议查看 STARTUP_GUIDE.md 获取详细说明" -ForegroundColor Gray
Write-Host "  - 问题排查请参考 STARTUP_GUIDE.md 中的常见问题部分" -ForegroundColor Gray

Write-Host "`n按任意键关闭此窗口..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
