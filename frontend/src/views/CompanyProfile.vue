<template>
  <div class="container fade-in" style="max-width: 700px;">
    <div class="page-header">
      <h2>企业信息管理</h2>
    </div>
    
    <div v-if="loading" class="text-center p-4">加载中...</div>
    
    <div v-else class="card p-4">
        <div class="form-group">
            <label>企业名称</label>
            <input v-model="form.name" class="input-field" placeholder="请输入企业名称" />
        </div>
        <div class="form-group">
            <label>联系方式</label>
            <input v-model="form.contact_info" class="input-field" placeholder="请输入联系方式" />
        </div>
        <div class="form-group">
            <label>企业描述</label>
            <textarea v-model="form.description" class="input-area" placeholder="请输入企业描述"></textarea>
        </div>
        
        <div class="mt-4">
            <button @click="save" class="btn btn-primary btn-large" style="width: 100%">保存信息</button>
        </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const loading = ref(true)
const form = ref({
    name: '',
    contact_info: '',
    description: ''
})
const exists = ref(false)

const API_URL = 'http://localhost:8000/api/v1'

const fetchCompany = async () => {
    try {
        const res = await axios.get(`${API_URL}/services/companies/me`, {
            headers: { Authorization: `Bearer ${authStore.token}` }
        })
        if (res.data) {
            form.value = res.data
            exists.value = true
        }
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

const save = async () => {
    try {
        const headers = { Authorization: `Bearer ${authStore.token}` }
        if (exists.value) {
            await axios.put(`${API_URL}/services/companies/me`, form.value, { headers })
        } else {
            await axios.post(`${API_URL}/services/companies/me`, form.value, { headers })
            exists.value = true
        }
        alert('保存成功')
    } catch (e) {
        alert('保存失败: ' + (e.response?.data?.detail || e.message))
    }
}

onMounted(fetchCompany)
</script>

<style scoped>
.p-4 { padding: 32px; }
.mt-4 { margin-top: 24px; }
.text-center { text-align: center; color: #999; }
.form-group { margin-bottom: 20px; }
.form-group label { display: block; margin-bottom: 8px; font-weight: 500; color: #333; }
.input-area { height: 150px; }
</style>
