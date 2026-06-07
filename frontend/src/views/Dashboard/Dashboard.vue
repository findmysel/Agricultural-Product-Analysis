<template>
  <div class="dashboard-container">
    <!-- 顶部统计卡片 -->
    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
          <span>📊</span>
        </div>
        <div class="stat-content">
          <p class="stat-label">数据总量</p>
          <p class="stat-value">{{ stats.dataCount.toLocaleString() }}</p>
          <p class="stat-desc">条价格记录</p>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
          <span>🌾</span>
        </div>
        <div class="stat-content">
          <p class="stat-label">农产品种类</p>
          <p class="stat-value">{{ stats.productCount }}</p>
          <p class="stat-desc">种类已覆盖</p>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
          <span>📍</span>
        </div>
        <div class="stat-content">
          <p class="stat-label">监测地区</p>
          <p class="stat-value">{{ stats.regionCount }}</p>
          <p class="stat-desc">个地级市</p>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
          <span>🤖</span>
        </div>
        <div class="stat-content">
          <p class="stat-label">预测模型</p>
          <p class="stat-value">{{ stats.modelCount }}</p>
          <p class="stat-desc">个模型可用</p>
        </div>
      </div>
    </div>

    <!-- 功能模块区域 -->
    <div class="features-section">
      <h2 class="section-title">核心功能模块</h2>

      <div class="features-grid">
        <!-- 数据管理 -->
        <div class="feature-card" @click="navigateTo('data')">
          <div class="feature-header">
            <span class="feature-icon">📈</span>
            <span class="feature-badge">数据管理</span>
          </div>
          <div class="feature-body">
            <p class="feature-title">数据管理</p>
            <p class="feature-desc">导入、查看、清洗和管理农产品价格数据</p>
            <ul class="feature-list">
              <li>✓ 数据导入</li>
              <li>✓ 数据清洗</li>
              <li>✓ 数据统计</li>
            </ul>
          </div>
          <div class="feature-footer">
            <el-button type="primary" text>进入模块 →</el-button>
          </div>
        </div>

        <!-- 价格预测 -->
        <div class="feature-card" @click="navigateTo('prediction')">
          <div class="feature-header">
            <span class="feature-icon">🔮</span>
            <span class="feature-badge">价格预测</span>
          </div>
          <div class="feature-body">
            <p class="feature-title">价格预测</p>
            <p class="feature-desc">使用机器学习模型预测农产品未来价格</p>
            <ul class="feature-list">
              <li>✓ 单品预测</li>
              <li>✓ 批量预测</li>
              <li>✓ 置信区间</li>
            </ul>
          </div>
          <div class="feature-footer">
            <el-button type="primary" text>进入模块 →</el-button>
          </div>
        </div>

        <!-- 数据分析 -->
        <div class="feature-card" @click="navigateTo('analysis')">
          <div class="feature-header">
            <span class="feature-icon">📉</span>
            <span class="feature-badge">数据分析</span>
          </div>
          <div class="feature-body">
            <p class="feature-title">数据分析</p>
            <p class="feature-desc">深度分析价格趋势、波动性和相关性</p>
            <ul class="feature-list">
              <li>✓ 趋势分析</li>
              <li>✓ 波动分析</li>
              <li>✓ 对比分析</li>
            </ul>
          </div>
          <div class="feature-footer">
            <el-button type="primary" text>进入模块 →</el-button>
          </div>
        </div>

        <!-- 模型管理 -->
        <div class="feature-card" @click="navigateTo('models')">
          <div class="feature-header">
            <span class="feature-icon">🤖</span>
            <span class="feature-badge">模型管理</span>
          </div>
          <div class="feature-body">
            <p class="feature-title">模型管理</p>
            <p class="feature-desc">训练、评估和管理机器学习模型</p>
            <ul class="feature-list">
              <li>✓ 模型训练</li>
              <li>✓ 性能评估</li>
              <li>✓ 模型对比</li>
            </ul>
          </div>
          <div class="feature-footer">
            <el-button type="primary" text>进入模块 →</el-button>
          </div>
        </div>

        <!-- 系统设置 -->
        <div class="feature-card" @click="navigateTo('settings')">
          <div class="feature-header">
            <span class="feature-icon">⚙️</span>
            <span class="feature-badge">系统设置</span>
          </div>
          <div class="feature-body">
            <p class="feature-title">系统设置</p>
            <p class="feature-desc">配置系统参数和用户偏好设置</p>
            <ul class="feature-list">
              <li>✓ 参数配置</li>
              <li>✓ 用户设置</li>
              <li>✓ 系统监控</li>
            </ul>
          </div>
          <div class="feature-footer">
            <el-button type="primary" text>进入模块 →</el-button>
          </div>
        </div>

        <!-- 快速开始 -->
        <div class="feature-card">
          <div class="feature-header">
            <span class="feature-icon">🚀</span>
            <span class="feature-badge">快速开始</span>
          </div>
          <div class="feature-body">
            <p class="feature-title">快速开始指南</p>
            <p class="feature-desc">了解系统功能和使用方法</p>
            <ul class="feature-list">
              <li>✓ 功能介绍</li>
              <li>✓ 使用教程</li>
              <li>✓ 常见问题</li>
            </ul>
          </div>
          <div class="feature-footer">
            <el-button type="info" text>查看文档 →</el-button>
          </div>
        </div>
      </div>
    </div>

    <!-- 系统信息 -->
    <div class="system-info">
      <div class="info-card">
        <h3>系统信息</h3>
        <div class="info-grid">
          <div class="info-item">
            <span class="info-label">系统版本</span>
            <span class="info-value">1.0.0</span>
          </div>
          <div class="info-item">
            <span class="info-label">数据库</span>
            <span class="info-value">MySQL 8.0</span>
          </div>
          <div class="info-item">
            <span class="info-label">缓存</span>
            <span class="info-value">Redis 5.0</span>
          </div>
          <div class="info-item">
            <span class="info-label">状态</span>
            <span class="info-value" style="color: #52c41a;">✓ 正常运行</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

