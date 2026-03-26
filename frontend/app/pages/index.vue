<template>
  <div class="home-page">
    <!-- Hero Section -->
    <section class="hero">
      <div class="hero-content">
        <h1 class="hero-title">Welcome to TicketStore</h1>
        <p class="hero-subtitle">
          Discover amazing events and secure your tickets today!
        </p>
        <NuxtLink to="/tickets" class="hero-btn"> Browse Tickets </NuxtLink>
      </div>
      <div class="hero-blur-1"></div>
      <div class="hero-blur-2"></div>
    </section>

    <!-- Featured Tickets -->
    <section class="featured-section">
      <div class="section-header">
        <h2 class="section-title">Featured Tickets</h2>
        <NuxtLink to="/tickets" class="view-all-link">
          <span>View All</span>
          <ArrowRightIcon class="arrow-icon" />
        </NuxtLink>
      </div>

      <div v-if="loading" class="tickets-grid">
        <div v-for="i in 6" :key="i" class="skeleton-card"></div>
      </div>

      <div v-else class="tickets-grid">
        <TicketCard
          v-for="ticket in tickets"
          :key="ticket.id"
          :ticket="ticket"
          @click="goToTicket(ticket.id)"
        />
      </div>
    </section>

    <!-- Stats Section -->
    <section class="stats-section">
      <div class="stat-card stat-purple">
        <div class="stat-number">{{ stats.totalTickets }}+</div>
        <div class="stat-label">Available Tickets</div>
      </div>
      <div class="stat-card stat-pink">
        <div class="stat-number">{{ stats.happyCustomers }}K+</div>
        <div class="stat-label">Happy Customers</div>
      </div>
      <div class="stat-card stat-green">
        <div class="stat-number">{{ stats.eventsHosted }}+</div>
        <div class="stat-label">Events Hosted</div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ArrowRightIcon } from "@heroicons/vue/24/outline";

const router = useRouter();
const loading = ref(true);
const tickets = ref([]);

const stats = reactive({
  totalTickets: 500,
  happyCustomers: 50,
  eventsHosted: 1200,
});

const goToTicket = (id) => {
  router.push(`/tickets/${id}`);
};

onMounted(async () => {
  try {
    const config = useRuntimeConfig();
    const data = await $fetch(`${config.public.apiBase}/tickets/?page_size=6`);
    tickets.value = data.results || data;
  } catch (error) {
    console.error("Failed to load tickets:", error);
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped>
.home-page {
  display: flex;
  flex-direction: column;
  gap: 3rem;
}

/* Hero Section */
.hero {
  position: relative;
  background: linear-gradient(to right, #9333ea, #4f46e5, #2563eb);
  border-radius: 1rem;
  padding: 3rem;
  color: white;
  overflow: hidden;
}

.hero-content {
  position: relative;
  z-index: 10;
}

.hero-title {
  font-size: 3rem;
  font-weight: bold;
  margin-bottom: 1rem;
  animation: float 3s ease-in-out infinite;
}

@keyframes float {
  0%,
  100% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-10px);
  }
}

.hero-subtitle {
  font-size: 1.25rem;
  margin-bottom: 2rem;
}

.hero-btn {
  display: inline-block;
  padding: 1rem 2rem;
  background-color: white;
  color: #9333ea;
  border-radius: 0.5rem;
  font-weight: 600;
  transition: all 0.3s;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

.hero-btn:hover {
  background-color: #f3f4f6;
  transform: scale(1.05);
}

.hero-blur-1 {
  position: absolute;
  top: 0;
  right: 0;
  width: 16rem;
  height: 16rem;
  background-color: white;
  opacity: 0.1;
  border-radius: 50%;
  filter: blur(48px);
}

.hero-blur-2 {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 24rem;
  height: 24rem;
  background-color: #ec4899;
  opacity: 0.1;
  border-radius: 50%;
  filter: blur(48px);
}

/* Featured Section */
.featured-section {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.section-title {
  font-size: 1.875rem;
  font-weight: bold;
  color: #111827;
}

.view-all-link {
  color: #9333ea;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  transition: color 0.3s;
}

.view-all-link:hover {
  color: #7c3aed;
}

.arrow-icon {
  width: 1.25rem;
  height: 1.25rem;
}

.tickets-grid {
  display: grid;
  grid-template-columns: repeat(1, 1fr);
  gap: 1.5rem;
}

@media (min-width: 768px) {
  .tickets-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1024px) {
  .tickets-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

.skeleton-card {
  height: 20rem;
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

/* Stats Section */
.stats-section {
  display: grid;
  grid-template-columns: repeat(1, 1fr);
  gap: 1.5rem;
}

@media (min-width: 768px) {
  .stats-section {
    grid-template-columns: repeat(3, 1fr);
  }
}

.stat-card {
  padding: 2rem;
  border-radius: 1rem;
  color: white;
  text-align: center;
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: scale(1.05);
}

.stat-purple {
  background: linear-gradient(to bottom right, #a855f7, #4f46e5);
}

.stat-pink {
  background: linear-gradient(to bottom right, #ec4899, #dc2626);
}

.stat-green {
  background: linear-gradient(to bottom right, #22c55e, #0d9488);
}

.stat-number {
  font-size: 2.25rem;
  font-weight: bold;
  margin-bottom: 0.5rem;
}

.stat-label {
  font-size: 1.125rem;
}
</style>
