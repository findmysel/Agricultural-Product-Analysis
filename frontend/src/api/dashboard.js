import api from './index'

export const dashboardAPI = {
  // Get statistics
  getStatistics: () => api.get('/api/dashboard/statistics'),
  
  // Get price trend
  getPriceTrend: (params) => api.get('/api/dashboard/price-trend', { params }),
  
  // Get region comparison
  getRegionComparison: (params) => api.get('/api/dashboard/region-comparison', { params }),
  
  // Get recent predictions
  getRecentPredictions: (params) => api.get('/api/dashboard/recent-predictions', { params }),
  
  // Get model performance
  getModelPerformance: () => api.get('/api/dashboard/model-performance'),
  
  // Get system status
  getSystemStatus: () => api.get('/api/dashboard/system-status')
}

export const dataAPI = {
  // Products
  getProducts: (params) => api.get('/api/data/products', { params }),
  createProduct: (data) => api.post('/api/data/products', data),
  updateProduct: (id, data) => api.put(`/api/data/products/${id}`, data),
  deleteProduct: (id) => api.delete(`/api/data/products/${id}`),
  
  // Regions
  getRegions: (params) => api.get('/api/data/regions', { params }),
  createRegion: (data) => api.post('/api/data/regions', data),
  updateRegion: (id, data) => api.put(`/api/data/regions/${id}`, data),
  deleteRegion: (id) => api.delete(`/api/data/regions/${id}`),
  
  // Prices
  getPrices: (params) => api.get('/api/data/prices', { params }),
  createPrice: (data) => api.post('/api/data/prices', data),
  
  // Collect data
  collectData: (data) => api.post('/api/data/collect', data)
}

export const modelAPI = {
  // List models
  listModels: () => api.get('/api/model/models'),
  
  // Train model
  trainModel: (data) => api.post('/api/model/train', data),
  
  // Evaluate model
  evaluateModel: (modelId) => api.get(`/api/model/evaluate/${modelId}`),
  
  // Get model metrics
  getMetrics: (modelId) => api.get(`/api/model/metrics/${modelId}`),
  
  // Delete model
  deleteModel: (modelId) => api.delete(`/api/model/models/${modelId}`)
}

export const predictionAPI = {
  // Make prediction
  makePrediction: (data) => api.post('/api/prediction/predict', data),
  
  // Get predictions
  getPredictions: (params) => api.get('/api/prediction/predictions', { params }),
  
  // Compare predictions
  comparePredictions: (params) => api.get('/api/prediction/compare', { params }),
  
  // Batch predict
  batchPredict: (data) => api.post('/api/prediction/batch', data)
}

export const analysisAPI = {
  // Get statistics
  getStatistics: (params) => api.get('/api/analysis/statistics', { params }),
  
  // Get trend
  getTrend: (params) => api.get('/api/analysis/trend', { params }),
  
  // Compare regions
  compareRegions: (params) => api.get('/api/analysis/compare-regions', { params }),
  
  // Export data
  exportData: (params) => api.get('/api/analysis/export', { params, responseType: 'blob' })
}

