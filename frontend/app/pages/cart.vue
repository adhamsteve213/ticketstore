<template>
  <div class="cart-page">
    <h1 class="page-title">Shopping Cart</h1>

    <div v-if="cartStore.items.length === 0" class="empty-cart">
      <ShoppingCartIcon class="empty-icon" />
      <p class="empty-text">Your cart is empty</p>
      <NuxtLink to="/tickets" class="browse-btn">Browse Tickets</NuxtLink>
    </div>

    <div v-else class="cart-grid">
      <div class="cart-items">
        <div
          v-for="item in cartStore.items"
          :key="item.ticket.id"
          class="cart-item"
        >
          <img
            :src="getImageUrl(item.ticket.image)"
            :alt="item.ticket.title"
            class="item-image"
            @error="handleImageError"
          />
          <div class="item-info">
            <h3 class="item-title">{{ item.ticket.title }}</h3>
            <p class="item-price">${{ item.ticket.price }}</p>
          </div>
          <div class="item-quantity">
            <button
              @click="
                cartStore.updateQuantity(item.ticket.id, item.quantity - 1)
              "
              class="qty-btn"
            >
              -
            </button>
            <span class="qty-display">{{ item.quantity }}</span>
            <button
              @click="
                cartStore.updateQuantity(item.ticket.id, item.quantity + 1)
              "
              class="qty-btn"
            >
              +
            </button>
          </div>
          <button
            @click="cartStore.removeItem(item.ticket.id)"
            class="remove-btn"
          >
            <TrashIcon class="trash-icon" />
          </button>
        </div>
      </div>

      <div class="order-summary">
        <div class="summary-card">
          <h2 class="summary-title">Order Summary</h2>
          <div class="summary-lines">
            <div class="summary-line">
              <span>Items ({{ cartStore.totalItems }})</span>
              <span>${{ cartStore.totalPrice.toFixed(2) }}</span>
            </div>
            <div class="summary-line">
              <span>Service Fee</span>
              <span>$5.00</span>
            </div>
            <div class="summary-total">
              <span>Total</span>
              <span class="total-price"
                >${{ (cartStore.totalPrice + 5).toFixed(2) }}</span
              >
            </div>
          </div>
          <button @click="router.push('/checkout')" class="checkout-btn">
            Proceed to Checkout
          </button>
          <NuxtLink to="/tickets" class="continue-link"
            >Continue Shopping</NuxtLink
          >
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ShoppingCartIcon, TrashIcon } from "@heroicons/vue/24/outline";
const router = useRouter();
const config = useRuntimeConfig();
const cartStore = useCartStore();

const getImageUrl = (image) => {
  if (!image) return "/placeholder-ticket.svg";
  if (image.startsWith("http")) return image;
  const baseUrl = config.public.apiBase.replace("/api", "");
  return `${baseUrl}${image}`;
};

const handleImageError = (e) => {
  e.target.src = "/placeholder-ticket.svg";
};
</script>

<style scoped>
.cart-page {
  max-width: 72rem;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
.page-title {
  font-size: 1.875rem;
  font-weight: bold;
  color: #111827;
}
.empty-cart {
  text-align: center;
  padding: 3rem;
  background-color: white;
  border-radius: 1rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}
.empty-icon {
  width: 6rem;
  height: 6rem;
  color: #d1d5db;
  margin: 0 auto 1rem;
}
.empty-text {
  color: #6b7280;
  font-size: 1.125rem;
  margin-bottom: 1rem;
}
.browse-btn {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  background-color: #9333ea;
  color: white;
  border-radius: 0.5rem;
  transition: background-color 0.3s;
}
.browse-btn:hover {
  background-color: #7c3aed;
}
.cart-grid {
  display: grid;
  gap: 1.5rem;
}
@media (min-width: 1024px) {
  .cart-grid {
    grid-template-columns: 2fr 1fr;
  }
}
.cart-items {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.cart-item {
  background-color: white;
  border-radius: 0.75rem;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  display: flex;
  align-items: center;
  gap: 1rem;
  transition: box-shadow 0.3s;
}
.cart-item:hover {
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}
.item-image {
  width: 6rem;
  height: 6rem;
  object-fit: cover;
  border-radius: 0.5rem;
}
.item-info {
  flex: 1;
}
.item-title {
  font-weight: bold;
  font-size: 1.125rem;
  color: #111827;
}
.item-price {
  color: #9333ea;
  font-weight: 600;
}
.item-quantity {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}
.qty-btn {
  width: 2rem;
  height: 2rem;
  background-color: #e5e7eb;
  border-radius: 0.5rem;
  transition: background-color 0.3s;
}
.qty-btn:hover {
  background-color: #d1d5db;
}
.qty-display {
  width: 3rem;
  text-align: center;
  font-weight: 600;
}
.remove-btn {
  padding: 0.5rem;
  color: #dc2626;
  border-radius: 0.5rem;
  transition: background-color 0.3s;
}
.remove-btn:hover {
  background-color: #fef2f2;
}
.trash-icon {
  width: 1.5rem;
  height: 1.5rem;
}
.order-summary {
  position: sticky;
  top: 1.5rem;
}
.summary-card {
  background-color: white;
  border-radius: 0.75rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.summary-title {
  font-size: 1.25rem;
  font-weight: bold;
  color: #111827;
}
.summary-lines {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  color: #374151;
}
.summary-line {
  display: flex;
  justify-content: space-between;
}
.summary-total {
  display: flex;
  justify-content: space-between;
  font-weight: bold;
  font-size: 1.125rem;
  border-top: 1px solid #e5e7eb;
  padding-top: 0.5rem;
}
.total-price {
  color: #9333ea;
}
.checkout-btn {
  width: 100%;
  padding: 0.75rem;
  background: linear-gradient(to right, #9333ea, #4f46e5);
  color: white;
  border-radius: 0.5rem;
  font-weight: 600;
  transition: all 0.3s;
}
.checkout-btn:hover {
  background: linear-gradient(to right, #7c3aed, #4338ca);
  transform: scale(1.02);
}
.continue-link {
  display: block;
  text-align: center;
  color: #9333ea;
  font-weight: 600;
  transition: color 0.3s;
}
.continue-link:hover {
  color: #7c3aed;
}
</style>
