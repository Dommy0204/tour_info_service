<template>
  <div class="container fade-in">
    <div v-if="loading" class="loading-state">
      <div class="skeleton-header"></div>
      <div class="skeleton-content"></div>
    </div>

    <div v-else-if="item" class="detail-page">
      <div class="page-header">
        <button class="back-btn" @click="$router.back()">← 返回</button>
        <h2>详情信息</h2>
      </div>

      <div class="detail-card">
        <!-- Image Section -->
        <div v-if="item.image_url" class="detail-img-wrapper">
          <img :src="item.image_url" :alt="title" class="detail-img">
        </div>

        <!-- Header Section -->
        <div class="detail-header">
          <div class="title-row">
            <h1>{{ title }}</h1>
            <span v-if="badge" class="badge badge-blue detail-badge">{{ badge }}</span>
          </div>
          
          <div class="meta-row">
            <span v-if="price" class="price-tag">¥{{ price }}</span>
            <span v-if="location" class="location-tag">📍 {{ location }}</span>
            <span v-if="date" class="date-tag">📅 {{ formatDate(date) }}</span>
            <span v-if="viewCount !== undefined" class="views-tag">👁️ {{ viewCount }} 浏览</span>
          </div>
        </div>

        <!-- Content Section -->
        <div class="detail-content">
          <div v-if="properties.length > 0" class="properties-list">
             <div v-for="prop in properties" :key="prop.label" class="prop-item">
                <span class="prop-label">{{ prop.label }}:</span>
                <span class="prop-value">{{ prop.value }}</span>
             </div>
          </div>

          <div class="content-body">
            <h3>介绍</h3>
            <p class="desc-text">{{ description }}</p>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="empty-state">
      <p>未找到相关信息</p>
      <button class="btn btn-primary" @click="$router.back()">返回上一页</button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const authStore = useAuthStore()
const type = route.params.type
const id = parseInt(route.params.id)

const item = ref(null)
const loading = ref(true)
const API_URL = 'http://localhost:8000/api/v1'

// Field Mapping based on type
const title = computed(() => item.value?.title || item.value?.name || '')
const description = computed(() => item.value?.description || item.value?.content || '')
const price = computed(() => item.value?.price)
const location = computed(() => item.value?.location || item.value?.address || item.value?.origin + (item.value?.destination ? ' -> ' + item.value.destination : ''))
const badge = computed(() => item.value?.level || item.value?.category || item.value?.language)
const date = computed(() => item.value?.published_at || item.value?.created_at || item.value?.departure_time)
const viewCount = computed(() => item.value?.view_count)

const properties = computed(() => {
    if (!item.value) return []
    const props = []
    if (type === 'flights') {
        props.push({ label: '航班号', value: item.value.flight_no })
        props.push({ label: '出发时间', value: new Date(item.value.departure_time).toLocaleString() })
        props.push({ label: '到达时间', value: new Date(item.value.arrival_time).toLocaleString() })
    }
    if (type === 'companies') {
        props.push({ label: '联系方式', value: item.value.contact_info })
    }
    return props
})

const formatDate = (dateStr) => {
    if (!dateStr) return ''
    return new Date(dateStr).toLocaleString()
}

const fetchData = async () => {
    loading.value = true
    try {
        const headers = { Authorization: `Bearer ${authStore.token}` }
        let res
        
        // Strategy: Use specific ID endpoint if available, otherwise fetch list and find
        if (type === 'routes') {
            res = await axios.get(`${API_URL}/services/routes/${id}`, { headers })
            item.value = res.data
        } else {
            // Fallback for types without GET /:id
            let endpoint = ''
            if (type === 'spots') endpoint = 'services/scenic_spots'
            else if (type === 'hotels') endpoint = 'services/hotels'
            else if (type === 'news') endpoint = 'services/news'
            else if (type === 'flights') endpoint = 'services/flights'
            else if (type === 'companies') endpoint = 'services/companies'
            else if (type === 'guides') endpoint = 'services/guides'

            if (endpoint) {
                res = await axios.get(`${API_URL}/${endpoint}`, { headers })
                // Client-side filtering
                item.value = res.data.find(i => i.id === id)
            }
        }
    } catch (e) {
        console.error('Failed to fetch detail', e)
    } finally {
        loading.value = false
    }
}

onMounted(fetchData)
</script>

<style scoped>
.container { max-width: 1000px; margin: 0 auto; padding: 20px; }
.page-header { display: flex; align-items: center; gap: 20px; margin-bottom: 24px; }
.back-btn { background: none; border: none; font-size: 16px; cursor: pointer; color: #666; }
.back-btn:hover { color: #1890ff; }

.detail-card { background: white; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }

.detail-img-wrapper { width: 100%; height: 400px; overflow: hidden; }
.detail-img { width: 100%; height: 100%; object-fit: cover; }

.detail-header { padding: 32px; border-bottom: 1px solid #f0f0f0; }
.title-row { display: flex; align-items: center; gap: 16px; margin-bottom: 16px; flex-wrap: wrap; }
.title-row h1 { margin: 0; font-size: 32px; color: #333; }
.detail-badge { font-size: 16px; padding: 4px 12px; height: auto; }

.meta-row { display: flex; gap: 24px; color: #666; font-size: 16px; flex-wrap: wrap; align-items: center; }
.price-tag { color: #f5222d; font-size: 28px; font-weight: bold; }
.location-tag, .date-tag, .views-tag { display: flex; align-items: center; }

.detail-content { padding: 32px; }
.content-body h3 { margin-bottom: 16px; font-size: 20px; border-left: 4px solid #1890ff; padding-left: 12px; }
.desc-text { font-size: 16px; line-height: 1.8; color: #444; white-space: pre-wrap; }

.properties-list { margin-bottom: 32px; background: #fafafa; padding: 20px; border-radius: 8px; }
.prop-item { margin-bottom: 10px; display: flex; gap: 10px; }
.prop-label { color: #999; font-weight: 500; min-width: 80px; }
.prop-value { color: #333; font-weight: 500; }

.loading-state { padding: 40px; }
.skeleton-header { height: 40px; width: 50%; background: #eee; margin-bottom: 20px; border-radius: 4px; animation: pulse 1.5s infinite; }
.skeleton-content { height: 300px; background: #eee; border-radius: 8px; animation: pulse 1.5s infinite; }
.empty-state { text-align: center; padding: 60px; color: #999; }

@keyframes pulse { 0% { opacity: 0.6; } 50% { opacity: 1; } 100% { opacity: 0.6; } }
</style>

