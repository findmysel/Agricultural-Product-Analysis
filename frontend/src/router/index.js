import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('../views/Dashboard/Dashboard.vue')
  },
  {
    path: '/data',
    name: 'DataManagement',
    component: () => import('../views/DataManagement/DataManagement.vue')
  },
  {
    path: '/prediction',
    name: 'Prediction',
    component: () => import('../views/Prediction/Prediction.vue')
  },
  {
    path: '/analysis',
    name: 'Analysis',
    component: () => import('../views/Analysis/Analysis.vue')
  },
  {
    path: '/models',
    name: 'Models',
    component: () => import('../views/Models/Models.vue')
  },
  {
    path: '/settings',
    name: 'Settings',
    component: () => import('../views/Settings/Settings.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router

