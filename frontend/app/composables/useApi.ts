export const useApi = () => {
  const config = useRuntimeConfig()
  const authStore = useAuthStore()

  const apiFetch = async (endpoint: string, options: any = {}) => {
    const headers: any = {
      'Content-Type': 'application/json',
      ...options.headers,
    }

    if (authStore.token) {
      headers['Authorization'] = `Token ${authStore.token}`
    }

    try {
      const response = await $fetch(`${config.public.apiBase}${endpoint}`, {
        ...options,
        headers,
      })
      return response
    } catch (error: any) {
      if (error.response?.status === 401) {
        authStore.logout()
      }
      throw error
    }
  }

  return { apiFetch }
}
