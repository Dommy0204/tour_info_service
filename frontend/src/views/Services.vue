<template>
  <div class="container fade-in">
    <div class="page-header">
    <h2>旅游服务</h2>
    </div>

    <div class="tabs-wrapper">
      <div class="service-tabs">
        <button v-for="t in tabs" :key="t.key" 
                :class="{ active: tab === t.key }" 
                @click="tab = t.key">
            {{ t.label }}
        </button>
      </div>
    </div>

    <!-- Hotels -->
    <div v-if="tab === 'hotels'" class="service-content fade-in">
        <div class="search-bar">
            <input v-model="searchKeyword" class="input-field" placeholder="搜索酒店名称" @keyup.enter="fetchHotels" />
            <button class="btn btn-primary" @click="fetchHotels">搜索</button>
        </div>
        <div class="grid">
            <div v-for="item in hotels" :key="item.id" class="card">
                <div class="card-body" style="padding: 20px;">
                    <h3>{{ item.name }} <span class="badge badge-blue">{{ item.level }}</span></h3>
                    <p class="text-secondary"><span class="icon">📍</span> {{ item.address }}</p>
                    <p class="mt-2">{{ item.description }}</p>
                    <button class="btn btn-default mt-4" style="width: 100%" @click="$router.push(`/detail/hotels/${item.id}`)">查看详情</button>
                </div>
            </div>
        </div>
    </div>

    <!-- Spots -->
    <div v-if="tab === 'spots'" class="service-content fade-in">
         <div class="search-bar">
            <input v-model="searchKeyword" class="input-field" placeholder="搜索景点" @keyup.enter="fetchSpots" />
            <button class="btn btn-primary" @click="fetchSpots">搜索</button>
            <button class="btn btn-default" @click="fetchRecommendedSpots" style="margin-left: 10px;">查看推荐</button>
        </div>
        <div class="grid">
            <div v-for="item in spots" :key="item.id" class="card spot-card" @click="$router.push(`/detail/spots/${item.id}`)">
                <div class="spot-img-container">
                <img :src="item.image_url || 'https://via.placeholder.com/300x200'" class="spot-img">
                    <span class="spot-rating">{{ item.level }}</span>
                </div>
                <div class="info p-4">
                    <h3>{{ item.name }}</h3>
                    <p class="text-secondary">{{ item.location }}</p>
                    <p class="desc">{{ item.description }}</p>
                </div>
            </div>
        </div>
    </div>

    <!-- Flights -->
    <div v-if="tab === 'flights'" class="service-content fade-in">
        <div class="search-bar flight-search">
            <input v-model="flightOrigin" class="input-field" placeholder="出发地" />
            <span class="arrow">→</span>
            <input v-model="flightDest" class="input-field" placeholder="目的地" />
            <button class="btn btn-primary" @click="searchFlights">查询航班</button>
        </div>
        <div class="flight-list">
             <div v-for="(item, index) in flights" :key="index" class="card flight-card">
                <div class="flight-info">
                    <div class="route">
                        <h3>{{ item.origin }}</h3>
                        <span class="plane-icon">✈️</span>
                        <h3>{{ item.destination }}</h3>
                    </div>
                    <div class="flight-no">{{ item.flight_no }}</div>
                </div>
                <div class="flight-details">
                    <p>时间: {{ new Date(item.departure_time).toLocaleString() }}</p>
                    <p class="price">¥{{ item.price }}</p>
                    <button class="btn btn-primary btn-sm" @click="$router.push(`/detail/flights/${item.id}`)">预订</button>
                </div>
            </div>
        </div>
    </div>

    <!-- Guides -->
    <div v-if="tab === 'guides'" class="service-content fade-in">
        <div class="grid">
             <div v-for="(item, index) in guides" :key="index" class="card guide-card">
                <div class="guide-avatar">{{ item.name.charAt(0) }}</div>
                <h3>{{ item.name }}</h3>
                <p class="lang-tag">{{ item.language }}</p>
                <div class="rating">⭐⭐⭐⭐⭐ {{ item.rating }}</div>
                <button class="btn btn-default mt-2" @click="$router.push(`/detail/guides/${item.id}`)">联系导游</button>
            </div>
        </div>
    </div>

    <!-- Companies -->
    <div v-if="tab === 'companies'" class="service-content fade-in">
        <div class="grid">
             <div v-for="item in companies" :key="item.id" class="card company-card">
                <h3>{{ item.name }}</h3>
                <p class="contact">📞 {{ item.contact_info }}</p>
                <p class="desc">{{ item.description }}</p>
                <button class="btn btn-primary mt-2" @click="$router.push(`/detail/companies/${item.id}`)">查看企业主页</button>
            </div>
        </div>
    </div>

  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import axios from 'axios'

