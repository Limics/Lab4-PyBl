import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/main/',
      name: 'home',
      component: () => import('~/main/views/Home.vue')
    },
    { //1-1
      path: '/main/views/binary/statistics',
      name: 'binary-statistics',
      component: () => import('~/main/views/binary/statistics.vue')
    },
    { //1-2
      path: '/main/views/binary/analyze',
      name: 'binary-analyze',
      component: () => import('~/main/views/binary/analyze.vue')
    },
    { //1-3
      path: '/main/views/binary/recommended',
      name: 'binary-recommended',
      component: () => import('~/main/views/binary/recommended.vue')
    },
    {
      path: '/main/:props+',
      name: 'not-found',
      component: () => import('~/main/views/404.vue')
    },
  ]
})

export default router
