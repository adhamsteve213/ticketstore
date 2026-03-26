import { defineStore } from 'pinia'

export const useCartStore = defineStore('cart', {
  state: () => ({
    items: [] as any[],
  }),

  getters: {
    totalItems: (state) => state.items.reduce((sum, item) => sum + item.quantity, 0),
    totalPrice: (state) => state.items.reduce((sum, item) => sum + (item.ticket.price * item.quantity), 0),
  },

  actions: {
    addItem(ticket: any) {
      const existing = this.items.find(item => item.ticket.id === ticket.id)
      if (existing) {
        existing.quantity++
      } else {
        this.items.push({ ticket, quantity: 1 })
      }
      this.saveToStorage()
    },

    removeItem(ticketId: number) {
      this.items = this.items.filter(item => item.ticket.id !== ticketId)
      this.saveToStorage()
    },

    updateQuantity(ticketId: number, quantity: number) {
      const item = this.items.find(item => item.ticket.id === ticketId)
      if (item) {
        item.quantity = quantity
        if (item.quantity <= 0) {
          this.removeItem(ticketId)
        } else {
          this.saveToStorage()
        }
      }
    },

    clearCart() {
      this.items = []
      this.saveToStorage()
    },

    saveToStorage() {
      if (process.client) {
        localStorage.setItem('cart', JSON.stringify(this.items))
      }
    },

    loadFromStorage() {
      if (process.client) {
        const cart = localStorage.getItem('cart')
        if (cart) this.items = JSON.parse(cart)
      }
    },
  },
})
