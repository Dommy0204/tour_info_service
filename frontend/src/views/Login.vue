<template>
  <div class="login-page">
    <div class="login-bg"></div>
    <div class="login-card fade-in">
      <div class="login-header">
        <h2>{{ isLogin ? '欢迎登录' : '注册账号' }}</h2>
        <p>{{ isLogin ? '登录后开始您的旅程' : '加入我们，探索世界' }}</p>
      </div>
      
      <div class="role-selector">
        <button v-for="r in roles" :key="r.key" 
                :class="['role-btn', { active: role === r.key }]" 
                @click="role = r.key">
            {{ r.label }}
        </button>
      </div>

      <form @submit.prevent="handleSubmit" class="login-form">
        <div class="form-item">
          <input v-model="form.username" required placeholder="用户名" class="input-field" />
        </div>
        
        <div class="form-item">
          <input type="password" v-model="form.password" required placeholder="密码" class="input-field" />
        </div>

        <template v-if="!isLogin">
            <div class="form-item">
                <input type="email" v-model="form.email" placeholder="邮箱 (可选)" class="input-field" />
            </div>
            <div class="form-item">
                <input type="tel" v-model="form.phone_number" placeholder="手机号 (可选)" class="input-field" />
            </div>
            <div class="form-item captcha-group">
                <input v-model="form.captcha_answer" required placeholder="验证码" class="input-field" />
                <div class="captcha-box" @click="refreshCaptcha">
                    <img v-if="captchaImage" :src="'data:image/png;base64,' + captchaImage" alt="验证码" />
                    <span v-else>获取验证码</span>
                </div>
            </div>
        </template>

        <button type="submit" class="btn btn-primary btn-large submit-btn">
            {{ isLogin ? '立即登录' : '立即注册' }}
        </button>
        
        <div class="form-footer">
            <a @click.prevent="toggleMode" href="#">
                {{ isLogin ? '还没有账号？点击注册' : '已有账号？点击登录' }}
            </a>
        </div>
        
        <div v-if="error" class="error-msg">{{ error }}</div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

const isLogin = ref(true)
const role = ref('user')
const roles = [
    { key: 'user', label: '普通用户' },
    { key: 'company', label: '企业用户' },
    { key: 'admin', label: '管理员' }
]

const form = ref({
  username: '',
  password: '',
  email: '',
  phone_number: '',
  captcha_answer: '',
  captcha_token: ''
})
const captchaImage = ref('')
const error = ref('')

const refreshCaptcha = async () => {
    const data = await authStore.getCaptcha()
    if (data) {
        captchaImage.value = data.image_base64
        form.value.captcha_token = data.captcha_token
    }
}

const toggleMode = async () => {
    isLogin.value = !isLogin.value
    error.value = ''
    if (!isLogin.value) {
        await refreshCaptcha()
    }
}

const handleSubmit = async () => {
  error.value = ''
  try {
    if (isLogin.value) {
        await authStore.login(form.value.username, form.value.password)
        router.push('/')
    } else {
        await authStore.register(form.value)
        alert('注册成功，请登录')
        toggleMode()
    }
  } catch (err) {
    error.value = err.response?.data?.detail || '操作失败'
  }
}
</script>

<style scoped>
.login-page {
  position: relative;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  overflow: hidden;
  background: #f0f2f5;
}

.login-bg {
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background-image: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    opacity: 0.8;
    z-index: 0;
}

.login-card {
  position: relative;
  z-index: 1;
  background: white;
  padding: 40px;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
  width: 420px;
  max-width: 90%;
}

.login-header {
    text-align: center;
    margin-bottom: 30px;
}
.login-header h2 { font-size: 28px; color: #333; margin-bottom: 10px; }
.login-header p { color: #999; }

.role-selector {
  display: flex;
    background: #f5f5f5;
    padding: 4px;
    border-radius: 8px;
    margin-bottom: 24px;
}
.role-btn {
  flex: 1;
    padding: 8px;
  border: none;
    background: transparent;
  cursor: pointer;
    border-radius: 6px;
    color: #666;
    transition: all 0.3s;
}
.role-btn.active {
    background: white;
  color: #1890ff;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    font-weight: 500;
}

.form-item { margin-bottom: 20px; }
.input-field { 
    height: 40px; 
    font-size: 14px; 
    border: 1px solid #d9d9d9;
    background: #fff;
}
.input-field:hover { border-color: #40a9ff; }
.input-field:focus { border-color: #40a9ff; box-shadow: 0 0 0 2px rgba(24,144,255,0.2); }

.captcha-group { display: flex; gap: 12px; }
.captcha-box {
    width: 120px;
    height: 40px;
    border: 1px solid #d9d9d9;
  border-radius: 4px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    background: #fafafa;
    overflow: hidden;
}
.captcha-box img { width: 100%; height: 100%; object-fit: cover; }
.captcha-box span { font-size: 12px; color: #999; }

.submit-btn { width: 100%; margin-top: 10px; font-size: 16px; font-weight: 500; }

.form-footer {
    text-align: center;
    margin-top: 20px;
}
.form-footer a { color: #1890ff; font-size: 14px; }

.error-msg {
    color: #ff4d4f;
  text-align: center;
    margin-top: 15px;
    font-size: 13px;
    background: #fff1f0;
    padding: 8px;
    border-radius: 4px;
}
</style>
