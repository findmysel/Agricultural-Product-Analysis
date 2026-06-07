<template>
  <div class="analysis">
    <el-card>
      <el-form :model="queryForm" label-width="100px" style="margin-bottom: 20px">
        <el-row :gutter="20">
          <el-col :xs="24" :sm="12">
            <el-form-item label="农产品">
              <el-select v-model="queryForm.product_id" placeholder="选择农产品" @change="loadCharts">
                <el-option
                  v-for="product in products"
                  :key="product.id"
                  :label="product.name"
                  :value="product.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :xs="24" :sm="12">
            <el-form-item label="区域">
              <el-select v-model="queryForm.region_id" placeholder="选择区域" @change="loadCharts">
                <el-option
                  v-for="region in regions"
                  :key="region.id"
                  :label="region.name"
                  :value="region.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
    </el-card>

    <!-- 统计信息 -->
    <el-card style="margin-top: 20px">
      <template #header>
        <span>🔢 价格统计</span>
      </template>
      <el-row :gutter="20">
        <el-col :xs="24" :sm="8">
          <div class="stat-card">
            <div class="stat-label">平均价格</div>
            <div class="stat-value">{{ statistics.mean?.toFixed(2) }} 元</div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="8">
          <div class="stat-card">
            <div class="stat-label">最低价格</div>
            <div class="stat-value">{{ statistics.min?.toFixed(2) }} 元</div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="8">
          <div class="stat-card">
            <div class="stat-label">最高价格</div>
            <div class="stat-value">{{ statistics.max?.toFixed(2) }} 元</div>
          </div>
        </el-col>
      </el-row>
    </el-card>

    <!-- 波动率 -->
    <el-card style="margin-top: 20px">
      <template #header>
        <span>📈 价格波动率</span>
      </template>
      <div class="volatility-info">
        <span>波动率: {{ volatility?.volatility?.toFixed(4) || '0.0000' }}</span>
        <span v-if="(volatility?.volatility || 0) > 0.1" style="color: #f56c6c; margin-left: 20px">⚠️ 高波动性</span>
        <span v-else style="color: #67c23a; margin-left: 20px">✓ 正常波动</span>
      </div>
    </el-card>

    <!-- 图表 -->
    <el-card style="margin-top: 20px">
      <template #header>
        <span>📊 价格走势图</span>
      </template>
      <div id="trendChart" style="width: 100%; height: 400px"></div>
    </el-card>

    <el-card style="margin-top: 20px">
      <template #header>
        <span>🏆 区域比较</span>
      </template>
      <div id="comparisonChart" style="width: 100%; height: 400px"></div>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import * as echarts from 'echarts'
import api from '@/services/api'

export default {
  name: 'Analysis',
  setup() {
    const products = ref([])
    const regions = ref([])
    const statistics = ref({ mean: 0, min: 0, max: 0 })
    const volatility = ref({ volatility: 0 })
    let trendChart = null
    let comparisonChart = null

    const queryForm = ref({
      product_id: null,
      region_id: null
    })

    const loadProducts = async () => {
      try {
        products.value = await api.getProducts()
        if (products.value.length > 0) {
          queryForm.value.product_id = products.value[0].id
        }
      } catch (error) {
        ElMessage.error('加载产品失败')
      }
    }

    const loadRegions = async () => {
      try {
        regions.value = await api.getRegions()
        if (regions.value.length > 0) {
          queryForm.value.region_id = regions.value[0].id
        }
      } catch (error) {
        ElMessage.error('加载区域失败')
      }
    }

    const loadCharts = async () => {
      if (!queryForm.value.product_id || !queryForm.value.region_id) return

      try {
        // 加载统计数据
        statistics.value = await api.getPriceStatistics(queryForm.value.product_id, queryForm.value.region_id)
        
        // 加载波动率
        volatility.value = await api.getVolatility(queryForm.value.product_id, queryForm.value.region_id)
        
        // 加载价格趋势
        const trendData = await api.getPriceTrend(queryForm.value.product_id, queryForm.value.region_id)
        drawTrendChart(trendData)
        
        // 加载区域比较
        const comparisonData = await api.getRegionComparison(queryForm.value.product_id)
        drawComparisonChart(comparisonData)
      } catch (error) {
        ElMessage.error('加载数据失败')
      }
    }

    const drawTrendChart = (data) => {
      const sortedData = [...data].sort((a, b) => new Date(a.date) - new Date(b.date))
      const dates = sortedData.map(d => d.date.split('T')[0])
      const prices = sortedData.map(d => d.price)

      const option = {
        title: { text: '价格走势' },
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: dates },
        yAxis: { type: 'value' },
        series: [
          {
            name: '价格',
            data: prices,
            type: 'line',
            smooth: true,
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(0, 150, 136, 0.3)' },
                { offset: 1, color: 'rgba(0, 150, 136, 0)' }
              ])
            },
            itemStyle: { color: '#009688' }
          }
        ]
      }

      if (!trendChart) {
        trendChart = echarts.init(document.getElementById('trendChart'))
      }
      trendChart.setOption(option)
    }

    const drawComparisonChart = (data) => {
      const regions_data = data.map(d => ({
        name: `区域 ${d.region_id}`,
        value: d.avg_price
      }))

      const option = {
        title: { text: '各区域平均价格' },
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: regions_data.map(d => d.name) },
        yAxis: { type: 'value' },
        series: [
          {
            name: '平均价格',
            data: regions_data.map(d => d.value),
            type: 'bar',
            itemStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: '#667eea' },
                { offset: 1, color: '#764ba2' }
              ])
            }
          }
        ]
      }

      if (!comparisonChart) {
        comparisonChart = echarts.init(document.getElementById('comparisonChart'))
      }
      comparisonChart.setOption(option)
    }

    onMounted(() => {
      loadProducts()
      loadRegions()
    })

    return {
      products,
      regions,
      queryForm,
      statistics,
      volatility,
      loadCharts
    }
  }
}
</script>

<style scoped>
.analysis {
  padding: 20px;
}

.stat-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 20px;
  border-radius: 8px;
  text-align: center;
}

.stat-label {
  font-size: 14px;
  margin-bottom: 10px;
  opacity: 0.9;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
}

.volatility-info {
  font-size: 16px;
  padding: 20px;
  background: #f5f7fa;
  border-radius: 4px;
}
</style>
