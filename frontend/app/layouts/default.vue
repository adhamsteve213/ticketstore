<template>
  <div class="app-container">
    <Sidebar />
    <div class="main-wrapper">
      <Navbar />
      <main class="main-content">
        <slot />
      </main>
      <Footer />
    </div>
    <AuthModal v-if="showAuthModal" @close="showAuthModal = false" />
  </div>
</template>

<script setup>
const showAuthModal = ref(false);

provide("toggleAuthModal", () => {
  showAuthModal.value = !showAuthModal.value;
});
</script>

<style scoped>
.app-container {
  display: flex;
  min-height: 100vh;
}

.main-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.main-content {
  flex: 1;
  padding: 1.5rem;
}
</style>
