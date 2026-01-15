<template>
  <div class="dashboard fade-in">
    <div class="hero-section">
      <div class="hero-content">
        <h1>探索世界，发现美好</h1>
        <p>为您提供最专业的旅游资讯服务，开启您的梦想之旅</p>
        <div class="hero-actions">
            <button class="btn btn-primary btn-large" @click="$router.push('/routes')">浏览线路</button>
            <button class="btn btn-default btn-large" @click="$router.push('/services')">旅游服务</button>
        </div>
      </div>
    </div>

    <div class="section container">
      <div class="section-header">
        <h2>热门目的地推荐</h2>
        <a class="more-link" @click="$router.push('/services')">查看更多 ></a>
      </div>
      
      <div v-if="loading" class="loading-state">
         <div class="skeleton-card" v-for="n in 4" :key="n"></div>
      </div>
      <div v-else class="grid">
        <div v-for="spot in recommendedSpots" :key="spot.id" class="card hover-card" @click="$router.push(`/detail/spots/${spot.id}`)">
          <div class="card-img-wrapper">
             <img :src="spot.image_url || 'https://via.placeholder.com/400x300'" class="card-img">
             <span class="badge badge-blue spot-level">{{ spot.level }}</span>
          </div>
          <div class="card-info">
            <h3>{{ spot.name }}</h3>
            <p class="location">📍 {{ spot.location }}</p>
            <p class="desc">{{ spot.description }}</p>
          </div>
        </div>
      </div>
      <div v-if="!loading && recommendedSpots.length === 0" class="empty-state">暂无推荐景点</div>
    </div>

    <div class="section container bg-soft">
      <div class="section-header">
        <h2>热门线路</h2>
        <a class="more-link" @click="$router.push('/routes')">查看更多 ></a>
      </div>
      
      <div v-if="loading" class="loading-state">
        <div class="skeleton-card" v-for="n in 4" :key="n"></div>
      </div>
      <div v-else class="grid">
        <div v-for="route in hotRoutes" :key="route.id" class="card hover-card route-card" @click="$router.push(`/detail/routes/${route.id}`)">
          <div class="card-img-wrapper">
             <img :src="route.image_url || 'https://via.placeholder.com/400x300'" class="card-img">
             <span class="price-tag">¥{{ route.price }}</span>
          </div>
          <div class="card-info">
            <h3>{{ route.title }}</h3>
            <div class="card-meta">
                <span>👁️ {{ route.view_count }} 浏览</span>
                <span class="badge badge-green">{{ route.category }}</span>
            </div>
          </div>
        </div>
      </div>
      <div v-if="!loading && hotRoutes.length === 0" class="empty-state">暂无热门线路</div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useAuthStore } from '../stores/auth'
import axios from 'axios'

const authStore = useAuthStore()
const user = computed(() => authStore.user)
const recommendedSpots = ref([])
const hotRoutes = ref([])
const loading = ref(true)

const API_URL = 'http://localhost:8000/api/v1'

const fetchData = async () => {
    try {
        const headers = { Authorization: `Bearer ${authStore.token}` }
        const [spotsRes, routesRes] = await Promise.all([
            axios.get(`${API_URL}/services/scenic_spots/recommended`, { headers }),
            axios.get(`${API_URL}/services/routes`, { headers })
        ])
        recommendedSpots.value = spotsRes.data.slice(0, 4)
        hotRoutes.value = routesRes.data.sort((a, b) => b.view_count - a.view_count).slice(0, 4)
    } catch (e) {
        console.error(e)
    } finally {
        loading.value = false
    }
}

onMounted(() => {
    if (authStore.isAuthenticated) {
        fetchData()
    }
})
</script>

<style scoped>
.hero-section {
    background: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url('https://images.unsplash.com/photo-1469474968028-56623f02e42e?ixlib=rb-1.2.1&auto=format&fit=crop&w=1953&q=80');
    background-size: cover;
    background-position: center;
    height: 400px;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: white;
    margin-bottom: 40px;
    border-radius: 0 0 20px 20px;
}
.hero-content h1 { font-size: 3rem; margin-bottom: 20px; color: white; text-shadow: 0 2px 4px rgba(0,0,0,0.3); }
.hero-content p { font-size: 1.2rem; margin-bottom: 30px; opacity: 0.9; }
.hero-actions { display: flex; gap: 20px; justify-content: center; }

.section { margin-bottom: 40px; }
.section-header { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 24px; }
.more-link { color: #666; cursor: pointer; font-size: 14px; }
.more-link:hover { color: #1890ff; }

.bg-soft { background: #fafafa; padding: 40px 0; border-radius: 12px; }

.hover-card { transition: all 0.3s; cursor: pointer; }
.hover-card:hover { transform: translateY(-8px); box-shadow: 0 12px 20px rgba(0,0,0,0.1); }

.card-img-wrapper { position: relative; height: 200px; overflow: hidden; }
.card-img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.5s; }
.hover-card:hover .card-img { transform: scale(1.05); }

.spot-level { position: absolute; top: 10px; right: 10px; background: rgba(255,255,255,0.9); backdrop-filter: blur(4px); }
.price-tag { 
    position: absolute; bottom: 10px; right: 10px; 
    background: #f5222d; color: white; padding: 4px 12px; border-radius: 20px; font-weight: bold;
}

.card-info { padding: 16px; }
.card-info h3 { margin-bottom: 8px; font-size: 18px; }
.location { color: #666; font-size: 13px; margin-bottom: 8px; }
.desc { color: #999; font-size: 13px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }

.card-meta { display: flex; justify-content: space-between; align-items: center; margin-top: 10px; color: #999; font-size: 12px; }

.loading-state { display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; }
.skeleton-card { height: 300px; background: #eee; border-radius: 8px; animation: pulse 1.5s infinite; }
@keyframes pulse { 0% { opacity: 0.6; } 50% { opacity: 1; } 100% { opacity: 0.6; } }

.empty-state { text-align: center; color: #999; padding: 40px; }
</style>
