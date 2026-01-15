import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Layout from '../views/Layout.vue'
import Dashboard from '../views/Dashboard.vue'
import Routes from '../views/Routes.vue'
import Services from '../views/Services.vue'
import Forum from '../views/Forum.vue'
import Admin from '../views/Admin.vue'
import News from '../views/News.vue'
import Messages from '../views/Messages.vue'
import CompanyProfile from '../views/CompanyProfile.vue'
import Detail from '../views/Detail.vue'
import { useAuthStore } from '../stores/auth'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/login',
      name: 'login',
      component: Login
    },
    {
      path: '/',
      component: Layout,
      meta: { requiresAuth: false },
      children: [
        { path: '', name: 'dashboard', component: Dashboard },
        { path: 'routes', name: 'routes', component: Routes },
        { path: 'services', name: 'services', component: Services },
        { path: 'forum', name: 'forum', component: Forum },
        { path: 'news', name: 'news', component: News },
        { path: 'messages', name: 'messages', component: Messages, meta: { requiresAuth: true } },
        { path: 'company-profile', name: 'company-profile', component: CompanyProfile, meta: { requiresAuth: true } },
        { path: 'detail/:type/:id', name: 'detail', component: Detail },
        { path: 'admin', name: 'admin', component: Admin, meta: { requiresAdmin: true } },
      ]
    }
  ]
})

router.beforeEach((to, from, next) => {
    const authStore = useAuthStore()
    if (to.meta.requiresAuth && !authStore.isAuthenticated) {
        next('/login')
    } else {
        next()
    }
})

export default router
