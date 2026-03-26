<template>
  <div class="orders-page">
    <h1 class="page-title">My Orders</h1>

    <div v-if="!authStore.isAuthenticated" class="empty-state">
      <p class="empty-text">Please login to view your orders</p>
    </div>

    <div v-else-if="loading" class="loading-state">
      <div v-for="i in 3" :key="i" class="skeleton-card"></div>
    </div>

    <div v-else-if="orders.length === 0" class="empty-state">
      <ClipboardDocumentListIcon class="empty-icon" />
      <p class="empty-text">No orders yet</p>
    </div>

    <div v-else class="orders-list">
      <div v-for="order in orders" :key="order.id" class="order-card">
        <div class="order-header">
          <div>
            <h3 class="order-id">Order #{{ order.id }}</h3>
            <p class="order-date">{{ formatDate(order.created_at) }}</p>
          </div>
          <span
            :class="[
              'payment-badge',
              order.payment_method === 'credit_card'
                ? 'card-badge'
                : 'cash-badge',
            ]"
          >
            {{ formatPaymentMethod(order.payment_method) }}
          </span>
        </div>
        <div class="order-details">
          <p class="detail-line">
            <span class="detail-label">Delivery Address:</span>
            {{ order.Address }}, {{ order.City }}
          </p>
          <p class="detail-line">
            <span class="detail-label">Phone:</span> {{ order.PhoneNumber }}
          </p>
        </div>
        <div class="order-footer">
          <span class="footer-label">Total Amount</span>
          <span class="order-total">${{ order.total_price }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ClipboardDocumentListIcon } from "@heroicons/vue/24/outline";
const { apiFetch } = useApi();
const authStore = useAuthStore();
const loading = ref(true);
const orders = ref([]);

const formatDate = (dateString) =>
  new Date(dateString).toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
  });

const formatPaymentMethod = (method) => {
  if (method === "credit_card" || method === "stripe") return "💳 Credit Card";
  if (method === "cash") return "💵 Cash on Delivery";
  return method;
};

onMounted(async () => {
  if (authStore.isAuthenticated) {
    try {
      const data = await apiFetch("/orders/");
      orders.value = data.results || data;
    } catch (error) {
      console.error("Failed to load orders:", error);
    } finally {
      loading.value = false;
    }
  } else {
    loading.value = false;
  }
});
</script>

<style scoped>
.orders-page {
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
}
.loading-state {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.skeleton-card {
  height: 10rem;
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
.orders-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.order-card {
  background-color: white;
  border-radius: 0.75rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  transition: box-shadow 0.3s;
}
.order-card:hover {
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
}
.order-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}
.order-id {
  font-size: 1.125rem;
  font-weight: bold;
  color: #111827;
}
.order-date {
  font-size: 0.875rem;
  color: #6b7280;
}
.payment-badge {
  padding: 0.25rem 1rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  font-weight: 600;
}
.card-badge {
  background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
  color: #4338ca;
}
.cash-badge {
  background-color: #dcfce7;
  color: #166534;
}
.order-details {
  border-top: 1px solid #e5e7eb;
  padding-top: 1rem;
}
.detail-line {
  font-size: 0.875rem;
  color: #374151;
  margin-bottom: 0.5rem;
}
.detail-label {
  font-weight: 600;
}
.order-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid #e5e7eb;
}
.footer-label {
  color: #374151;
}
.order-total {
  font-size: 1.5rem;
  font-weight: bold;
  color: #9333ea;
}
</style>
