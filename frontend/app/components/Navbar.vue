<template>
  <nav class="navbar">
    <div class="navbar-content">
      <div class="search-wrapper">
        <div class="search-box">
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search tickets..."
            class="search-input"
            @keyup.enter="handleSearch"
          />
          <MagnifyingGlassIcon class="search-icon" />
        </div>
      </div>

      <div class="action-buttons">
        <NuxtLink to="/cart" class="icon-btn">
          <ShoppingCartIcon class="icon cart-icon" />
          <span v-if="cartStore.totalItems > 0" class="badge cart-badge">
            {{ cartStore.totalItems }}
          </span>
        </NuxtLink>

        <NuxtLink to="/wishlist" class="icon-btn">
          <HeartIcon class="icon wishlist-icon" />
          <span
            v-if="wishlistStore.items.length > 0"
            class="badge wishlist-badge"
          >
            {{ wishlistStore.items.length }}
          </span>
        </NuxtLink>
      </div>
    </div>
  </nav>
</template>

<script setup>
import {
  ShoppingCartIcon,
  HeartIcon,
  MagnifyingGlassIcon,
} from "@heroicons/vue/24/outline";

const cartStore = useCartStore();
const wishlistStore = useWishlistStore();
const router = useRouter();
const searchQuery = ref("");

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    router.push(`/tickets?search=${encodeURIComponent(searchQuery.value)}`);
  }
};
</script>

<style scoped>
.navbar {
  background-color: white;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}

.navbar-content {
  max-width: 80rem;
  margin: 0 auto;
  padding: 0 1rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 4rem;
}

.search-wrapper {
  flex: 1;
  display: flex;
  align-items: center;
}

.search-box {
  position: relative;
  width: 100%;
  max-width: 28rem;
}

.search-input {
  width: 100%;
  padding: 0.5rem 1rem 0.5rem 2.5rem;
  border-radius: 0.5rem;
  border: 1px solid #d1d5db;
  transition: all 0.3s;
}

.search-input:focus {
  outline: none;
  border-color: transparent;
  box-shadow: 0 0 0 2px #a855f7;
}

.search-icon {
  position: absolute;
  left: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
  width: 1.25rem;
  height: 1.25rem;
  color: #9ca3af;
}

.action-buttons {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.icon-btn {
  position: relative;
}

.icon {
  width: 1.5rem;
  height: 1.5rem;
  color: #374151;
  transition: color 0.3s;
}

.cart-icon:hover {
  color: #9333ea;
}

.wishlist-icon:hover {
  color: #dc2626;
}

.badge {
  position: absolute;
  top: -0.5rem;
  right: -0.5rem;
  width: 1.25rem;
  height: 1.25rem;
  border-radius: 50%;
  font-size: 0.75rem;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
}

.cart-badge {
  background-color: #ef4444;
  animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

.wishlist-badge {
  background-color: #a855f7;
}

@keyframes pulse {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}
</style>
