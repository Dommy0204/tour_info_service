<template>
  <div class="admin-panel">
    <div class="sidebar">
      <div class="sidebar-header">
      <h3>管理后台</h3>
      </div>
      <ul class="nav-menu">
        <li @click="currentTab = 'stats'" :class="{ active: currentTab === 'stats' }">📊 统计分析</li>
        <li @click="currentTab = 'applicants'" :class="{ active: currentTab === 'applicants' }">📝 会员审批</li>
        <li @click="currentTab = 'users'" :class="{ active: currentTab === 'users' }">👥 用户管理</li>
        <li @click="currentTab = 'routes'" :class="{ active: currentTab === 'routes' }">🛣️ 线路管理</li>
        <li @click="currentTab = 'spots'" :class="{ active: currentTab === 'spots' }">🏞️ 景点管理</li>
        <li @click="currentTab = 'hotels'" :class="{ active: currentTab === 'hotels' }">🏨 酒店管理</li>
        <li @click="currentTab = 'flights'" :class="{ active: currentTab === 'flights' }">✈️ 航班管理</li>
        <li @click="currentTab = 'guides'" :class="{ active: currentTab === 'guides' }">🚩 导游管理</li>
        <li @click="currentTab = 'companies'" :class="{ active: currentTab === 'companies' }">🏢 企业管理</li>
        <li @click="currentTab = 'news'" :class="{ active: currentTab === 'news' }">📰 新闻管理</li>
        <li @click="currentTab = 'messages'" :class="{ active: currentTab === 'messages' }">💬 留言管理</li>
      </ul>
    </div>
    
    <div class="main-content">
      <!-- Stats Tab -->
      <div v-if="currentTab === 'stats'" class="fade-in">
        <div class="page-header"><h2>统计分析</h2></div>
        <div class="stats-grid">
          <div class="card stat-card">
             <h4>总用户数</h4>
             <p class="big-number">{{ stats.user_count }}</p>
          </div>
          <div class="card stat-card">
            <h4>热门线路 Top 5</h4>
            <ul class="ranking-list">
              <li v-for="(route, i) in stats.hot_routes" :key="route.id">
                  <span class="rank-num" :class="'rank-'+(i+1)">{{ i+1 }}</span>
                  {{ route.title }} 
                  <span class="count">{{ route.view_count }}</span>
              </li>
            </ul>
          </div>
          <div class="card stat-card">
            <h4>热门景点 Top 5</h4>
            <ul class="ranking-list">
              <li v-for="(spot, i) in stats.hot_spots" :key="spot.id">
                  <span class="rank-num" :class="'rank-'+(i+1)">{{ i+1 }}</span>
                  {{ spot.name }}
                  <span class="count">{{ spot.view_count }}</span>
              </li>
            </ul>
          </div>
        </div>
      </div>

      <!-- Applicants Tab -->
      <div v-if="currentTab === 'applicants'" class="fade-in">
        <div class="page-header"><h2>会员申请审批</h2></div>
        <div class="card table-container">
        <table class="data-table">
            <thead><tr><th>用户名</th><th>Email</th><th>操作</th></tr></thead>
            <tbody>
                <tr v-for="user in applicants" :key="user.id">
                    <td>{{ user.username }}</td>
                    <td>{{ user.email }}</td>
                        <td><button @click="approveMember(user.id)" class="btn btn-primary btn-sm">批准</button></td>
                </tr>
                    <tr v-if="applicants.length === 0"><td colspan="3" class="text-center">暂无申请</td></tr>
            </tbody>
        </table>
        </div>
      </div>
      
      <!-- Users Tab -->
      <div v-if="currentTab === 'users'" class="fade-in">
        <div class="page-header header-with-action">
        <h2>用户管理</h2>
            <button @click="openCreateModal" class="btn btn-primary">➕ 新增用户</button>
        </div>
        <div class="card table-container">
        <table class="data-table">
            <thead><tr><th>ID</th><th>用户名</th><th>角色</th><th>操作</th></tr></thead>
            <tbody>
                <tr v-for="u in users" :key="u.id">
                    <td>{{ u.id }}</td>
                    <td>{{ u.username }}</td>
                        <td><span class="badge" :class="getRoleBadge(u.role)">{{ u.role }}</span></td>
                    <td>
                            <select v-model="u.newRole" @change="updateRole(u)" class="role-select">
                            <option value="user">User</option>
                            <option value="member">Member</option>
                            <option value="company">Company</option>
                            <option value="admin">Admin</option>
                        </select>
                    </td>
                </tr>
            </tbody>
        </table>
        </div>
      </div>

      <!-- Messages Tab -->
      <div v-if="currentTab === 'messages'" class="fade-in">
        <div class="page-header"><h2>留言管理</h2></div>
        <div class="card table-container">
            <table class="data-table">
                <thead><tr><th>用户ID</th><th>内容</th><th>回复</th><th>操作</th></tr></thead>
                <tbody>
                    <tr v-for="msg in messages" :key="msg.id">
                        <td>{{ msg.user_id }}</td>
                        <td style="max-width: 300px;">{{ msg.content }}</td>
                        <td>
                            <div v-if="msg.reply_content" class="reply-done">
                                ✅ {{ msg.reply_content }}
                            </div>
                            <div v-else class="reply-input-group">
                                <input v-model="msg.newReply" placeholder="输入回复..." class="input-field-small" />
                                <button @click="replyMessage(msg)" class="btn btn-primary btn-sm">回复</button>
                            </div>
                        </td>
                        <td>
                            <button @click="deleteMessage(msg.id)" class="btn btn-danger btn-sm">删除</button>
                        </td>
                    </tr>
                    <tr v-if="messages.length === 0"><td colspan="4" class="text-center">暂无留言</td></tr>
                </tbody>
            </table>
        </div>
      </div>

      <!-- Generic CRUD Tabs -->
      <div v-if="['routes', 'spots', 'hotels', 'flights', 'guides', 'companies', 'news'].includes(currentTab)" class="fade-in">
        <div class="page-header header-with-action">
            <h2>{{ tabTitles[currentTab] }}管理</h2>
            <button @click="openCreateModal" class="btn btn-primary">➕ 新增</button>
        </div>
        <div class="card table-container">
        <table class="data-table">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>名称/标题</th>
                    <th>操作</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="item in currentItems" :key="item.id">
                    <td>{{ item.id }}</td>
                    <td>{{ item.title || item.name || item.flight_no }}</td>
                    <td>
                            <button @click="deleteItem(item.id)" class="btn btn-danger btn-sm">删除</button>
                    </td>
                </tr>
                     <tr v-if="currentItems.length === 0"><td colspan="3" class="text-center">暂无数据</td></tr>
            </tbody>
        </table>
        </div>
      </div>
        
      <div v-if="showCreateModal" class="modal-overlay">
            <div class="modal-card">
                <h3>新增 {{ tabTitles[currentTab] }}</h3>
                <div class="modal-body">
                <div v-for="field in currentFields" :key="field.key" class="form-group">
                    <label>{{ field.label }}</label>
                        <input v-if="field.type !== 'checkbox' && field.type !== 'textarea' && field.type !== 'select' && field.type !== 'password'" 
                            v-model="newItem[field.key]" 
                            :type="field.type || 'text'" 
                            class="input-field">
                        <input v-else-if="field.type === 'password'" 
                            type="password"
                            v-model="newItem[field.key]" 
                            class="input-field">
                        <select v-else-if="field.type === 'select'"
                                v-model="newItem[field.key]"
                                class="input-field">
                             <option v-for="opt in field.options" :key="opt.value" :value="opt.value">
                                 {{ opt.label }}
                             </option>
                        </select>
                        <textarea v-else-if="field.type === 'textarea'"
                                v-model="newItem[field.key]"
                                class="input-area"></textarea>
                        <div v-else-if="field.type === 'checkbox'" class="checkbox-wrapper">
                            <input type="checkbox" v-model="newItem[field.key]"> 
                            <span>启用</span>
                        </div>
                    </div>
                </div>
                <div class="modal-actions">
                    <button @click="showCreateModal = false" class="btn btn-default">取消</button>
                    <button @click="createItem" class="btn btn-primary">保存</button>
            </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const currentTab = ref('stats')
