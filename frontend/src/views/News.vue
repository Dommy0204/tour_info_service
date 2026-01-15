<template>
  <div class="container fade-in">
    <div class="page-header">
      <h2>旅游资讯</h2>
    </div>

    <div v-if="loading" class="loading-state">
        <div class="skeleton-list">
            <div v-for="n in 3" :key="n" class="skeleton-item"></div>
        </div>
    </div>

    <div v-else class="news-list">
      <div v-for="item in news" :key="item.id" class="card news-card">
         <div class="news-content">
            <h3 class="news-title">{{ item.title }}</h3>
            <p class="news-meta">📅 {{ formatDate(item.published_at) }}</p>
            <p class="news-desc">{{ item.content }}</p>
            <button class="btn btn-default btn-sm mt-2" @click="$router.push(`/detail/news/${item.id}`)">阅读全文</button>
         </div>
      </div>
    </div>
    
    <div v-if="!loading && news.length === 0" class="empty-state">暂无新闻</div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const news = ref([])
const loading = ref(true)
const API_URL = 'http://localhost:8000/api/v1'

const formatDate = (dateStr) => {
    return new Date(dateStr).toLocaleDateString()
}

const fetchNews = async () => {
    try {
        const res = await axios.get(`${API_URL}/services/news`)
        news.value = res.data
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

onMounted(fetchNews)
</script>

<style scoped>
.news-list {
    display: flex;
    flex-direction: column;
    gap: 20px;
    max-width: 900px;
    margin: 0 auto;
}

.news-card {
    display: flex;
    flex-direction: column;
    overflow: hidden;
    background: white;
    transition: box-shadow 0.3s;
}

.news-card:hover {
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

.news-content {
    padding: 24px;
    flex: 1;
    display: flex;
    flex-direction: column;
}

.news-title {
    font-size: 20px;
    margin-bottom: 8px;
    line-height: 1.4;
    color: #333;
    font-weight: 600;
}

.news-meta {
    font-size: 13px;
    color: #999;
    margin-bottom: 16px;
    padding-bottom: 16px;
    border-bottom: 1px solid #f0f0f0;
}

.news-desc {
    font-size: 15px;
    color: #555;
    line-height: 1.8;
    white-space: pre-wrap;
}

.loading-state { padding: 20px 0; max-width: 900px; margin: 0 auto; }
.skeleton-item { height: 120px; background: #eee; margin-bottom: 20px; border-radius: 8px; animation: pulse 1.5s infinite; }
.empty-state { text-align: center; color: #999; padding: 40px; }
@keyframes pulse { 0% { opacity: 0.6; } 50% { opacity: 1; } 100% { opacity: 0.6; } }
</style>
