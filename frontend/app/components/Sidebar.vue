<template>
  <aside :class="['sidebar', { collapsed: isCollapsed }]">
    <div class="sidebar-header">
      <h1 v-if="!isCollapsed" class="logo">🎫 TicketStore</h1>
      <h1 v-else class="logo-mini">🎫</h1>
      <button @click="toggleSidebar" class="toggle-btn">
        <ChevronLeftIcon v-if="!isCollapsed" class="toggle-icon" />
        <ChevronRightIcon v-else class="toggle-icon" />
      </button>
    </div>

    <nav class="sidebar-nav">
      <NuxtLink
        v-for="item in menuItems"
        :key="item.path"
        :to="item.path"
        class="nav-item"
        active-class="nav-item-active"
        :title="isCollapsed ? item.name : ''"
      >
        <component :is="item.icon" class="nav-icon" />
        <span v-if="!isCollapsed" class="nav-text">{{ item.name }}</span>
      </NuxtLink>
    </nav>

    <div class="sidebar-footer">
      <div v-if="authStore.isAuthenticated" class="user-section">
        <p v-if="!isCollapsed" class="username">
          {{ authStore.user?.username }}
        </p>
        <button @click="authStore.logout()" class="btn-logout">
          <span v-if="!isCollapsed">Logout</span>
          <ArrowRightOnRectangleIcon v-else class="logout-icon" />
        </button>
      </div>
      <button v-else @click="toggleAuth" class="btn-login">
        <span v-if="!isCollapsed">Login / Sign Up</span>
        <UserIcon v-else class="login-icon" />
      </button>
    </div>
  </aside>
</template>

<script setup>
import {
  HomeIcon,
  TicketIcon,
  ShoppingCartIcon,
  HeartIcon,
  ClipboardDocumentListIcon,
  PhoneIcon,
  InformationCircleIcon,
  ChevronLeftIcon,
  ChevronRightIcon,
  ArrowRightOnRectangleIcon,
  UserIcon,
} from "@heroicons/vue/24/outline";

const authStore = useAuthStore();
const toggleAuth = inject("toggleAuthModal");

const isCollapsed = ref(false);

const toggleSidebar = () => {
  isCollapsed.value = !isCollapsed.value;
};

// Provide the collapsed state to parent
const emit = defineEmits(["toggle"]);
watch(isCollapsed, (val) => {
  emit("toggle", val);
});

const menuItems = [
  { name: "Home", path: "/", icon: HomeIcon },
  { name: "Tickets", path: "/tickets", icon: TicketIcon },
  { name: "Cart", path: "/cart", icon: ShoppingCartIcon },
  { name: "Wishlist", path: "/wishlist", icon: HeartIcon },
  { name: "Orders", path: "/orders", icon: ClipboardDocumentListIcon },
  { name: "Contact", path: "/contact", icon: PhoneIcon },
  { name: "About", path: "/about", icon: InformationCircleIcon },
];
</script>

<style scoped>
.sidebar {
  width: 16rem;
  background: linear-gradient(to bottom, #581c87, #6b21a8, #312e81);
  color: white;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  display: flex;
  flex-direction: column;
  transition: width 0.3s ease;
}

.sidebar.collapsed {
  width: 4.5rem;
}

.sidebar-header {
  padding: 1.5rem;
  border-bottom: 1px solid #7c3aed;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
}

.logo {
  font-size: 1.5rem;
  font-weight: bold;
  background: linear-gradient(to right, #e9d5ff, #fbcfe8);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  white-space: nowrap;
}

.logo-mini {
  font-size: 1.5rem;
}

.toggle-btn {
  padding: 0.25rem;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 0.375rem;
  transition: background-color 0.3s;
  flex-shrink: 0;
}

.toggle-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.toggle-icon {
  width: 1.25rem;
  height: 1.25rem;
  color: white;
}

.sidebar-nav {
  flex: 1;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  overflow-y: auto;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  border-radius: 0.5rem;
  transition: all 0.3s;
  color: white;
  white-space: nowrap;
}

.sidebar.collapsed .nav-item {
  justify-content: center;
  padding: 0.75rem;
}

.nav-item:hover {
  background-color: #7c3aed;
  transform: translateX(0.25rem);
}

.sidebar.collapsed .nav-item:hover {
  transform: scale(1.05);
}

.nav-item-active {
  background-color: #7c3aed;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

.nav-icon {
  width: 1.5rem;
  height: 1.5rem;
  transition: transform 0.3s;
  flex-shrink: 0;
}

.nav-item:hover .nav-icon {
  transform: scale(1.1);
}

.nav-text {
  font-weight: 500;
}

.sidebar-footer {
  padding: 1rem;
  border-top: 1px solid #7c3aed;
}

.user-section {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.username {
  font-size: 0.875rem;
  color: #e9d5ff;
}

.btn-logout {
  width: 100%;
  padding: 0.5rem 1rem;
  background-color: #dc2626;
  border-radius: 0.5rem;
  color: white;
  transition: background-color 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-logout:hover {
  background-color: #b91c1c;
}

.logout-icon,
.login-icon {
  width: 1.25rem;
  height: 1.25rem;
}

.btn-login {
  width: 100%;
  padding: 0.5rem 1rem;
  background-color: #9333ea;
  border-radius: 0.5rem;
  color: white;
  transition: background-color 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-login:hover {
  background-color: #a855f7;
}
</style>