const stats = ref({})
const applicants = ref([])
const users = ref([])
const messages = ref([])
const currentItems = ref([])
const showCreateModal = ref(false)
const newItem = ref({})

const user = computed(() => authStore.user)

const API_URL = 'http://localhost:8000/api/v1'
const headers = { headers: { Authorization: `Bearer ${authStore.token}` } }

const tabTitles = {
    routes: '旅游线路',
    spots: '旅游景点',
    hotels: '酒店',
    flights: '航班',
    guides: '导游',
    companies: '企业',
    news: '新闻',
    users: '用户'
}

const fieldDefinitions = {
    users: [
        { key: 'username', label: '用户名' },
        { key: 'password', label: '密码', type: 'password' },
        { key: 'email', label: '邮箱' },
        { key: 'phone_number', label: '手机号' },
        { key: 'role', label: '角色', type: 'select', options: [
            { value: 'user', label: 'User' },
            { value: 'member', label: 'Member' },
            { value: 'company', label: 'Company' },
            { value: 'admin', label: 'Admin' }
        ] }
    ],
    routes: [
        { key: 'title', label: '标题' },
        { key: 'category', label: '分类 (domestic/outbound...)' },
        { key: 'description', label: '描述', type: 'textarea' },
        { key: 'price', label: '价格', type: 'number' },
        { key: 'image_url', label: '图片URL' }
    ],
    spots: [
        { key: 'name', label: '名称' },
        { key: 'level', label: '等级 (5A)' },
        { key: 'location', label: '位置' },
        { key: 'description', label: '描述', type: 'textarea' },
        { key: 'is_recommended', label: '推荐', type: 'checkbox' },
        { key: 'image_url', label: '图片URL' }
    ],
    hotels: [
        { key: 'name', label: '名称' },
        { key: 'level', label: '星级' },
        { key: 'address', label: '地址' },
        { key: 'description', label: '描述', type: 'textarea' },
        { key: 'is_recommended', label: '推荐', type: 'checkbox' },
        { key: 'image_url', label: '图片URL' }
    ],
    flights: [
        { key: 'flight_no', label: '航班号' },
        { key: 'origin', label: '出发地' },
        { key: 'destination', label: '目的地' },
        { key: 'price', label: '价格', type: 'number' },
        { key: 'departure_time', label: '出发时间 (ISO)' },
        { key: 'arrival_time', label: '到达时间 (ISO)' }
    ],
    guides: [
        { key: 'name', label: '姓名' },
        { key: 'language', label: '语言' },
        { key: 'description', label: '描述', type: 'textarea' },
        { key: 'image_url', label: '图片URL' }
    ],
    companies: [
        { key: 'name', label: '名称' },
        { key: 'contact_info', label: '联系方式' },
        { key: 'description', label: '描述', type: 'textarea' },
        { key: 'user_id', label: '关联用户ID' } 
    ],
    news: [
        { key: 'title', label: '标题' },
        { key: 'content', label: '内容', type: 'textarea' }
    ]
}

