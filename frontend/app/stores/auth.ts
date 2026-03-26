import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null as any,
    token: null as string | null,
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
  },

  actions: {
    async register(username: string, email: string, password: string) {
      const config = useRuntimeConfig()
      const data = await $fetch(`${config.public.apiBase}/users/`, {
        method: 'POST',
        body: { username, email, password },
      })
      this.token = data.token
      this.user = data.user
      if (process.client) {
        localStorage.setItem('token', data.token)
        localStorage.setItem('user', JSON.stringify(data.user))
      }
    },

    async login(username: string, password: string) {
      const config = useRuntimeConfig()
      const data = await $fetch(`${config.public.apiBase}/users/login/`, {
        method: 'POST',
        body: { username, password },
      })
      this.token = data.token
      this.user = data.user
      if (process.client) {
        localStorage.setItem('token', data.token)
        localStorage.setItem('user', JSON.stringify(data.user))
      }
    },

    logout() {
      this.token = null
      this.user = null
      if (process.client) {
        localStorage.removeItem('token')
        localStorage.removeItem('user')
      }
    },

    loadFromStorage() {
      if (process.client) {
        const token = localStorage.getItem('token')
        const user = localStorage.getItem('user')
        if (token) this.token = token
        if (user) this.user = JSON.parse(user)
      }
    },
  },
})
