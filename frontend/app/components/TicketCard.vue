<template>
  <div class="ticket-card" @click="$emit('click')">
    <div class="card-image-wrapper">
      <img
        :src="imageUrl"
        :alt="ticket.title"
        class="card-image"
        @error="handleImageError"
      />
      <button @click.stop="toggleWishlist" class="wishlist-btn">
        <HeartIcon
          :class="[
            'wishlist-icon',
            wishlistStore.isInWishlist(ticket.id) ? 'wishlisted' : '',
          ]"
        />
      </button>
    </div>

    <div class="card-content">
      <h3 class="card-title">{{ ticket.title }}</h3>
      <p class="card-desc">{{ ticket.description }}</p>

      <div class="card-footer">
        <span class="card-price">${{ ticket.price }}</span>
        <button @click.stop="addToCart" class="add-cart-btn">
          <ShoppingCartIcon class="cart-icon" />
          <span>Add to Cart</span>
        </button>
      </div>

      <div v-if="!ticket.available" class="out-of-stock">Out of Stock</div>
    </div>
  </div>
</template>

<script setup>
import { HeartIcon, ShoppingCartIcon } from "@heroicons/vue/24/outline";

const props = defineProps({
  ticket: {
    type: Object,
    required: true,
  },
});

const emit = defineEmits(["click"]);
const config = useRuntimeConfig();
const cartStore = useCartStore();
const wishlistStore = useWishlistStore();

// Compute full image URL
const imageUrl = computed(() => {
  if (!props.ticket.image) return "/placeholder-ticket.svg";
  // If image is already a full URL, use it directly
  if (props.ticket.image.startsWith("http")) return props.ticket.image;
  // Otherwise, prepend the API base URL (without /api)
  const baseUrl = config.public.apiBase.replace("/api", "");
  return `${baseUrl}${props.ticket.image}`;
});

const handleImageError = (e) => {
  e.target.src = "/placeholder-ticket.svg";
};

const addToCart = () => {
  if (props.ticket.available) {
    cartStore.addItem(props.ticket);
  }
};

const toggleWishlist = () => {
  wishlistStore.toggleItem(props.ticket);
};
</script>

<style scoped>
.ticket-card {
  background-color: white;
  border-radius: 0.75rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  cursor: pointer;
  transition: all 0.3s;
  transform-style: preserve-3d;
}

.ticket-card:hover {
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  transform: translateY(-10px) rotateX(2deg) rotateY(2deg);
}

.card-image-wrapper {
  position: relative;
  height: 12rem;
  overflow: hidden;
}

.card-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s;
}

.ticket-card:hover .card-image {
  transform: scale(1.1);
}

.wishlist-btn {
  position: absolute;
  top: 0.5rem;
  right: 0.5rem;
  padding: 0.5rem;
  background-color: white;
  border-radius: 50%;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s;
}

.wishlist-btn:hover {
  transform: scale(1.1);
}

.wishlist-icon {
  width: 1.5rem;
  height: 1.5rem;
  color: #9ca3af;
}

.wishlisted {
  color: #ef4444;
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
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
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

.add-cart-btn {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  background: linear-gradient(to right, #9333ea, #4f46e5);
  color: white;
  border-radius: 0.5rem;
  transition: all 0.3s;
}

.add-cart-btn:hover {
  background: linear-gradient(to right, #7c3aed, #4338ca);
  transform: scale(1.05);
}

.cart-icon {
  width: 1.25rem;
  height: 1.25rem;
}

.out-of-stock {
  margin-top: 0.5rem;
  color: #dc2626;
  font-size: 0.875rem;
  font-weight: 600;
}
</style>
