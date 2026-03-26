<template>
  <div class="modal-overlay" @click.self="$emit('close')">
    <div class="modal-content">
      <div class="modal-header">
        <h2 class="modal-title">
          {{ isLogin ? "Welcome Back" : "Create Account" }}
        </h2>
        <button @click="$emit('close')" class="close-btn">
          <XMarkIcon class="close-icon" />
        </button>
      </div>

      <div class="tab-container">
        <button
          @click="isLogin = true"
          :class="['tab-btn', isLogin ? 'tab-active' : '']"
        >
          Login
        </button>
        <button
          @click="isLogin = false"
          :class="['tab-btn', !isLogin ? 'tab-active' : '']"
        >
          Sign Up
        </button>
      </div>

      <form @submit.prevent="handleSubmit" class="form">
        <div v-if="!isLogin" class="form-group">
          <label class="label">Email</label>
          <input v-model="form.email" type="email" class="input" required />
        </div>

        <div class="form-group">
          <label class="label">Username</label>
          <input v-model="form.username" type="text" class="input" required />
        </div>

        <div class="form-group">
          <label class="label">Password</label>
          <input
            v-model="form.password"
            type="password"
            class="input"
            required
          />
        </div>

        <div v-if="error" class="error-text">{{ error }}</div>

        <button type="submit" class="submit-btn" :disabled="loading">
          {{ loading ? "Processing..." : isLogin ? "Login" : "Sign Up" }}
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { XMarkIcon } from "@heroicons/vue/24/outline";

const emit = defineEmits(["close"]);
const authStore = useAuthStore();
const isLogin = ref(true);
const loading = ref(false);
const error = ref("");

const form = reactive({
  username: "",
  email: "",
  password: "",
});

const handleSubmit = async () => {
  loading.value = true;
  error.value = "";

  try {
    if (isLogin.value) {
      await authStore.login(form.username, form.password);
    } else {
      await authStore.register(form.username, form.email, form.password);
    }
    emit("close");
  } catch (e) {
    error.value = e.data?.detail || "An error occurred. Please try again.";
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  inset: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 50;
  backdrop-filter: blur(4px);
}

.modal-content {
  background-color: white;
  border-radius: 1rem;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  max-width: 28rem;
  width: 100%;
  padding: 2rem;
  animation: slideIn 0.3s ease-out;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.modal-title {
  font-size: 1.5rem;
  font-weight: bold;
  color: #111827;
}

.close-btn {
  color: #6b7280;
  transition: color 0.3s;
}

.close-btn:hover {
  color: #374151;
}

.close-icon {
  width: 1.5rem;
  height: 1.5rem;
}

.tab-container {
  display: flex;
  background-color: #f3f4f6;
  border-radius: 0.5rem;
  padding: 0.25rem;
  margin-bottom: 1.5rem;
}

.tab-btn {
  flex: 1;
  padding: 0.5rem;
  border-radius: 0.375rem;
  transition: all 0.3s;
  color: #4b5563;
}

.tab-active {
  background-color: white;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  color: #9333ea;
}

.form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.label {
  font-size: 0.875rem;
  font-weight: 500;
  color: #374151;
  margin-bottom: 0.25rem;
}

.input {
  width: 100%;
  padding: 0.5rem 1rem;
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  transition: all 0.3s;
}

.input:focus {
  outline: none;
  border-color: transparent;
  box-shadow: 0 0 0 2px #a855f7;
}

.error-text {
  color: #dc2626;
  font-size: 0.875rem;
}

.submit-btn {
  width: 100%;
  padding: 0.75rem;
  background: linear-gradient(to right, #9333ea, #4f46e5);
  color: white;
  border-radius: 0.5rem;
  font-weight: 600;
  transition: all 0.3s;
}

.submit-btn:hover {
  background: linear-gradient(to right, #7c3aed, #4338ca);
  transform: scale(1.02);
}

.submit-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
  transform: none;
}
</style>
