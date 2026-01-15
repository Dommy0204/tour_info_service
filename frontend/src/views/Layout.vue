<template>
  <div class="layout">
    <header class="navbar">
      <div class="navbar-container">
        <div class="logo">
            <span class="logo-icon">✈️</span>
            <span class="logo-text">旅游资讯服务</span>
        </div>
        <nav class="nav-links">
        <router-link to="/">首页</router-link>
            <router-link to="/news">资讯</router-link>
            <router-link to="/routes">线路</router-link>
            <router-link to="/services">服务</router-link>
            <router-link to="/forum">论坛</router-link>
            <router-link v-if="isAdmin" to="/admin">后台</router-link>
      </nav>
        <div class="user-menu">
            <template v-if="user">
      <div class="user-info">
                    <span class="username">{{ user.username }}</span>
                    <span class="role-badge" :class="roleClass">{{ roleLabel }}</span>
                    <div class="dropdown">
                        <router-link v-if="user.role === 'user' && !user.is_applicant" to="#" @click.prevent="requestMembership">申请会员</router-link>
                        <span v-if="user.role === 'user' && user.is_applicant" class="status-pending">审核中</span>
                        <router-link to="/messages">我的留言</router-link>
                        <router-link v-if="user.role === 'company'" to="/company-profile">企业信息</router-link>
                        <a @click="logout" class="logout-btn">退出登录</a>
                    </div>
                </div>
            </template>
            <template v-else>
                <router-link to="/login" class="btn btn-primary login-btn">登录 / 注册</router-link>
            </template>
        </div>
      </div>
    </header>
    <main class="content-wrapper">
      <div class="content-container">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </div>
    </main>
    <footer class="footer">
        <p>© 2026 旅游资讯服务系统 | Designed for Desktop</p>
    </footer>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'
import axios from 'axios'

const authStore = useAuthStore()
const router = useRouter()
const user = computed(() => authStore.user)
const isAdmin = computed(() => user.value && (user.value.role === 'admin' || user.value.role === 'superuser'))

const roleLabel = computed(() => {
    if (!user.value) return ''
    const map = { user: '用户', member: '会员', company: '企业', admin: '管理员', superuser: '超管' }
    return map[user.value.role] || user.value.role
})

const roleClass = computed(() => {
    if (!user.value) return ''
    return `role-${user.value.role}`
})

const API_URL = 'http://localhost:8000/api/v1'

const logout = () => {
  authStore.logout()
  router.push('/login')
}

const requestMembership = async () => {
    if(!confirm('确定申请成为会员?')) return
    try {
        await axios.post(`${API_URL}/users/request-membership`, {}, { 
            headers: { Authorization: `Bearer ${authStore.token}` } 
        })
        alert('申请已提交，请等待管理员审核。')
        await authStore.fetchUser() 
    } catch (e) {
        alert('申请失败: ' + (e.response?.data?.detail || e.message))
    }
}
</script>

<style scoped>
.layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f0f2f5;
}

.navbar {
  background-color: #001529;
  box-shadow: 0 2px 8px rgba(0,0,0,0.15);
  color: white;
  position: sticky;
  top: 0;
  z-index: 1000;
  height: 64px;
}

.navbar-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 100%;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 20px;
  font-weight: 600;
  color: #fff;
}
.logo-icon { font-size: 24px; }

.nav-links {
  display: flex;
  gap: 30px;
}

.nav-links a {
  color: rgba(255, 255, 255, 0.65);
  font-size: 16px;
  transition: color 0.3s;
  padding: 0 5px;
  line-height: 64px;
  display: inline-block;
}

.nav-links a:hover, .nav-links a.router-link-active {
  color: #fff;
  border-bottom: 2px solid #1890ff;
}

.user-menu {
    position: relative;
    cursor: pointer;
}

.user-info {
  display: flex;
  align-items: center;
    gap: 10px;
    padding: 5px 10px;
    border-radius: 4px;
    transition: background 0.3s;
}
.user-info:hover {
    background: rgba(255,255,255,0.1);
}
.user-info:hover .dropdown {
    display: block;
}

.username { font-weight: 500; }

.role-badge {
    font-size: 12px;
    padding: 2px 6px;
    border-radius: 4px;
    background: rgba(255,255,255,0.2);
}
.role-member { background: #faad14; color: #000; }
.role-admin, .role-superuser { background: #f5222d; color: #fff; }

.dropdown {
    display: none;
    position: absolute;
    top: 100%;
    right: 0;
    background: white;
    box-shadow: 0 2px 8px rgba(0,0,0,0.15);
    border-radius: 4px;
    min-width: 150px;
    padding: 5px 0;
    z-index: 1001;
}

.dropdown a {
    display: block;
    padding: 10px 20px;
    color: #333;
    transition: background 0.3s;
    font-size: 14px;
}

.dropdown a:hover {
    background: #e6f7ff;
    color: #1890ff;
}

.logout-btn {
    border-top: 1px solid #f0f0f0;
    color: #f5222d !important;
}

.login-btn {
    color: white !important;
    text-decoration: none;
    padding: 8px 20px;
    border-radius: 4px;
}

.content-wrapper {
  flex: 1;
  padding: 24px;
}

.content-container {
    max-width: 1200px;
    margin: 0 auto;
}

.footer {
    text-align: center;
    padding: 24px;
    color: #999;
    background: #001529;
}

/* Transitions */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