const currentFields = computed(() => {
    let fields = fieldDefinitions[currentTab.value] || []
    if (currentTab.value === 'users') {
        // Deep copy to avoid mutating original
        fields = JSON.parse(JSON.stringify(fields))
        const roleField = fields.find(f => f.key === 'role')
        if (roleField && user.value && user.value.role !== 'superuser') {
            roleField.options = roleField.options.filter(o => o.value !== 'admin' && o.value !== 'superuser')
        }
    }
    return fields
})

const getRoleBadge = (role) => {
    if (role === 'admin') return 'badge-red'
    if (role === 'member') return 'badge-green'
    if (role === 'company') return 'badge-blue'
    return ''
}

const fetchData = async () => {
    if (currentTab.value === 'stats') {
        const res = await axios.get(`${API_URL}/admin/stats`, headers)
        stats.value = res.data
    } else if (currentTab.value === 'applicants') {
        const res = await axios.get(`${API_URL}/admin/applicants`, headers)
        applicants.value = res.data
    } else if (currentTab.value === 'users') {
        const res = await axios.get(`${API_URL}/admin/users`, headers)
        users.value = res.data.map(u => ({...u, newRole: u.role}))
    } else if (currentTab.value === 'messages') {
        const res = await axios.get(`${API_URL}/services/messages`, headers)
        messages.value = res.data.map(m => ({...m, newReply: ''}))
    } else if (tabTitles[currentTab.value]) {
        let endpoint = currentTab.value
        if (endpoint === 'routes') endpoint = 'services/routes' 
        else if (endpoint === 'spots') endpoint = 'services/scenic_spots'
        else if (endpoint === 'hotels') endpoint = 'services/hotels'
        else if (endpoint === 'flights') endpoint = 'services/flights'
        else if (endpoint === 'guides') endpoint = 'services/guides'
        else if (endpoint === 'companies') endpoint = 'services/companies'
        else if (endpoint === 'news') endpoint = 'services/news' 

        const res = await axios.get(`${API_URL}/${endpoint}`, headers)
        currentItems.value = res.data
    }
}

watch(currentTab, () => {
    showCreateModal.value = false
    fetchData()
})
onMounted(fetchData)

const approveMember = async (id) => {
    await axios.post(`${API_URL}/admin/applicants/${id}/approve`, {}, headers)
    fetchData()
}

const updateRole = async (u) => {
    await axios.put(`${API_URL}/admin/users/${u.id}/role?role=${u.newRole}`, {}, headers)
    alert('Role updated')
}

const replyMessage = async (msg) => {
    if(!msg.newReply) return
    try {
        await axios.put(`${API_URL}/services/messages/${msg.id}`, { reply_content: msg.newReply, content: msg.content }, headers)
        alert('Reply sent')
        fetchData()
    } catch (e) {
        alert('Failed: ' + e.message)
    }
}

