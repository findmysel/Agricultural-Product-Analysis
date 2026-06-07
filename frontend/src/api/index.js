import axios from 'axios'

const API_BASE_URL = 'http://localhost:5000/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000
})

// Data APIs
export const dataAPI = {
  // Products
  getProducts: () => api.get('/data/products'),
  getProduct: (id) => api.get(`/data/products/${id}`),
  createProduct: (data) => api.post('/data/products', data),
  updateProduct: (id, data) => api.put(`/data/products/${id}`, data),
  deleteProduct: (id) => api.delete(`/data/products/${id}`),

  // Regions
  getRegions: () => api.get('/data/regions'),
  getRegion: (id) => api.get(`/data/regions/${id}`),
  createRegion: (data) => api.post('/data/regions', data),
  updateRegion: (id, data) => api.put(`/data/regions/${id}`, data),
  deleteRegion: (id) => api.delete(`/data/regions/${id}`),

  // Prices
  getPrices: (params) => api.get('/data/prices', { params }),
  createPrice: (data) => api.post('/data/prices', data),

  // Weather
  getWeather: (params) => api.get('/data/weather', { params }),

  // Data Collection
  collectData: () => api.post('/data/collect'),
  collectProductData: (productId) => api.post(`/data/collect/product`, { product_id: productId }),
  collectRegionData: (regionId) => api.post(`/data/collect/region`, { region_id: regionId }),

  // Data Export
  exportPrices: (params) => api.get('/data/export/prices', { params }),
  exportWeather: (params) => api.get('/data/export/weather', { params })
}

// Model APIs
export const modelAPI = {
  trainModel: (data) => api.post('/model/train', data),
  evaluateModel: (data) => api.post('/model/evaluate', data),
  getMetrics: (params) => api.get('/model/metrics', { params }),
  getBestMetrics: () => api.get('/model/metrics/best'),
  listModels: () => api.get('/model/models'),
  getModelInfo: (modelKey) => api.get(`/model/models/${modelKey}`),
  deleteModel: (modelKey) => api.delete(`/model/models/${modelKey}`)
}

// Prediction APIs
export const predictionAPI = {
  makePrediction: (data) => api.post('/prediction/predict', data),
  getPredictions: (params) => api.get('/prediction/predictions', { params }),
  getLatestPredictions: (params) => api.get('/prediction/predictions/latest', { params }),
  comparePredictions: (params) => api.get('/prediction/compare', { params }),
  getPredictionAccuracy: (params) => api.get('/prediction/accuracy', { params })
}

// Dashboard APIs
export const dashboardAPI = {
  getStatistics: (params) => api.get('/dashboard/statistics', { params }),
  getPriceTrend: (params) => api.get('/dashboard/price-trend', { params }),
  getRegionComparison: (params) => api.get('/dashboard/region-comparison', { params }),
  getRecentPredictions: (params) => api.get('/dashboard/recent-predictions', { params }),
  getModelPerformance: (params) => api.get('/dashboard/model-performance', { params }),
  getSystemStatus: () => api.get('/dashboard/system-status'),
  getPriceStatistics: (params) => api.get('/dashboard/price-statistics', { params }),
  getProductComparison: (params) => api.get('/dashboard/product-comparison', { params }),
  getVolatilityAnalysis: (params) => api.get('/dashboard/volatility-analysis', { params })
}

// System APIs
export const systemAPI = {
  healthCheck: () => api.get('/health'),
  getSystemInfo: () => api.get('/info'),
  getSystemStatus: () => api.get('/status')
}

export default api