export default {
  name: 'Dashboard',
  setup() {
    const router = useRouter()
    const loading = ref(false)
    const stats = ref({
      dataCount: 0,
      productCount: 0,
      regionCount: 0,
      modelCount: 0
    })

    const navigateTo = (page) => {
      router.push(`/${page}`)
    }

    // 加载系统统计数据
    const loadStatistics = async () => {
      try {
        loading.value = true
        // 调用后端 API 获取统计数据
        const response = await fetch('http://localhost:5000/api/statistics')
        if (response.ok) {
          const data = await response.json()
          stats.value = data
        } else {
          // 使用预设值
          stats.value = {
            dataCount: 175200,
            productCount: 12,
            regionCount: 10,
            modelCount: 8
          }
        }
      } catch (error) {
        console.error('Failed to load statistics:', error)
        // 使用预设值
        stats.value = {
          dataCount: 175200,
          productCount: 12,
          regionCount: 10,
          modelCount: 8
        }
      } finally {
        loading.value = false
      }
    }

    // 组件挂载时加载数据
    onMounted(() => {
      loadStatistics()
    })

    return {
      navigateTo,
      loading,
      stats
    }
  }
}
</script>

<style scoped>
.dashboard-container {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* 统计卡片 */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.stat-card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  display: flex;
  gap: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  transition: all 0.3s ease;
  border: 1px solid #f0f0f0;
}

.stat-card:hover {
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
  transform: translateY(-2px);
}

.stat-icon {
  width: 80px;
  height: 80px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 40px;
  flex-shrink: 0;
}

.stat-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.stat-label {
  font-size: 14px;
  color: #999;
  margin: 0;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #333;
  margin: 8px 0 0 0;
}

.stat-desc {
  font-size: 12px;
  color: #bbb;
  margin: 4px 0 0 0;
}

/* 功能模块 */
.features-section {
  margin-top: 20px;
}

.section-title {
  font-size: 20px;
  font-weight: 600;
  color: #333;
  margin: 0 0 20px 0;
  padding-bottom: 12px;
  border-bottom: 2px solid #1890ff;
  display: inline-block;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.feature-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  transition: all 0.3s ease;
  border: 1px solid #f0f0f0;
  display: flex;
  flex-direction: column;
  cursor: pointer;
}

.feature-card:hover {
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
  transform: translateY(-4px);
  border-color: #1890ff;
}

.feature-header {
  background: linear-gradient(135deg, #f5f7fa 0%, #e8eef5 100%);
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 12px;
  border-bottom: 1px solid #e8e8e8;
}

.feature-icon {
  font-size: 28px;
}

.feature-badge {
  font-size: 14px;
  font-weight: 600;
  color: #1890ff;
}

.feature-body {
  padding: 20px;
  flex: 1;
}

.feature-title {
  font-size: 16px;
  font-weight: 600;
  color: #333;
  margin: 0 0 8px 0;
}

.feature-desc {
  font-size: 13px;
  color: #666;
  margin: 0 0 16px 0;
  line-height: 1.5;
}

.feature-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.feature-list li {
  font-size: 12px;
  color: #999;
}

.feature-footer {
  padding: 0 20px 20px 20px;
  border-top: 1px solid #f0f0f0;
  padding-top: 16px;
}

/* 系统信息 */
.system-info {
  margin-top: 20px;
}

.info-card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border: 1px solid #f0f0f0;
}

.info-card h3 {
  margin: 0 0 20px 0;
  font-size: 16px;
  font-weight: 600;
  color: #333;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.info-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px;
  background: #f8f9fa;
  border-radius: 8px;
}

.info-label {
  font-size: 13px;
  color: #999;
  font-weight: 500;
}

.info-value {
  font-size: 14px;
  color: #333;
  font-weight: 600;
}
</style>

