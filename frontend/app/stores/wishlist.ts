import { defineStore } from 'pinia'

export const useWishlistStore = defineStore('wishlist', {
  state: () => ({
    items: [] as any[],
  }),

  getters: {
    isInWishlist: (state) => (ticketId: number) => {
      return state.items.some(item => item.id === ticketId)
    },
  },

  actions: {
    toggleItem(ticket: any) {
      const index = this.items.findIndex(item => item.id === ticket.id)
      if (index > -1) {
        this.items.splice(index, 1)
      } else {
        this.items.push(ticket)
      }
      this.saveToStorage()
    },

    removeItem(ticketId: number) {
      this.items = this.items.filter(item => item.id !== ticketId)
      this.saveToStorage()
    },

    saveToStorage() {
      if (process.client) {
        localStorage.setItem('wishlist', JSON.stringify(this.items))
      }
    },

    loadFromStorage() {
      if (process.client) {
        const wishlist = localStorage.getItem('wishlist')
        if (wishlist) this.items = JSON.parse(wishlist)
      }
    },
  },
})
