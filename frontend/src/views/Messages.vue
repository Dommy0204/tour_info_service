<template>
  <div class="container fade-in" style="max-width: 800px;">
    <div class="page-header">
      <h2>我的留言</h2>
    </div>
    
    <div class="card mb-4">
        <div class="p-4">
            <h3 class="mb-3">我要留言</h3>
            <textarea v-model="newMessage" placeholder="如果您有任何问题或建议，欢迎留言..." class="input-area"></textarea>
            <div class="text-right mt-3">
                <button @click="postMessage" class="btn btn-primary" :disabled="!newMessage">提交留言</button>
            </div>
        </div>
    </div>

    <div class="message-list">
        <h3 class="mb-3">留言记录</h3>
        <div v-for="msg in messages" :key="msg.id" class="card message-card">
            <div class="msg-body">
                <div class="msg-header">
                    <span class="user-label">我</span>
                    <span class="date">{{ formatDate(msg.created_at) }}</span>
                </div>
                <p class="msg-content">{{ msg.content }}</p>
            </div>
            
            <div v-if="msg.reply_content" class="msg-reply">
                <div class="msg-header">
                    <span class="admin-label">管理员回复</span>
                    <span class="date" v-if="msg.reply_at">{{ formatDate(msg.reply_at) }}</span>
                </div>
                <p class="reply-content">{{ msg.reply_content }}</p>
            </div>
        </div>
        
        <div v-if="messages.length === 0" class="empty-state">暂无留言记录</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const messages = ref([])
const newMessage = ref('')
const API_URL = 'http://localhost:8000/api/v1'

const formatDate = (dateStr) => {
    return new Date(dateStr).toLocaleString()
}

const fetchMessages = async () => {
    try {
        const res = await axios.get(`${API_URL}/services/messages`, {
            headers: { Authorization: `Bearer ${authStore.token}` }
        })
        messages.value = res.data
    } catch (e) {
        console.error(e)
    }
}

const postMessage = async () => {
    if (!newMessage.value) return
    try {
        await axios.post(`${API_URL}/services/messages`, { content: newMessage.value }, {
            headers: { Authorization: `Bearer ${authStore.token}` }
        })
        newMessage.value = ''
        fetchMessages()
        alert('留言成功')
    } catch (e) {
        alert('留言失败: ' + (e.response?.data?.detail || e.message))
    }
}

onMounted(fetchMessages)
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
.mb-4 { margin-bottom: 24px; }
.p-4 { padding: 24px; }
.mt-3 { margin-top: 16px; }
.text-right { text-align: right; }
.input-area { height: 120px; }

.message-card { padding: 0; overflow: hidden; margin-bottom: 20px; }
.msg-body { padding: 20px; }
.msg-header { display: flex; justify-content: space-between; margin-bottom: 8px; }
.user-label { font-weight: bold; color: #333; }
.date { font-size: 12px; color: #999; }
.msg-content { color: #666; font-size: 15px; }

.msg-reply { background: #f9f9f9; padding: 20px; border-top: 1px solid #eee; }
.admin-label { font-weight: bold; color: #1890ff; }
.reply-content { color: #333; }

.empty-state { text-align: center; color: #999; padding: 40px; background: white; border-radius: 8px; }
</style>
