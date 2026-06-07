<template>
  <div class="prediction">
    <el-card>
      <template #header>
        <span>🔮 价格预测</span>
      </template>

      <el-form :model="predictionForm" label-width="120px" style="margin-bottom: 20px">
        <el-row :gutter="20">
          <el-col :xs="24" :sm="12">
            <el-form-item label="农产品">
              <el-select v-model="predictionForm.product_id" placeholder="选择农产品" @change="onProductChange">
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
            <el-form-item label="地区">
              <el-select v-model="predictionForm.region_id" placeholder="选择地区" @change="onRegionChange">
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
        <el-row :gutter="20">
          <el-col :xs="24" :sm="12">
            <el-form-item label="预测模型">
              <el-select v-model="predictionForm.model_name" placeholder="选择模型">
                <el-option label="XGBoost" value="xgboost" />
                <el-option label="Random Forest" value="random_forest" />
                <el-option label="Ensemble" value="ensemble" />
                <el-option label="ARIMA" value="arima" />
                <el-option label="Prophet" value="prophet" />
                <el-option label="LSTM" value="lstm" />
                <el-option label="GRU" value="gru" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :xs="24" :sm="12">
            <el-form-item label="预测天数">
              <el-input-number v-model="predictionForm.days_ahead" :min="1" :max="90" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-button type="primary" @click="makePrediction" :loading="loading">开始预测</el-button>
      </el-form>

      <div v-if="predictions.length > 0">
        <h3>预测结果</h3>
        <el-table :data="predictions" stripe>
          <el-table-column prop="date" label="预测日期" width="150" />
          <el-table-column prop="predicted_price" label="预测价格" width="120" />
          <el-table-column prop="upper_bound" label="上界" width="100" />
          <el-table-column prop="lower_bound" label="下界" width="100" />
          <el-table-column prop="confidence" label="置信度" width="100" />
        </el-table>
        <div style="margin-top: 20px">
          <p><strong>基础价格:</strong> {{ predictionInfo.base_price }}</p>
          <p><strong>历史数据点:</strong> {{ predictionInfo.historical_data_points }}</p>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/services/api'

export default {
  name: 'Prediction',
  setup() {
    const predictionForm = ref({
      product_id: null,
      region_id: null,
      model_name: 'xgboost',
      days_ahead: 30
    })

    const predictions = ref([])
    const products = ref([])
    const regions = ref([])
    const loading = ref(false)
    const predictionInfo = ref({
      base_price: 0,
      historical_data_points: 0
    })

    onMounted(() => {
      loadProducts()
      loadRegions()
    })

    const loadProducts = async () => {
      try {
        products.value = await api.getProducts()
        if (products.value.length > 0) {
          predictionForm.value.product_id = products.value[0].id
        }
      } catch (error) {
        ElMessage.error('加载农产品失败')
      }
    }

    const loadRegions = async () => {
      try {
        regions.value = await api.getRegions()
        if (regions.value.length > 0) {
          predictionForm.value.region_id = regions.value[0].id
        }
      } catch (error) {
        ElMessage.error('加载地区失败')
      }
    }

    const onProductChange = () => {
      // Can add additional logic here
    }

    const onRegionChange = () => {
      // Can add additional logic here
    }

    const makePrediction = async () => {
      if (!predictionForm.value.product_id || !predictionForm.value.region_id) {
        ElMessage.warning('请选择农产品和地区')
        return
      }

      loading.value = true
      try {
        const response = await api.makePrediction(
          predictionForm.value.product_id,
          predictionForm.value.region_id,
          predictionForm.value.model_name,
          predictionForm.value.days_ahead
        )
        if (response) {
          predictions.value = response.predictions || []
          predictionInfo.value.base_price = response.base_price || 0
          predictionInfo.value.historical_data_points = response.historical_data_points || 0
          ElMessage.success('预测成功')
        }
      } catch (error) {
        ElMessage.error('预测失败')
      } finally {
        loading.value = false
      }
    }

    return {
      predictionForm,
      predictions,
      products,
      regions,
      loading,
      predictionInfo,
      makePrediction,
      onProductChange,
      onRegionChange
    }
  }
}
</script>

<style scoped>
.prediction {
  padding: 20px;
}
</style>