const tab = ref('hotels')
const tabs = [
    { key: 'hotels', label: '酒店查询' },
    { key: 'spots', label: '景点推荐' },
    { key: 'flights', label: '航班查询' },
    { key: 'guides', label: '导游导航' },
    { key: 'companies', label: '企业展示' }
]

const searchKeyword = ref('')
const flightOrigin = ref('')
const flightDest = ref('')

const hotels = ref([])
const spots = ref([])
const flights = ref([])
const guides = ref([])
const companies = ref([])

const API_URL = 'http://localhost:8000/api/v1'
const getHeaders = () => ({ Authorization: `Bearer ${localStorage.getItem('token')}` })

const fetchHotels = async () => {
    const params = searchKeyword.value ? { keyword: searchKeyword.value } : {}
    const res = await axios.get(`${API_URL}/services/hotels`, { params, headers: getHeaders() })
    hotels.value = res.data
}

const fetchSpots = async () => {
    const params = searchKeyword.value ? { keyword: searchKeyword.value } : {}
    const res = await axios.get(`${API_URL}/services/scenic_spots`, { params, headers: getHeaders() })
    spots.value = res.data
}

const fetchRecommendedSpots = async () => {
    const res = await axios.get(`${API_URL}/services/scenic_spots/recommended`, { headers: getHeaders() })
    spots.value = res.data
}

const searchFlights = async () => {
    if (!flightOrigin.value || !flightDest.value) return
    const res = await axios.get(`${API_URL}/services/flights`, { 
        params: { origin: flightOrigin.value, destination: flightDest.value },
        headers: getHeaders() 
    })
    flights.value = res.data
}

const fetchGuides = async () => {
    const res = await axios.get(`${API_URL}/services/guides`, { headers: getHeaders() })
    guides.value = res.data
}

const fetchCompanies = async () => {
    const res = await axios.get(`${API_URL}/services/companies`, { headers: getHeaders() })
    companies.value = res.data
}

watch(tab, (newVal) => {
    searchKeyword.value = ''
    if (newVal === 'hotels') fetchHotels()
    if (newVal === 'spots') fetchSpots()
    if (newVal === 'guides') fetchGuides()
    if (newVal === 'companies') fetchCompanies()
}, { immediate: true })

</script>

<style scoped>
.tabs-wrapper {
  margin-bottom: 2rem;
  border-bottom: 1px solid #eee;
}
.service-tabs {
    display: flex;
    gap: 20px;
}
.service-tabs button {
  padding: 12px 24px;
  border: none;
  background: none;
  cursor: pointer;
  font-size: 16px;
  color: #666;
  position: relative;
}
.service-tabs button.active {
  color: #1890ff;
  font-weight: 500;
}
.service-tabs button.active::after {
    content: '';
    position: absolute;
    bottom: -1px; left: 0; width: 100%; height: 2px;
    background: #1890ff;
}

.search-bar {
    margin-bottom: 24px;
    display: flex;
    gap: 12px;
    max-width: 600px;
}
.flight-search { align-items: center; }
.arrow { color: #999; font-weight: bold; }

/* Specific Card Styles */
.text-secondary { color: #666; font-size: 14px; }
.mt-2 { margin-top: 8px; }
.mt-4 { margin-top: 16px; }
.p-4 { padding: 16px; }

.spot-img-container { position: relative; height: 180px; }
.spot-img { width: 100%; height: 100%; object-fit: cover; }
.spot-rating { 
    position: absolute; top: 10px; right: 10px; 
    background: #f5222d; color: white; padding: 2px 8px; border-radius: 4px; font-weight: bold; font-size: 12px;
}
.desc { color: #999; font-size: 13px; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; margin-top: 8px; }

.flight-list { display: grid; gap: 16px; }
.flight-card { 
    display: flex; justify-content: space-between; align-items: center; padding: 20px; 
}
.flight-info .route { display: flex; align-items: center; gap: 20px; font-size: 20px; font-weight: bold; }
.plane-icon { color: #1890ff; }
.flight-no { color: #999; margin-top: 5px; }
.flight-details { text-align: right; }
.price { color: #f5222d; font-size: 24px; font-weight: bold; display: block; margin: 5px 0; }

.guide-card { text-align: center; padding: 30px; }
.guide-avatar { 
    width: 80px; height: 80px; background: #e6f7ff; color: #1890ff; 
    border-radius: 50%; display: flex; align-items: center; justify-content: center; 
    font-size: 32px; margin: 0 auto 15px; font-weight: bold;
}
.lang-tag { background: #f5f5f5; display: inline-block; padding: 2px 10px; border-radius: 12px; margin: 5px 0; font-size: 12px; color: #666; }
.rating { color: #faad14; margin: 10px 0; }

.company-card { padding: 24px; border-top: 4px solid #1890ff; }
.contact { color: #666; margin: 10px 0; }

</style>
