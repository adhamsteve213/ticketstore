<template>
  <div v-if="loading" class="loading-container">
    <div class="skeleton-image"></div>
    <div class="skeleton-details"></div>
  </div>

  <div v-else-if="ticket" class="ticket-detail">
    <div class="detail-grid">
      <div class="image-section">
        <img
          :src="imageUrl"
          :alt="ticket.title"
          class="ticket-image"
          @error="handleImageError"
        />
        <button @click="toggleWishlist" class="wishlist-btn">
          <HeartIcon
            :class="[
              'wishlist-icon',
              wishlistStore.isInWishlist(ticket.id) ? 'wishlisted' : '',
            ]"
          />
        </button>
      </div>

      <div class="info-section">
        <div class="title-section">
          <h1 class="ticket-title">{{ ticket.title }}</h1>
          <span
            :class="[
              'availability-badge',
              ticket.available ? 'available' : 'soldout',
            ]"
          >
            {{ ticket.available ? "Available" : "Sold Out" }}
          </span>
        </div>

        <div class="ticket-price">${{ ticket.price }}</div>

        <p class="ticket-desc">{{ ticket.description }}</p>

        <div class="quantity-section">
          <button @click="decrementQuantity" class="qty-btn">-</button>
          <span class="qty-display">{{ quantity }}</span>
          <button @click="incrementQuantity" class="qty-btn">+</button>
        </div>

        <button
          @click="addToCart"
          :disabled="!ticket.available"
          class="add-cart-btn"
        >
          <ShoppingCartIcon class="cart-icon" />
          <span>{{ ticket.available ? "Add to Cart" : "Out of Stock" }}</span>
        </button>

        <button @click="router.push('/tickets')" class="back-btn">
          Back to Tickets
        </button>
      </div>
    </div>

    <div class="details-card">
      <h2 class="details-title">Ticket Details</h2>
      <div class="details-grid">
        <div class="detail-item">
          <span class="detail-label">Event:</span>
          <span>{{ ticket.title }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Price:</span>
          <span class="detail-price">${{ ticket.price }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { HeartIcon, ShoppingCartIcon } from "@heroicons/vue/24/outline";

const route = useRoute();
const router = useRouter();
const config = useRuntimeConfig();
const cartStore = useCartStore();
const wishlistStore = useWishlistStore();

const loading = ref(true);
const ticket = ref(null);
const quantity = ref(1);

// Compute full image URL
const imageUrl = computed(() => {
  if (!ticket.value?.image) return "/placeholder-ticket.svg";
  if (ticket.value.image.startsWith("http")) return ticket.value.image;
  const baseUrl = config.public.apiBase.replace("/api", "");
  return `${baseUrl}${ticket.value.image}`;
});

const handleImageError = (e) => {
  e.target.src = "/placeholder-ticket.svg";
};

const incrementQuantity = () => quantity.value++;
const decrementQuantity = () => {
  if (quantity.value > 1) quantity.value--;
};

const addToCart = () => {
  if (ticket.value?.available) {
    for (let i = 0; i < quantity.value; i++) cartStore.addItem(ticket.value);
    router.push("/cart");
  }
};

const toggleWishlist = () => {
  if (ticket.value) wishlistStore.toggleItem(ticket.value);
};

onMounted(async () => {
  try {
    const data = await $fetch(
      `${config.public.apiBase}/tickets/${route.params.id}/`
    );
    ticket.value = data;
  } catch (error) {
    console.error("Failed to load ticket:", error);
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped>
.loading-container {
  max-width: 56rem;
  margin: 0 auto;
}
.skeleton-image {
  height: 24rem;
  background: linear-gradient(90deg, #e5e7eb 25%, #f3f4f6 50%, #e5e7eb 75%);
  background-size: 200% 100%;
  border-radius: 1rem;
  margin-bottom: 1.5rem;
  animation: shimmer 1.5s infinite;
}
.skeleton-details {
  height: 8rem;
  background: linear-gradient(90deg, #e5e7eb 25%, #f3f4f6 50%, #e5e7eb 75%);
  background-size: 200% 100%;
  border-radius: 0.75rem;
  animation: shimmer 1.5s infinite;
}
@keyframes shimmer {
  0% {
    background-position: -200% 0;
  }
  100% {
    background-position: 200% 0;
  }
}
.ticket-detail {
  max-width: 56rem;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 2rem;
}
.detail-grid {
  display: grid;
  gap: 2rem;
}
@media (min-width: 768px) {
  .detail-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
.image-section {
  position: relative;
}
.ticket-image {
  width: 100%;
  height: 24rem;
  object-fit: cover;
  border-radius: 1rem;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  transition: transform 0.3s;
}
.image-section:hover .ticket-image {
  transform: scale(1.02);
}
.wishlist-btn {
  position: absolute;
  top: 1rem;
  right: 1rem;
  padding: 0.75rem;
  background-color: white;
  border-radius: 50%;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s;
}
.wishlist-btn:hover {
  transform: scale(1.1);
}
.wishlist-icon {
  width: 2rem;
  height: 2rem;
  color: #9ca3af;
}
.wishlisted {
  color: #ef4444;
  fill: currentColor;
}
.info-section {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
.title-section {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}
.ticket-title {
  font-size: 2.25rem;
  font-weight: bold;
  color: #111827;
}
.availability-badge {
  display: inline-block;
  padding: 0.25rem 1rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  font-weight: 600;
  width: fit-content;
}
.available {
  background-color: #dcfce7;
  color: #166534;
}
.soldout {
  background-color: #fee2e2;
  color: #991b1b;
}
.ticket-price {
  font-size: 2.25rem;
  font-weight: bold;
  color: #9333ea;
}
.ticket-desc {
  color: #374151;
  line-height: 1.7;
}
.quantity-section {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}
.qty-btn {
  width: 2.5rem;
  height: 2.5rem;
  background-color: #e5e7eb;
  border-radius: 0.5rem;
  font-size: 1.25rem;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background-color 0.3s;
}
.qty-btn:hover {
  background-color: #d1d5db;
}
.qty-display {
  font-size: 1.5rem;
  font-weight: 600;
  width: 3rem;
  text-align: center;
}
.add-cart-btn {
  width: 100%;
  padding: 1rem;
  background: linear-gradient(to right, #9333ea, #4f46e5);
  color: white;
  border-radius: 0.75rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  transition: all 0.3s;
}
.add-cart-btn:hover:not(:disabled) {
  background: linear-gradient(to right, #7c3aed, #4338ca);
  transform: scale(1.02);
}
.add-cart-btn:disabled {
  background: linear-gradient(to right, #9ca3af, #9ca3af);
  cursor: not-allowed;
}
.cart-icon {
  width: 1.5rem;
  height: 1.5rem;
}
.back-btn {
  width: 100%;
  padding: 1rem;
  border: 2px solid #9333ea;
  color: #9333ea;
  border-radius: 0.75rem;
  font-weight: 600;
  transition: background-color 0.3s;
}
.back-btn:hover {
  background-color: #faf5ff;
}
.details-card {
  background-color: white;
  padding: 2rem;
  border-radius: 1rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}
.details-title {
  font-size: 1.5rem;
  font-weight: bold;
  color: #111827;
  margin-bottom: 1rem;
}
.details-grid {
  display: grid;
  gap: 1rem;
}
@media (min-width: 768px) {
  .details-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
.detail-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #374151;
}
.detail-label {
  font-weight: 600;
}
.detail-price {
  color: #9333ea;
  font-weight: bold;
}
</style>
