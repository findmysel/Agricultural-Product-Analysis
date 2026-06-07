<template>
  <div id="app" class="app-container">
    <el-container>
      <!-- 顶部导航栏 -->
      <el-header class="app-header">
        <div class="header-left">
          <div class="logo">🌾</div>
          <div class="header-title">
            <h1>京津冀农产品价格预测系统</h1>
            <p>Agricultural Price Prediction & Visualization Platform</p>
          </div>
        </div>
        <div class="header-right">
          <div class="system-status">
            <span v-if="systemStatus" :class="['status-indicator', systemStatus.status]" :title="systemStatus.message">
              {{ systemStatus.message }}
            </span>
          </div>
          <el-button type="primary" plain @click="handleUserCenter">
            <span>👤 用户中心</span>
          </el-button>
          <el-button type="info" plain @click="handleHelp">
            <span>? 帮助</span>
          </el-button>
        </div>
      </el-header>

      <el-container class="main-container">
        <!-- 左侧导航栏 -->
        <el-aside width="240px" class="app-sidebar">
          <div class="sidebar-header">
            <span class="sidebar-title">🗃 导航菜单</span>
          </div>
          <el-menu
            :default-active="activeMenu"
            @select="handleMenuSelect"
            class="el-menu-vertical"
            background-color="#f8f9fa"
            text-color="#333"
            active-text-color="#1890ff"
          >
            <template v-for="item in menuItems" :key="item.key">
              <el-menu-item :index="item.key" class="menu-item">
                <span class="menu-icon">{{ item.icon }}</span>
                <span>{{ item.label }}</span>
              </el-menu-item>
            </template>
          </el-menu>
          <div class="sidebar-footer">
            <div class="quick-info">
              <div class="info-item">
                <span class="label">系统状态</span>
                <el-tag v-if="systemStatus" :type="systemStatus.status === 'online' ? 'success' : 'danger'">
                  {{ systemStatus.status === 'online' ? '正常' : '离线' }}
                </el-tag>
              </div>
            </div>
          </div>
        </el-aside>

        <!-- 主内容区域 -->
        <el-main class="app-main">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script>