const deleteMessage = async (id) => {
    if(!confirm('确定删除?')) return
    await axios.delete(`${API_URL}/services/messages/${id}`, headers)
    fetchData()
}

const openCreateModal = () => {
    newItem.value = {}
    if (currentTab.value === 'users') {
        newItem.value.role = 'user'
    }
    showCreateModal.value = true
}

const createItem = async () => {
    let endpoint = currentTab.value
    if (endpoint === 'routes') endpoint = 'services/routes'
    else if (endpoint === 'spots') endpoint = 'services/scenic_spots'
    else if (endpoint === 'hotels') endpoint = 'services/hotels'
    else if (endpoint === 'flights') endpoint = 'services/flights'
    else if (endpoint === 'guides') endpoint = 'services/guides'
    else if (endpoint === 'companies') endpoint = 'services/companies'
    else if (endpoint === 'news') endpoint = 'services/news'
    else if (endpoint === 'users') endpoint = 'users/'

    try {
        await axios.post(`${API_URL}/${endpoint}`, newItem.value, headers)
        showCreateModal.value = false
        fetchData()
    } catch (e) {
        alert('创建失败: ' + e.message)
    }
}

const deleteItem = async (id) => {
    if(!confirm('确定删除?')) return
    let endpoint = currentTab.value
    if (endpoint === 'routes') endpoint = 'services/routes'
    else if (endpoint === 'spots') endpoint = 'services/scenic_spots'
    else if (endpoint === 'hotels') endpoint = 'services/hotels'
    else if (endpoint === 'flights') endpoint = 'services/flights'
    else if (endpoint === 'guides') endpoint = 'services/guides'
    else if (endpoint === 'companies') endpoint = 'services/companies'
    else if (endpoint === 'news') endpoint = 'services/news'

    await axios.delete(`${API_URL}/${endpoint}/${id}`, headers)
    fetchData()
}
</script>

<style scoped>
.admin-panel { display: flex; height: calc(100vh - 64px); background: #f0f2f5; }

.sidebar { width: 220px; background: #001529; color: white; display: flex; flex-direction: column; }
.sidebar-header { padding: 20px; border-bottom: 1px solid rgba(255,255,255,0.1); text-align: center; }
.nav-menu { padding: 20px 0; flex: 1; overflow-y: auto; }
.nav-menu li { padding: 12px 24px; cursor: pointer; transition: all 0.3s; color: rgba(255,255,255,0.65); display: flex; align-items: center; gap: 10px; }
.nav-menu li:hover { color: #fff; background: rgba(255,255,255,0.1); }
.nav-menu li.active { color: #fff; background: #1890ff; }

.main-content { flex: 1; padding: 24px; overflow-y: auto; }

.header-with-action { display: flex; justify-content: space-between; align-items: center; }
.table-container { padding: 0; }
.text-center { text-align: center; color: #999; }

.stats-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.stat-card { padding: 24px; }
.stat-card h4 { color: #999; font-size: 14px; margin-bottom: 10px; }
.big-number { font-size: 36px; font-weight: bold; color: #1890ff; }

.ranking-list { margin-top: 15px; }
.ranking-list li { display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid #f0f0f0; }
.rank-num { display: inline-block; width: 20px; height: 20px; border-radius: 50%; background: #f0f0f0; color: #666; text-align: center; line-height: 20px; font-size: 12px; margin-right: 10px; }
.rank-1 { background: #f5222d; color: white; }
.rank-2 { background: #faad14; color: white; }
.rank-3 { background: #52c41a; color: white; }
.count { color: #999; }

.role-select { padding: 4px; border: 1px solid #ddd; border-radius: 4px; }
.input-field-small { padding: 4px 8px; border: 1px solid #ddd; border-radius: 4px; width: 150px; }
.reply-input-group { display: flex; gap: 5px; }
.reply-done { color: #52c41a; }

.modal-overlay {
    position: fixed; top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0,0,0,0.5); z-index: 1100;
    display: flex; justify-content: center; align-items: flex-start;
    padding-top: 50px;
}
.modal-card { background: white; padding: 24px; border-radius: 8px; width: 500px; max-height: 85vh; display: flex; flex-direction: column; }
.modal-body { flex: 1; overflow-y: auto; margin: 20px 0; }
.modal-actions { display: flex; justify-content: flex-end; gap: 10px; }

.form-group { margin-bottom: 15px; }
.form-group label { display: block; margin-bottom: 5px; color: #666; }
.checkbox-wrapper { display: flex; align-items: center; gap: 8px; }

.btn-sm { padding: 2px 8px; font-size: 12px; height: 24px; line-height: 20px; }
</style>
