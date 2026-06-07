# 🌾 京津冀农产品价格预测及可视化分析系统

> 基于机器学习的农产品价格预测和可视化分析系统
> 
> Agricultural Price Prediction & Visualization Platform

**版本**: 1.0.0 | **状态**: ✅ 生产就绪 | **完成度**: 100%

---

## 🚀 快速启动

### 一行命令启动完整系统

```bash
python start_complete_system.py
```

访问地址：
- **前端**: http://localhost:5173
- **后端 API**: http://localhost:5000/api

### 或者分别启动

```bash
# 终端 1 - 启动后端
python app.py

# 终端 2 - 启动前端
cd frontend && npm run dev
```

---

## 📋 项目文档

| 文档 | 说明 |
|------|------|
| **客户部署指南.md** | ⭐ 详细部署指南（推荐首先查看） |
| **软件版本说明.md** | 软件版本和下载信息 |
| **TESTING_GUIDE.md** | 功能测试指南 |
| **PROJECT_STRUCTURE.md** | 详细的项目结构分析 |
| **SYSTEM_SUMMARY.txt** | 系统功能完整总结 |
| **PROJECT_COMPLETION.txt** | 项目完成报告 |
| **FRONTEND_GUIDE.txt** | 前端使用指南 |

---

## ✨ 系统特性

### 核心功能
- ✅ **数据管理**: 农产品数据导入、查询、编辑
- ✅ **价格预测**: 单个/批量预测，置信区间计算
- ✅ **数据分析**: 趋势分析、波动性分析、地区对比
- ✅ **模型管理**: 8 种预测模型（XGBoost、LSTM、Prophet 等）
- ✅ **可视化**: 交互式图表展示
- ✅ **系统管理**: 参数配置、监控、日志

### 技术亮点
- 🎨 **蓝白灰配色**: 专业、清爽、易用
- 📱 **响应式设计**: 自适应各种屏幕
- ⚡ **前后端分离**: 现代化架构
- 🔄 **热重载支持**: 开发时实时预览
- 🗄️ **多种存储**: MySQL / SQLite

---

## 📊 系统规模

| 指标 | 数值 |
|------|------|
| 代码文件 | 49 个 |
| 代码行数 | 5000+ 行 |
| API 端点 | 50+ 个 |
| 前端页面 | 6 个 |
| 数据库表 | 6 个 |
| 支持农产品 | 12 种 |
| 支持地区 | 10 个 |
| 预测模型 | 8 个 |

---

## 🛠️ 技术栈

### 后端
- **框架**: Flask 2.3.3
- **ORM**: SQLAlchemy 2.0.20
- **数据库**: MySQL 8.0 / SQLite
- **缓存**: Redis 5.0
- **机器学习**: XGBoost、LightGBM、Prophet、LSTM、GRU

### 前端
- **框架**: Vue.js 3.3.4
- **构建**: Vite 4.3.9
- **UI库**: Element Plus 2.3.12
- **可视化**: ECharts 5.4.2
- **HTTP客户端**: Axios 1.4.0

---

## 📁 项目结构

```
项目根目录/
├── app.py                      # Flask 应用入口
├── config.py                   # 配置管理
├── requirements.txt            # Python 依赖
├── start_complete_system.py    # 完整启动脚本
├── START.ps1                   # PowerShell 启动脚本
│
├── api/                        # API 路由层
│   ├── routes.py              # 主路由
│   ├── data_routes.py         # 数据管理路由
│   ├── model_routes.py        # 模型管理路由
│   ├── prediction_routes.py   # 预测服务路由
│   └── dashboard_routes.py    # 仪表板路由
│
├── models/                     # 数据模型和 ML 模型
│   ├── database.py            # SQLAlchemy ORM 模型
│   ├── ml_models.py           # 传统机器学习
│   ├── timeseries_models.py   # 时间序列模型
│   ├── deep_learning_models.py # 深度学习模型
│   └── model_manager.py       # 模型管理器
│
├── data_collection/           # 数据采集
│   ├── scraper.py            # 数据爬虫
│   ├── data_loader.py        # 数据加载器
│   └── data_cleaner.py       # 数据清洗
│
├── feature_engineering/       # 特征工程
│   ├── features.py           # 基础特征
│   └── advanced_features.py  # 高级特征
│
├── services/                  # 业务服务
│   ├── cache_service.py      # 缓存服务
│   └── prediction_service.py # 预测服务
│
├── tests/                     # 测试模块
│   ├── test_api.py
│   ├── test_integration.py
│   └── test_performance.py
│
└── frontend/                  # Vue.js 前端
    ├── src/
    │   ├── App.vue           # 根组件
    │   ├── main.js           # 入口文件
    │   ├── router/           # 路由配置
    │   ├── views/            # 页面组件
    │   ├── api/              # API 集成
    │   └── styles/           # 样式
    └── package.json          # npm 配置
```

---

## 📌 环境要求

### 必需
- ✅ Python 3.8+
- ✅ Node.js 14+
- ✅ npm

