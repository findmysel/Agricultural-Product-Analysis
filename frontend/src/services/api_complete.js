import axios from 'axios'

const API_BASE_URL = 'http://localhost:5000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Health & System
export const checkHealth = async () => {
  try {
    const response = await api.get('/health')
    return response.data
  } catch (error) {
    console.error('Health check failed:', error)
    return { status: 'offline' }
  }
}

export const getSystemStatus = async () => {
  try {
    const response = await api.get('/system-status')
    return response.data
  } catch (error) {
    console.error('System status failed:', error)
    return { status: 'offline' }
  }
}

// Statistics (Dashboard)
export const getStatistics = async () => {
  try {
    const response = await api.get('/statistics')
    return response.data
  } catch (error) {
    console.error('Statistics failed:', error)
    return { dataCount: 0, productCount: 0, regionCount: 0, modelCount: 0 }
  }
}

// Products (DataManagement)
export const getProducts = async () => {
  try {
    const response = await api.get('/products')
    return response.data || []
  } catch (error) {
    console.error('Get products failed:', error)
    return []
  }
}

export const addProduct = async (product) => {
  try {
    const response = await api.post('/products', product)
    return response.data
  } catch (error) {
    console.error('Add product failed:', error)
    return { error: 'Failed to add product' }
  }
}

export const deleteProduct = async (productId) => {
  try {
    const response = await api.delete(`/products/${productId}`)
    return response.data
  } catch (error) {
    console.error('Delete product failed:', error)
    return { error: 'Failed to delete product' }
  }
}

export const updateProduct = async (productId, product) => {
  try {
    const response = await api.put(`/products/${productId}`, product)
    return response.data
  } catch (error) {
    console.error('Update product failed:', error)
    return { error: 'Failed to update product' }
  }
}

// Regions (DataManagement)
export const getRegions = async () => {
  try {
    const response = await api.get('/regions')
    return response.data || []
  } catch (error) {
    console.error('Get regions failed:', error)
    return []
  }
}

export const addRegion = async (region) => {
  try {
    const response = await api.post('/regions', region)
    return response.data
  } catch (error) {
    console.error('Add region failed:', error)
    return { error: 'Failed to add region' }
  }
}

export const deleteRegion = async (regionId) => {
  try {
    const response = await api.delete(`/regions/${regionId}`)
    return response.data
  } catch (error) {
    console.error('Delete region failed:', error)
    return { error: 'Failed to delete region' }
  }
}

// Models (Models page)
export const getModels = async () => {
  try {
    const response = await api.get('/models')
    return response.data || []
  } catch (error) {
    console.error('Get models failed:', error)
    return []
  }
}

export const getModelMetrics = async () => {
  try {
    const response = await api.get('/model/metrics')
    return response.data || []
  } catch (error) {
    console.error('Get model metrics failed:', error)
    return []
  }
}

export const getBestModelMetrics = async () => {
  try {
    const response = await api.get('/model/metrics/best')
    return response.data
  } catch (error) {
    console.error('Get best model metrics failed:', error)
    return { model_name: 'N/A', mape: 0, r2: 0 }
  }
}

// Analytics (Analysis page)
export const getPriceTrend = async (productId, regionId) => {
  try {
    const response = await api.get('/price-trend', {
      params: { product_id: productId, region_id: regionId }
    })
    return response.data || []
  } catch (error) {
    console.error('Get price trend failed:', error)
    return []
  }
}

export const getPriceStatistics = async (productId, regionId) => {
  try {
    const response = await api.get('/price-statistics', {
      params: { product_id: productId, region_id: regionId }
    })
    return response.data
  } catch (error) {
    console.error('Get price statistics failed:', error)
    return { mean: 0, min: 0, max: 0 }
  }
}

export const getRegionComparison = async (productId) => {
  try {
    const response = await api.get('/region-comparison', {
      params: { product_id: productId }
    })
    return response.data || []
  } catch (error) {
    console.error('Get region comparison failed:', error)
    return []
  }
}

export const getVolatility = async (productId, regionId) => {
  try {
    const response = await api.get('/volatility', {
      params: { product_id: productId, region_id: regionId }
    })
    return response.data
  } catch (error) {
    console.error('Get volatility failed:', error)
    return { volatility: 0 }
  }
}

export const getPrices = async (productId, regionId) => {
  try {
    const response = await api.get('/data/prices', {
      params: { product_id: productId, region_id: regionId }
    })
    return response.data || []
  } catch (error) {
    console.error('Get prices failed:', error)
    return []
  }
}

// Data Collection
export const collectData = async (productId, regionId) => {
  try {
    const response = await api.post('/collect-data', {
      product_id: productId,
      region_id: regionId
    })
    return response.data
  } catch (error) {
    console.error('Collect data failed:', error)
    return { error: 'Failed to collect data' }
  }
}

// Prediction (Prediction page)
export const makePrediction = async (productId, regionId, modelName, daysAhead) => {
  try {
    const response = await api.post('/prediction/predict', {
      product_id: productId,
      region_id: regionId,
      model_name: modelName,
      days_ahead: daysAhead
    })
    return response.data
  } catch (error) {
    console.error('Make prediction failed:', error)
    return { predictions: [], error: 'Failed to make prediction' }
  }
}

export const getPredictions = async () => {
  try {
    const response = await api.get('/prediction/predictions')
    return response.data || []
  } catch (error) {
    console.error('Get predictions failed:', error)
    return []
  }
}

export const deletePrediction = async (predictionId) => {
  try {
    const response = await api.delete(`/prediction/${predictionId}`)
    return response.data
  } catch (error) {
    console.error('Delete prediction failed:', error)
    return { error: 'Failed to delete prediction' }
  }
}

// Export default object
export default {
  checkHealth,
  getSystemStatus,
  getStatistics,
  getProducts,
  addProduct,
  deleteProduct,
  updateProduct,
  getRegions,
  addRegion,
  deleteRegion,
  getModels,
  getModelMetrics,
  getBestModelMetrics,
  getPriceTrend,
  getPriceStatistics,
  getRegionComparison,
  getVolatility,
  getPrices,
  collectData,
  makePrediction,
  getPredictions,
  deletePrediction
}