import { ref, watch, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'

export default {
  name: 'App',
  setup() {
    const router = useRouter()
    const route = useRoute()
    const activeMenu = ref('dashboard')
    const systemStatus = ref(null)
    const isLoading = ref(false)
    
    // 菜单配置
    const menuItems = [
      { key: 'dashboard', label: '仪表板', icon: '📊' },
      { key: 'data', label: '数据管理', icon: '📈' },
      { key: 'prediction', label: '价格预测', icon: '🔮' },
      { key: 'analysis', label: '数据分析', icon: '📉' },
      { key: 'models', label: '模型管理', icon: '🤖' },
      { key: 'settings', label: '系统设置', icon: '⚙️' }
    ]
    
    // 菜单选择处理
    const handleMenuSelect = (key) => {
      activeMenu.value = key
      router.push(`/${key}`)
    }
    
    // 监听路由变化，更新当前菜单
    watch(() => route.path, (newPath) => {
      const pathSegment = newPath.split('/')[1] || 'dashboard'
      if (menuItems.some(item => item.key === pathSegment)) {
        activeMenu.value = pathSegment
      }
    })
    
    // 初始化系统状态
    const initSystemStatus = async () => {
      try {
        isLoading.value = true
        const response = await fetch('http://localhost:5000/api/health')
        if (response.ok) {
          systemStatus.value = { status: 'online', message: '系统正常' }
        } else {
          systemStatus.value = { status: 'offline', message: '系统离线' }
        }
      } catch (error) {
        systemStatus.value = { status: 'offline', message: '连接失败' }
        console.error('Failed to fetch system status:', error)
      } finally {
        isLoading.value = false
      }
    }
    
    // 用户中心点击
    const handleUserCenter = () => {
      ElMessage.info('用户中心功能开发中')
    }
    
    // 帮助文档点击
    const handleHelp = () => {
      window.open('#/help', '_blank')
    }
    
    // 组件挂载时初始化
    onMounted(() => {
      initSystemStatus()
      // 同步路由
      const pathSegment = route.path.split('/')[1] || 'dashboard'
      if (menuItems.some(item => item.key === pathSegment)) {
        activeMenu.value = pathSegment
      }
    })
    
    return {
      activeMenu,
      handleMenuSelect,
      handleUserCenter,
      handleHelp,
      menuItems,
      systemStatus,
      isLoading
    }
  }
}
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.app-container {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f5f7fa;
}

/* 顶部导航栏 */
.app-header {
  background: linear-gradient(135deg, #1890ff 0%, #0050b3 100%);
  color: white;
  padding: 0 30px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 70px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 20px;
}

.logo {
  font-size: 32px;
  font-weight: bold;
}

.header-title h1 {
  margin: 0;
  font-size: 22px;
  font-weight: 600;
  letter-spacing: 0.5px;
}

.header-title p {
  margin: 4px 0 0 0;
  font-size: 12px;
  opacity: 0.85;
}

.header-right {
  display: flex;
  gap: 15px;
  align-items: center;
}

.system-status {
  display: flex;
  align-items: center;
  padding: 6px 12px;
  background-color: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
  font-size: 12px;
}

.status-indicator {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: white;
}

.status-indicator.online::before {
  content: '';
  width: 8px;
  height: 8px;
  background-color: #52c41a;
  border-radius: 50%;
  animation: pulse 2s infinite;
}

.status-indicator.offline::before {
  content: '';
  width: 8px;
  height: 8px;
  background-color: #ff4d4f;
  border-radius: 50%;
}

@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}

/* 主容器 */
.main-container {
  flex: 1;
  overflow: hidden;
}

/* 左侧导航栏 */
.app-sidebar {
  background-color: #f8f9fa;
  border-right: 1px solid #e8e8e8;
  overflow-y: auto;
  box-shadow: 2px 0 4px rgba(0, 0, 0, 0.02);
  position: relative;
  display: flex;
  flex-direction: column;
}

:deep(.el-menu) {
  flex: 1;
  overflow-y: auto;
  padding-bottom: 120px;
}

.sidebar-header {
  padding: 20px 15px;
  border-bottom: 1px solid #e8e8e8;
  background-color: #ffffff;
}

.sidebar-title {
  font-size: 14px;
  font-weight: 600;
  color: #333;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.sidebar-footer {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 15px;
  border-top: 1px solid #e8e8e8;
  background-color: #ffffff;
}

.quick-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.info-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 0;
  font-size: 12px;
}

.info-item .label {
  color: #999;
  font-weight: 500;
}

.menu-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 20px !important;
  margin: 4px 10px !important;
  border-radius: 6px;
  transition: all 0.3s ease;
}

.menu-item:hover {
  background-color: #e6f7ff !important;
  color: #1890ff !important;
}

.menu-icon {
  font-size: 16px;
  display: inline-block;
}

/* 主内容区域 */
.app-main {
  background-color: #f5f7fa;
  padding: 30px;
  overflow-y: auto;
  flex: 1;
}

/* 菜单样式 */
.el-menu-vertical {
  border-right: none;
  background-color: #f8f9fa;
}

:deep(.el-menu-item.is-active) {
  background-color: #e6f7ff !important;
  color: #1890ff !important;
  border-radius: 6px;
  margin: 4px 10px;
}

:deep(.el-menu-item) {
  color: #666;
}

/* 滚动条美化 */
::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

::-webkit-scrollbar-track {
  background: #f1f1f1;
}

::-webkit-scrollbar-thumb {
  background: #bbb;
  border-radius: 3px;
}

::-webkit-scrollbar-thumb:hover {
  background: #888;
}
</style>

