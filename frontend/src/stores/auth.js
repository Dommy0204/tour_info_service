import { defineStore } from 'pinia'
import axios from 'axios'

const API_URL = 'http://localhost:8000/api/v1'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token') || null,
  }),
  getters: {
    isAuthenticated: (state) => !!state.token,
  },
  actions: {
    async login(username, password) {
      try {
        const params = new URLSearchParams()
        params.append('username', username)
        params.append('password', password)
        
        const response = await axios.post(`${API_URL}/login/access-token`, params)
        this.token = response.data.access_token
        localStorage.setItem('token', this.token)
        await this.fetchUser()
        return true
      } catch (error) {
        console.error('Login failed', error)
        throw error
      }
    },
    async register(userData) {
        try {
            await axios.post(`${API_URL}/users/register`, userData)
            return true
        } catch (error) {
            console.error('Registration failed', error)
            throw error
        }
    },
    async fetchUser() {
      if (!this.token) return
      try {
        const response = await axios.get(`${API_URL}/users/me`, {
          headers: { Authorization: `Bearer ${this.token}` }
        })
        this.user = response.data
      } catch (error) {
        this.logout()
      }
    },
    async getCaptcha() {
        try {
            const response = await axios.get(`${API_URL}/utils/captcha`)
            return response.data
        } catch (error) {
            console.error(error)
            return null
        }
    },
    logout() {
      this.token = null
      this.user = null
      localStorage.removeItem('token')
    }
  }
})

