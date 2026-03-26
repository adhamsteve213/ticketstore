<template>
  <div class="wishlist-page">
    <h1 class="page-title">My Wishlist</h1>

    <div v-if="wishlistStore.items.length === 0" class="empty-state">
      <HeartIcon class="empty-icon" />
      <p class="empty-text">Your wishlist is empty</p>
      <NuxtLink to="/tickets" class="browse-btn">Browse Tickets</NuxtLink>
    </div>

    <div v-else class="wishlist-grid">
      <div
        v-for="ticket in wishlistStore.items"
        :key="ticket.id"
        class="wishlist-card"
      >
        <div class="card-image-wrapper">
          <img
            :src="getImageUrl(ticket.image)"
            :alt="ticket.title"
            class="card-image"
            @error="handleImageError"
          />
          <button
            @click="wishlistStore.removeItem(ticket.id)"
            class="remove-btn"
          >
            <HeartIcon class="heart-icon filled" />
          </button>
        </div>
        <div class="card-content">
          <h3 class="card-title">{{ ticket.title }}</h3>
          <p class="card-desc">{{ ticket.description }}</p>
          <div class="card-footer">
            <span class="card-price">${{ ticket.price }}</span>
            <button @click="addToCart(ticket)" class="add-btn">
              Add to Cart
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { HeartIcon } from "@heroicons/vue/24/outline";
const config = useRuntimeConfig();
const wishlistStore = useWishlistStore();
const cartStore = useCartStore();
const addToCart = (ticket) => cartStore.addItem(ticket);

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
.wishlist-page {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
.page-title {
  font-size: 1.875rem;
  font-weight: bold;
  color: #111827;
}
.empty-state {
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
.wishlist-grid {
  display: grid;
  grid-template-columns: repeat(1, 1fr);
  gap: 1.5rem;
}
@media (min-width: 768px) {
  .wishlist-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
@media (min-width: 1024px) {
  .wishlist-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
.wishlist-card {
  background-color: white;
  border-radius: 0.75rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  transition: box-shadow 0.3s;
}
.wishlist-card:hover {
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
}
.card-image-wrapper {
  position: relative;
  height: 12rem;
}
.card-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.remove-btn {
  position: absolute;
  top: 0.5rem;
  right: 0.5rem;
  padding: 0.5rem;
  background-color: white;
  border-radius: 50%;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s;
}
.remove-btn:hover {
  transform: scale(1.1);
}
.heart-icon {
  width: 1.5rem;
  height: 1.5rem;
  color: #ef4444;
}
.filled {
  fill: currentColor;
}
.card-content {
  padding: 1rem;
}
.card-title {
  font-weight: bold;
  font-size: 1.125rem;
  color: #111827;
  margin-bottom: 0.5rem;
}
.card-desc {
  color: #4b5563;
  font-size: 0.875rem;
  margin-bottom: 0.75rem;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.card-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.card-price {
  font-size: 1.5rem;
  font-weight: bold;
  color: #9333ea;
}
.add-btn {
  padding: 0.5rem 1rem;
  background-color: #9333ea;
  color: white;
  border-radius: 0.5rem;
  transition: background-color 0.3s;
}
.add-btn:hover {
  background-color: #7c3aed;
}
</style>
