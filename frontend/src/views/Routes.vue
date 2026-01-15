<template>
  <div class="container fade-in">
    <div class="page-header">
    <h2>旅游线路</h2>
    </div>

    <div class="filters">
      <button v-for="cat in categories" :key="cat.key" 
              :class="['filter-btn', { active: category === cat.key }]" 
              @click="category = cat.key">
         {{ cat.label }}
      </button>
    </div>
    
    <div v-if="loading" class="loading-grid">
         <div v-for="n in 6" :key="n" class="skeleton-card"></div>
    </div>
    
    <div v-else class="grid">
      <div v-for="route in routes" :key="route.id" class="card route-card">
        <div class="img-wrapper">
             <img :src="route.image_url || 'https://via.placeholder.com/400x300'" alt="Route Image">
             <div class="category-tag">{{ getCategoryLabel(route.category) }}</div>
        </div>
        <div class="route-info">
          <h3>{{ route.title }}</h3>
          <p class="desc">{{ route.description }}</p>
          <div class="footer">
            <span class="price">¥{{ route.price }}</span>
            <span class="views">👁️ {{ route.view_count }}</span>
          </div>
          <button class="btn btn-primary btn-block" style="margin-top: 10px; width: 100%;" @click="$router.push(`/detail/routes/${route.id}`)">查看详情</button>
        </div>
      </div>
    </div>
    
    <div v-if="!loading && routes.length === 0" class="empty-state">
        <p>暂无相关线路</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import axios from 'axios'

const routes = ref([])
const category = ref('')
const loading = ref(true)
const API_URL = 'http://localhost:8000/api/v1'

const categories = [
    { key: '', label: '全部' },
    { key: 'domestic', label: '国内游' },
    { key: 'provincial', label: '省内游' },
    { key: 'outbound', label: '出境游' },
    { key: 'hkmac', label: '港澳游' },
    { key: 'suburb', label: '近郊游' }
]

const getCategoryLabel = (key) => categories.find(c => c.key === key)?.label || key

const fetchRoutes = async () => {
  loading.value = true
  try {
    const params = {}
    if (category.value) {
        params.category = category.value
    }
    const token = localStorage.getItem('token')
    const response = await axios.get(`${API_URL}/services/routes`, { params, headers: { Authorization: `Bearer ${token}` } })
    routes.value = response.data
  } catch (error) {
    console.error('Failed to fetch routes', error)
  } finally {
    loading.value = false
  }
}

watch(category, () => {
    fetchRoutes()
})

onMounted(() => {
    fetchRoutes()
})
</script>

<style scoped>
.filters {
  margin-bottom: 2rem;
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}
.filter-btn {
  padding: 8px 20px;
  border: 1px solid #d9d9d9;
  background: white;
  cursor: pointer;
  border-radius: 20px;
  transition: all 0.3s;
  color: #666;
}
.filter-btn:hover { color: #1890ff; border-color: #1890ff; }
.filter-btn.active {
  background: #1890ff;
  color: white;
  border-color: #1890ff;
  box-shadow: 0 4px 10px rgba(24,144,255,0.3);
}

.route-card {
  transition: transform 0.3s, box-shadow 0.3s;
}
.route-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0,0,0,0.1);
}

.img-wrapper {
    position: relative;
  height: 200px;
    overflow: hidden;
}
.img-wrapper img { width: 100%; height: 100%; object-fit: cover; }
.category-tag {
    position: absolute;
    top: 10px; left: 10px;
    background: rgba(0,0,0,0.6);
    color: white;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 12px;
}

.route-info {
  padding: 1.5rem;
}
.route-info h3 { font-size: 18px; margin-bottom: 10px; height: 50px; overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }
.desc {
  color: #666;
  font-size: 14px;
  margin-bottom: 15px;
  height: 42px;
  overflow: hidden;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}
.footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid #f0f0f0;
  padding-top: 10px;
}
.price {
  color: #f5222d;
  font-size: 1.2rem;
  font-weight: bold;
}
.views {
  color: #999;
  font-size: 12px;
}

.loading-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 24px; }
.skeleton-card { height: 350px; background: #eee; border-radius: 8px; animation: pulse 1.5s infinite; }
.empty-state { text-align: center; padding: 50px; color: #999; }
@keyframes pulse { 0% { opacity: 0.6; } 50% { opacity: 1; } 100% { opacity: 0.6; } }
</style>
