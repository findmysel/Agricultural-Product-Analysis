<template>
  <div class="settings">
    <el-card>
      <template #header>
        <span>系统设置</span>
      </template>

      <!-- 系统状态 -->
      <el-divider>系统状态</el-divider>
      
      <el-row :gutter="20" style="margin-top: 20px">
        <el-col :xs="24" :sm="12" :md="6">
          <div class="status-card success">
            <div class="status-icon">✅</div>
            <div class="status-label">后端服务</div>
            <div class="status-value">{{ systemStatus.backend }}</div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :md="6">
          <div class="status-card success">
            <div class="status-icon">🗄️</div>
            <div class="status-label">数据库</div>
            <div class="status-value">{{ systemStatus.database }}</div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :md="6">
          <div class="status-card success">
            <div class="status-icon">🌐</div>
            <div class="status-label">前端服务</div>
            <div class="status-value">{{ systemStatus.frontend }}</div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :md="6">
          <div class="status-card success">
            <div class="status-icon">⏰</div>
            <div class="status-label">系统时间</div>
            <div class="status-value">{{ currentTime }}</div>
          </div>
        </el-col>
      </el-row>

      <!-- 系统信息 -->
      <el-divider>系统信息</el-divider>
      
      <el-row :gutter="20" style="margin-top: 20px">
        <el-col :xs="24" :sm="12">
          <div class="info-group">
            <span class="label">系统名称：</span>
            <span class="value">京津冀农产品价格预测系统</span>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12">
          <div class="info-group">
            <span class="label">系统类型：</span>
            <span class="value">AI预测分析平台</span>
          </div>
        </el-col>
      </el-row>

      <el-row :gutter="20" style="margin-top: 15px">
        <el-col :xs="24" :sm="12">
          <div class="info-group">
            <span class="label">核心功能：</span>
            <span class="value">价格预测、数据分析、模型管理</span>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12">
          <div class="info-group">
            <span class="label">预测模型：</span>
            <span class="value">8个ML模型集成</span>
          </div>
        </el-col>
      </el-row>

      <!-- 刷新按马 -->
      <div style="margin-top: 30px; text-align: center">
        <el-button @click="refreshStatus" :loading="loading" type="primary">
          刷新状态
        </el-button>
      </div>

      <!-- 关于系统 -->
      <el-divider>关于系统</el-divider>
      
      <el-row :gutter="20" style="margin-top: 20px">
        <el-col :xs="24">
          <div class="intro-section">
            <h3>🌟 系统简介</h3>
            <p>京津冀农产品价格预测与可视化分析系统是一个基于機器学習技術的专业平台。本系统提供了同模数据采集、处理、分析且预测功能。通过集堈8个先进的機器学習模型，为农产品价格预测提供可靠的数据支持。</p>
            
            <div class="feature-highlights">
              <div class="feature-item">
                <span class="feature-icon">📄</span>
                <div>
                  <strong>数据管理</strong>
                  <p>上传、处理、管理农产品价格数据</p>
                </div>
              </div>
              <div class="feature-item">
                <span class="feature-icon">🕐</span>
                <div>
                  <strong>价格预测</strong>
                  <p>多模型预测农产品未来价格趋势</p>
                </div>
              </div>
              <div class="feature-item">
                <span class="feature-icon">📈</span>
                <div>
                  <strong>数据分析</strong>
                  <p>深度分析价格趋势和波动性</p>
                </div>
              </div>
              <div class="feature-item">
                <span class="feature-icon">🤖</span>
                <div>
                  <strong>模型管理</strong>
                  <p>訓練、計讀和對比機器学習模型</p>
                </div>
              </div>
            </div>
            
            <div class="system-specs">
              <h4>核心特性</h4>
              <ul>
                <li>8个ML模型：XGBoost、LightGBM、Random Forest、LSTM、GRU、ARIMA、Prophet、Ensemble</li>
                <li>完整的数据管理功能：采集、清洗、统计</li>
                <li>多维度数据分析：趋势分析、波动率、区域对比</li>
                <li>可视化展示：实時图表和统计信息</li>
              </ul>
            </div>
          </div>
        </el-col>
      </el-row>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from "vue"
import { ElMessage } from "element-plus"
import api from "@/services/api"

export default {
  name: "Settings",
  setup() {
    const systemStatus = ref({
      backend: "正常",
      database: "正常",
      frontend: "正常"
    })
    
    const currentTime = ref("")
    const loading = ref(false)

    const updateTime = () => {
      const now = new Date()
      currentTime.value = now.toLocaleString("zh-CN")
    }

    const refreshStatus = async () => {
      loading.value = true
      try {
        const healthCheck = await api.checkHealth()
        systemStatus.value.backend = healthCheck.status === "healthy" ? "正常" : "异常"
        ElMessage.success("状态已更新")
      } catch (error) {
        console.error("Refresh status error:", error)
        ElMessage.error("更新状态失败")
      } finally {
        loading.value = false
      }
    }

    onMounted(async () => {
      updateTime()
      setInterval(updateTime, 1000)
      await refreshStatus()
    })

    return {
      systemStatus,
      currentTime,
      loading,
      refreshStatus
    }
  }
}
</script>

<style scoped>
.settings {
  padding: 20px;
}

.intro-section {
  background: #f5f7fa;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 20px;
}

.intro-section h3 {
  margin: 0 0 15px 0;
  color: #333;
  font-size: 18px;
}

.intro-section p {
  margin: 0 0 20px 0;
  color: #666;
  line-height: 1.6;
}

.feature-highlights {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 15px;
  margin-bottom: 20px;
}

.feature-item {
  display: flex;
  gap: 12px;
  padding: 12px;
  background: white;
  border-radius: 6px;
  border: 1px solid #e8e8e8;
}

.feature-icon {
  font-size: 24px;
  flex-shrink: 0;
}

.feature-item strong {
  display: block;
  color: #333;
  margin-bottom: 4px;
}

.feature-item p {
  margin: 0;
  font-size: 12px;
  color: #999;
}

.system-specs {
  background: white;
  padding: 15px;
  border-radius: 6px;
  border: 1px solid #e8e8e8;
}

.system-specs h4 {
  margin: 0 0 12px 0;
  color: #333;
  font-size: 14px;
}

.system-specs ul {
  margin: 0;
  padding-left: 20px;
  list-style: none;
}

.system-specs li {
  padding: 6px 0;
  color: #666;
  font-size: 13px;
  line-height: 1.5;
}

.status-card {
  padding: 20px;
  border-radius: 8px;
  text-align: center;
  color: white;
  transition: all 0.3s;
}

.status-card.success {
  background: linear-gradient(135deg, #67c23a 0%, #85ce61 100%);
}

.status-icon {
  font-size: 28px;
  margin-bottom: 10px;
}

.status-label {
  font-size: 12px;
  opacity: 0.9;
  margin-bottom: 8px;
}

.status-value {
  font-size: 16px;
  font-weight: bold;
}

.info-group {
  padding: 12px;
  background: #f5f7fa;
  border-radius: 4px;
  display: flex;
  align-items: center;
}

.label {
  font-weight: bold;
  color: #333;
  margin-right: 10px;
  min-width: 100px;
}

.value {
  color: #666;
  flex: 1;
}

:deep(.el-divider) {
  margin: 20px 0;
}
</style>
