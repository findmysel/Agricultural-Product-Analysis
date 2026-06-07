<template>
  <div class="models">
    <el-tabs>
      <!-- 妯″瀷鍒楄〃 -->
      <el-tab-pane label="模型列表" name="list">
        <el-card style="margin-top: 20px">
          <template #header>
            <span>可用模型</span>
          </template>
          <el-row :gutter="20">
            <el-col v-for="model in models" :key="model.name" :xs="24" :sm="12" :md="8">
              <div class="model-card">
                <div class="model-name">{{ model.label }}</div>
                <div class="model-desc">{{ model.name }}</div>
              </div>
            </el-col>
          </el-row>
        </el-card>
      </el-tab-pane>

      <!-- 鎬ц兘瀵规瘮 -->
      <el-tab-pane label="性能对比" name="performance">
        <el-card style="margin-top: 20px">
          <template #header>
            <span>模型性能指标</span>
          </template>
          
          <el-row :gutter="20" v-if="bestMetrics">
            <el-col :xs="24" :sm="12" :md="8">
              <div class="metric-card success">
                <div class="metric-label">Best Model</div>
                <div class="metric-value">{{ bestMetrics.model_name }}</div>
              </div>
            </el-col>
            <el-col :xs="24" :sm="12" :md="8">
              <div class="metric-card">
                <div class="metric-label">MAPE</div>
                <div class="metric-value">{{ (bestMetrics.mape * 100).toFixed(2) }}%</div>
              </div>
            </el-col>
            <el-col :xs="24" :sm="12" :md="8">
              <div class="metric-card">
                <div class="metric-label">R-squared</div>
                <div class="metric-value">{{ (bestMetrics.r2 * 100).toFixed(2) }}%</div>
              </div>
            </el-col>
          </el-row>

          <el-table :data="metrics" stripe style="margin-top: 20px" v-if="metrics.length > 0">
            <el-table-column prop="model_name" label="模型名称" width="150" />
            <el-table-column prop="mape" label="MAPE">
              <template #default="{ row }">
                {{ (row.mape * 100).toFixed(2) }}%
              </template>
            </el-table-column>
            <el-table-column prop="r2" label="R-squared">
              <template #default="{ row }">
                {{ (row.r2 * 100).toFixed(2) }}%
              </template>
            </el-table-column>
          </el-table>

          <el-empty description="暂无指标数据" v-if="metrics.length === 0" />
        </el-card>
      </el-tab-pane>

      <!-- 妯″瀷璁粌 -->
      <el-tab-pane label="模型训练" name="train">
        <el-card style="margin-top: 20px">
          <template #header>
            <span>模型训练配置</span>
          </template>
          
          <el-form :model="modelForm" label-width="120px" style="max-width: 600px">
            <el-form-item label="选择模型">
              <el-select v-model="modelForm.model_name" placeholder="选择模型">
                <el-option label="XGBoost" value="xgboost" />
                <el-option label="LightGBM" value="lightgbm" />
                <el-option label="Random Forest" value="random_forest" />
                <el-option label="LSTM" value="lstm" />
                <el-option label="GRU" value="gru" />
                <el-option label="ARIMA" value="arima" />
                <el-option label="Prophet" value="prophet" />
                <el-option label="Ensemble" value="ensemble" />
              </el-select>
            </el-form-item>

            <el-form-item label="产品">
              <el-select v-model="modelForm.product_id" placeholder="选择产品">
                <el-option
                  v-for="product in products"
                  :key="product.id"
                  :label="product.name"
                  :value="product.id"
                />
              </el-select>
            </el-form-item>

            <el-form-item label="区域">
              <el-select v-model="modelForm.region_id" placeholder="选择区域">
                <el-option
                  v-for="region in regions"
                  :key="region.id"
                  :label="region.name"
                  :value="region.id"
                />
              </el-select>
            </el-form-item>

            <el-form-item>
              <el-button type="primary" @click="trainModel" :loading="trainingLoading">
                Start Training
              </el-button>
              <el-button @click="evaluateModel" :loading="evaluatingLoading">
                Evaluate Model
              </el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/services/api'

export default {
  name: 'Models',
  setup() {
    const models = ref([])
    const metrics = ref([])
    const bestMetrics = ref(null)
    const products = ref([])
    const regions = ref([])
    const trainingLoading = ref(false)
    const evaluatingLoading = ref(false)

    const modelForm = ref({
      model_name: 'xgboost',
      product_id: null,
      region_id: null
    })

    const loadModels = async () => {
      try {
        models.value = await api.getModels()
      } catch (error) {
        console.error('Load models error:', error)
      }
    }

    const loadProducts = async () => {
      try {
        products.value = await api.getProducts()
        if (products.value.length > 0) {
          modelForm.value.product_id = products.value[0].id
        }
      } catch (error) {
        console.error('Load products error:', error)
      }
    }

    const loadRegions = async () => {
      try {
        regions.value = await api.getRegions()
        if (regions.value.length > 0) {
          modelForm.value.region_id = regions.value[0].id
        }
      } catch (error) {
        console.error('Load regions error:', error)
      }
    }

    const loadMetrics = async () => {
      try {
        const response = await api.getModelMetrics()
        metrics.value = response || []
      } catch (error) {
        console.error('Load metrics error:', error)
      }
    }

    const loadBestMetrics = async () => {
      try {
        const response = await api.getBestModelMetrics()
        bestMetrics.value = response
      } catch (error) {
        console.error('Load best metrics error:', error)
      }
    }

    const trainModel = async () => {
      if (!modelForm.value.product_id || !modelForm.value.region_id) {
        ElMessage.warning('Please select product and region')
        return
      }

      trainingLoading.value = true
      try {
        // In a real app, this would call the backend training endpoint
        ElMessage.success('Model training started')
        await loadMetrics()
        await loadBestMetrics()
      } catch (error) {
        console.error('Train model error:', error)
        ElMessage.error('Model training failed')
      } finally {
        trainingLoading.value = false
      }
    }

    const evaluateModel = async () => {
      if (!modelForm.value.product_id || !modelForm.value.region_id) {
        ElMessage.warning('Please select product and region')
        return
      }

      evaluatingLoading.value = true
      try {
        ElMessage.success('Model evaluation completed')
        await loadMetrics()
        await loadBestMetrics()
      } catch (error) {
        console.error('Evaluate model error:', error)
        ElMessage.error('Model evaluation failed')
      } finally {
        evaluatingLoading.value = false
      }
    }

    onMounted(async () => {
      await loadModels()
      await loadProducts()
      await loadRegions()
      await loadMetrics()
      await loadBestMetrics()
    })

    return {
      models,
      metrics,
      bestMetrics,
      products,
      regions,
      modelForm,
      trainingLoading,
      evaluatingLoading,
      trainModel,
      evaluateModel
    }
  }
}
</script>

<style scoped>
.models {
  padding: 20px;
}

.model-card {
  padding: 20px;
  border-radius: 8px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s;
  margin-bottom: 20px;
}

.model-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
}

.model-name {
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 8px;
}

.model-desc {
  font-size: 12px;
  opacity: 0.9;
}

.metric-card {
  padding: 20px;
  border-radius: 8px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  text-align: center;
  margin-bottom: 20px;
}

.metric-card.success {
  background: linear-gradient(135deg, #67c23a 0%, #85ce61 100%);
}

.metric-label {
  font-size: 12px;
  opacity: 0.9;
  margin-bottom: 10px;
}

.metric-value {
  font-size: 24px;
  font-weight: bold;
}
</style>

