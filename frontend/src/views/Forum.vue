<template>
  <div class="container fade-in">
    <div class="page-header header-with-action">
      <h2>旅游论坛</h2>
      <button v-if="canPost" @click="showPostForm = true" class="btn btn-primary">发布新帖</button>
      <span v-else-if="!user" class="hint">登录后参与讨论</span>
      <span v-else class="hint">仅会员可发帖，<a href="#" @click.prevent="$router.push('/')">申请会员</a></span>
    </div>

    <!-- Create Post Modal -->
    <div v-if="showPostForm" class="modal-overlay" @click.self="showPostForm = false">
      <div class="modal-card">
        <h3>发布新帖</h3>
        <input v-model="newPost.title" placeholder="标题" class="input-field mb-3" />
        <textarea v-model="newPost.content" placeholder="分享您的旅行见闻..." class="input-area mb-3"></textarea>
        <div class="modal-actions">
          <button @click="showPostForm = false" class="btn btn-default">取消</button>
          <button @click="createPost" class="btn btn-primary">发布</button>
        </div>
      </div>
    </div>

    <!-- Post List -->
    <div class="post-list">
      <div v-for="post in posts" :key="post.id" class="card post-card">
        <div class="post-main" @click="togglePost(post)">
            <div class="post-header">
                <h3>{{ post.title }}</h3>
                <span class="post-author">{{ post.author_name || '用户' + post.author_id }}</span>
            </div>
            <p class="post-preview">{{ post.content.substring(0, 100) }}...</p>
            <div class="post-meta">
                <span>🕒 {{ formatDate(post.created_at) }}</span>
                <span>💬 {{ post.comments ? post.comments.length : 0 }} 评论</span>
            </div>
        </div>
        
        <transition name="slide-fade">
        <div v-if="expandedPostId === post.id" class="post-detail">
            <p class="full-content">{{ post.content }}</p>
          
          <div class="comments-section">
                <h4>评论 ({{ post.comments.length }})</h4>
                <div class="comment-list">
                    <div v-for="comment in post.comments" :key="comment.id" class="comment-item">
                        <div class="comment-avatar">{{ (comment.author_name || 'U').charAt(0) }}</div>
                        <div class="comment-body">
                            <div class="comment-header">
                                <span class="comment-author">{{ comment.author_name || '用户'+comment.author_id }}</span>
                                <span class="comment-time">{{ formatDate(comment.created_at) }}</span>
                            </div>
              <p>{{ comment.content }}</p>
                        </div>
                    </div>
            </div>
            
                <div class="reply-box" v-if="user">
                    <textarea v-model="newComment" placeholder="写下您的评论..." class="input-area"></textarea>
                    <div class="text-right mt-2">
                        <button @click="submitComment(post.id)" class="btn btn-primary btn-sm">发表评论</button>
            </div>
          </div>
        </div>
            </div>
        </transition>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import axios from 'axios'

const authStore = useAuthStore()
const user = computed(() => authStore.user)
const canPost = computed(() => user.value && (user.value.role === 'member' || user.value.role === 'admin' || user.value.role === 'superuser'))

const posts = ref([])
const showPostForm = ref(false)
const newPost = ref({ title: '', content: '' })
const expandedPostId = ref(null)
const newComment = ref('')

const API_URL = 'http://localhost:8000/api/v1'

const formatDate = (dateStr) => {
    return new Date(dateStr).toLocaleString()
}

const fetchPosts = async () => {
    try {
        const response = await axios.get(`${API_URL}/forum/posts`)
        posts.value = response.data
    } catch (error) {
        console.error('Failed to fetch posts', error)
    }
}

const createPost = async () => {
    try {
        await axios.post(`${API_URL}/forum/posts`, newPost.value, {
            headers: { Authorization: `Bearer ${authStore.token}` }
        })
        showPostForm.value = false
        newPost.value = { title: '', content: '' }
        await fetchPosts()
    } catch (error) {
        alert('发布失败')
    }
}

const togglePost = (post) => {
    if (expandedPostId.value === post.id) {
        expandedPostId.value = null
    } else {
        expandedPostId.value = post.id
    }
}

const submitComment = async (postId) => {
    try {
        await axios.post(`${API_URL}/forum/posts/${postId}/comments`, { content: newComment.value }, {
            headers: { Authorization: `Bearer ${authStore.token}` }
        })
        newComment.value = ''
        await fetchPosts()
    } catch (error) {
        alert('回复失败')
    }
}

onMounted(() => {
    fetchPosts()
})
</script>

<style scoped>
.header-with-action { display: flex; justify-content: space-between; align-items: center; }
.hint { color: #999; font-size: 14px; }

.modal-overlay {
    position: fixed; top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0,0,0,0.5); z-index: 2000;
    display: flex; justify-content: center; align-items: center;
}
.modal-card {
    background: white; padding: 30px; border-radius: 8px; width: 600px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}
.modal-card h3 { margin-bottom: 20px; }
.modal-actions { display: flex; justify-content: flex-end; gap: 10px; }
.mb-3 { margin-bottom: 1rem; }

.post-list { display: flex; flex-direction: column; gap: 16px; }
.post-card { padding: 0; overflow: hidden; }
.post-main { padding: 20px; cursor: pointer; transition: background 0.2s; }
.post-main:hover { background: #fafafa; }

.post-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px; }
.post-header h3 { font-size: 18px; font-weight: 500; color: #333; }
.post-author { color: #1890ff; font-weight: 500; }
.post-preview { color: #666; font-size: 14px; margin-bottom: 10px; }
.post-meta { color: #999; font-size: 12px; display: flex; gap: 20px; }

.post-detail { border-top: 1px solid #f0f0f0; padding: 20px; background: #fafafa; }
.full-content { font-size: 15px; line-height: 1.8; color: #333; margin-bottom: 20px; white-space: pre-wrap; }

.comments-section h4 { font-size: 16px; margin-bottom: 15px; border-left: 4px solid #1890ff; padding-left: 10px; }
.comment-list { display: flex; flex-direction: column; gap: 15px; margin-bottom: 20px; }
.comment-item { display: flex; gap: 15px; }
.comment-avatar { 
    width: 40px; height: 40px; background: #e6f7ff; color: #1890ff; 
    border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; 
}
.comment-body { flex: 1; background: white; padding: 12px; border-radius: 8px; border: 1px solid #eee; }
.comment-header { display: flex; justify-content: space-between; margin-bottom: 5px; }
.comment-author { font-weight: 500; color: #333; }
.comment-time { font-size: 12px; color: #999; }

.reply-box { margin-top: 20px; }
.text-right { text-align: right; }

/* Animation */
.slide-fade-enter-active { transition: all 0.3s ease-out; }
.slide-fade-leave-active { transition: all 0.2s cubic-bezier(1, 0.5, 0.8, 1); }
.slide-fade-enter-from, .slide-fade-leave-to { transform: translateY(-10px); opacity: 0; }
</style>
