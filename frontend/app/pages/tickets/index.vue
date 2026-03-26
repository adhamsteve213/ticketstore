<template>
  <div class="tickets-page">
    <div class="page-header">
      <h1 class="page-title">All Tickets</h1>
      <div class="filter-section">
        <select v-model="sortBy" class="sort-select">
          <option value="">Sort By</option>
          <option value="price">Price: Low to High</option>
          <option value="-price">Price: High to Low</option>
          <option value="title">Name: A-Z</option>
        </select>
      </div>
    </div>

    <div v-if="loading" class="tickets-grid">
      <div v-for="i in 9" :key="i" class="skeleton-card"></div>
    </div>

    <div v-else-if="tickets.length === 0" class="empty-state">
      <p class="empty-text">No tickets found</p>
    </div>

    <div v-else class="tickets-grid">
      <TicketCard
        v-for="ticket in tickets"
        :key="ticket.id"
        :ticket="ticket"
        @click="goToTicket(ticket.id)"
      />
    </div>

    <!-- Pagination -->
    <div v-if="totalPages > 1" class="pagination">
      <button
        @click="changePage(currentPage - 1)"
        :disabled="currentPage === 1"
        class="page-btn"
      >
        Previous
      </button>

      <span class="page-info">Page {{ currentPage }} of {{ totalPages }}</span>

      <button
        @click="changePage(currentPage + 1)"
        :disabled="currentPage === totalPages"
        class="page-btn"
      >
        Next
      </button>
    </div>
  </div>
</template>

<script setup>
const router = useRouter();
const route = useRoute();
const config = useRuntimeConfig();

const loading = ref(true);
const tickets = ref([]);
const currentPage = ref(1);
const totalPages = ref(1);
const sortBy = ref("");

const loadTickets = async () => {
  loading.value = true;
  try {
    const params = new URLSearchParams({
      page: currentPage.value,
      page_size: 9,
    });

    if (route.query.search) {
      params.append("search", route.query.search);
    }

    if (sortBy.value) {
      params.append("ordering", sortBy.value);
    }

    const data = await $fetch(`${config.public.apiBase}/tickets/?${params}`);
    tickets.value = data.results || data;
    if (data.count) {
      totalPages.value = Math.ceil(data.count / 9);
    }
  } catch (error) {
    console.error("Failed to load tickets:", error);
  } finally {
    loading.value = false;
  }
};

const changePage = (page) => {
  currentPage.value = page;
  loadTickets();
  window.scrollTo({ top: 0, behavior: "smooth" });
};

const goToTicket = (id) => {
  router.push(`/tickets/${id}`);
};

watch([() => route.query.search, sortBy], () => {
  currentPage.value = 1;
  loadTickets();
});

onMounted(() => {
  loadTickets();
});
</script>

<style scoped>
.tickets-page {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.page-title {
  font-size: 1.875rem;
  font-weight: bold;
  color: #111827;
}

.filter-section {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.sort-select {
  padding: 0.5rem 1rem;
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  background-color: white;
  cursor: pointer;
}

.sort-select:focus {
  outline: none;
  box-shadow: 0 0 0 2px #a855f7;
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

.empty-state {
  text-align: center;
  padding: 3rem;
}

.empty-text {
  color: #6b7280;
  font-size: 1.125rem;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 0.5rem;
  margin-top: 2rem;
}

.page-btn {
  padding: 0.5rem 1rem;
  background-color: #9333ea;
  color: white;
  border-radius: 0.5rem;
  transition: background-color 0.3s;
}

.page-btn:hover:not(:disabled) {
  background-color: #7c3aed;
}

.page-btn:disabled {
  background-color: #d1d5db;
  cursor: not-allowed;
}

.page-info {
  padding: 0.5rem 1rem;
}
</style>