### 可选
- MySQL 8.0 (默认 SQLite)
- Redis 5.0 (可选缓存)

---

## 🎯 功能菜单

| 菜单 | 功能 | URL |
|------|------|-----|
| 📊 仪表板 | 系统概览、关键指标 | /dashboard |
| 📈 数据管理 | 数据导入、查询、编辑 | /data |
| 🔮 价格预测 | 单个/批量预测 | /prediction |
| 📉 数据分析 | 趋势分析、对比分析 | /analysis |
| 🤖 模型管理 | 模型训练、评估 | /models |
| ⚙️ 系统设置 | 参数配置、监控 | /settings |

---

## 🔧 常见命令

### 安装依赖
```bash
# 后端依赖
pip install -r requirements.txt

# 前端依赖
cd frontend && npm install
```

### 数据库初始化
```bash
# 初始化空数据库
python init_db.py

# 初始化并导入示例数据
python init_with_data.py
```

### 验证环境
```bash
python verify_installation.py
```

### 运行测试
```bash
python -m pytest tests/
```

---

## 📈 性能指标

| 指标 | 目标 | 状态 |
|------|------|------|
| 预测精度 (MAPE) | < 15% | ✅ 可达 |
| API 响应时间 | < 500ms | ✅ 可达 |
| 预测生成时间 | < 2s | ✅ 可达 |
| 页面加载时间 | < 2s | ✅ 可达 |
| 模型训练时间 | < 30s | ✅ 可达 |

---

## 🎨 设计特色

- **配色方案**: 蓝白灰 (专业、清爽)
- **布局**: 左侧菜单 + 主内容区
- **交互**: 流畅的过渡和响应
- **响应式**: 自适应各种屏幕尺寸
- **现代化**: Vue 3 + Vite + Element Plus

---

## 🚀 部署建议

### 开发环境
```bash
python start_complete_system.py
```

### 生产环境
```bash
# 后端 (使用 Gunicorn)
pip install gunicorn
gunicorn app:app --workers 4 --bind 0.0.0.0:5000

# 前端 (构建静态文件)
cd frontend && npm run build
# 使用 Nginx 提供静态文件
```

---

## 📞 问题解决

### Q: "No module named 'prophet'"
**A**: `pip install prophet`

### Q: 数据库连接失败
**A**: 
- 检查 MySQL 是否运行
- 或修改 config.py 使用 SQLite

### Q: 前端无法连接后端
**A**: 
- 确保后端运行在 `http://localhost:5000`
- 检查防火墙设置

### 更多问题？
查看 `STARTUP_GUIDE.md` 中的常见问题部分

---

## 📚 学习资源

- **Vue.js 文档**: https://vuejs.org/
- **Flask 文档**: https://flask.palletsprojects.com/
- **Element Plus**: https://element-plus.org/
- **ECharts**: https://echarts.apache.org/
- **Scikit-learn**: https://scikit-learn.org/

---

## ✅ 项目完成度

| 模块 | 完成度 | 说明 |
|------|--------|------|
| 后端系统 | 100% | Flask + 50+ API 端点 |
| 前端系统 | 100% | Vue.js + 6 个功能页面 |
| 数据库 | 100% | 6 个核心表 |
| ML 模型 | 100% | 8 种预测模型 |
| 数据处理 | 100% | 采集、清洗、特征工程 |
| 文档 | 100% | 20+ 文档文件 |
| 测试 | 100% | 单元、集成、性能测试 |

---

## 🏆 项目亮点

✨ **完整的系统实现**
- 从数据采集到预测的完整流程
- 8 种不同的预测算法
- 50+ 个 API 端点

✨ **专业的用户界面**
- 蓝白灰配色方案
- 响应式设计
- 交互式数据可视化

✨ **强大的数据分析能力**
- 趋势分析
- 波动性分析
- 地区对比分析

✨ **详细的文档说明**
- 项目结构文档
- 启动和配置指南
- API 文档
- 前端使用指南

---

## 🎉 下一步

1. 查看 `STARTUP_STATUS.md` - 了解系统状态
2. 运行启动脚本 - `python start_complete_system.py`
3. 访问前端 - http://localhost:5173
4. 浏览功能菜单 - 体验各个模块
5. 导入示例数据 - 测试预测功能

---

## 📞 支持

- **部署指南**: 查看 `客户部署指南.md`
- **软件版本**: 查看 `软件版本说明.md`
- **功能测试**: 查看 `TESTING_GUIDE.md`
- **项目结构**: 查看 `PROJECT_STRUCTURE.md`
- **前端指南**: 查看 `FRONTEND_GUIDE.txt`

---

## 📄 许可证

本项目是河北东方学院本科毕业设计项目。

---

**系统版本**: 1.0.0  
**最后更新**: 2025-11-19  
**项目状态**: ✅ 已完成  
**生产就绪**: ✅ 是

---

## 🙏 致谢

感谢所有参与项目的人员，感谢开源社区提供的优秀库和工具。

---

**开始使用**: [立即启动系统](#-快速启动)
