import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '../pages/HomePage.vue'
import ReIdDemo from '../pages/ReIdDemo.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomePage
    },
    {
      path: '/demo',
      name: 'demo',
      component: ReIdDemo
    }
  ],
  scrollBehavior() {
    return { top: 0 }
  }
})

export default router
