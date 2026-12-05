
<script setup>
import { useRouter } from 'vue-router'
import {
  LayoutDashboard,
  Globe2,
  Users,
  Plane,
  Hotel,
  LogOut,
  Menu,
  X
} from 'lucide-vue-next'
import { ref } from 'vue'
import { logout } from '../services/auth'

const router = useRouter()
const menuOpen = ref(false)

const navigation = [
  { title: 'Обзор', to: '/admin', icon: LayoutDashboard },
  { title: 'Страны', to: '/admin/countries', icon: Globe2 },
  { title: 'Клиенты', to: '/admin/clients', icon: Users },
  { title: 'Туры', to: '/admin/tours', icon: Plane },
  { title: 'Отели и номера', to: '/admin/hotels', icon: Hotel }
]

function handleLogout() {
  logout()
  router.push('/')
}
</script>

<template>
  <div class="admin-layout">
    <aside class="admin-sidebar" :class="{ 'sidebar-open': menuOpen }">
      <router-link to="/" class="admin-logo">
        <span class="admin-logo-icon"><Plane :size="22" /></span>
        <span>
          <strong>КомфортОтдых</strong>
          <small>ПАНЕЛЬ УПРАВЛЕНИЯ</small>
        </span>
      </router-link>

      <div class="sidebar-caption">МЕНЮ</div>

      <nav class="admin-navigation">
        <router-link
          v-for="item in navigation"
          :key="item.to"
          :to="item.to"
          class="admin-nav-link"
          :class="{ 'exact-link': item.to === '/admin' }"
          @click="menuOpen = false"
        >
          <component :is="item.icon" :size="19" />
          <span>{{ item.title }}</span>
        </router-link>
      </nav>

      <div class="sidebar-bottom">
        <router-link to="/" class="back-to-site">
          Перейти на сайт
        </router-link>

        <button class="logout-button" @click="handleLogout">
          <LogOut :size="18" />
          Выйти из аккаунта
        </button>
      </div>
    </aside>

    <div
      v-if="menuOpen"
      class="sidebar-overlay"
      @click="menuOpen = false"
    />

    <main class="admin-main">
      <header class="admin-topbar">
        <button class="admin-menu-button" @click="menuOpen = !menuOpen">
          <X v-if="menuOpen" :size="22" />
          <Menu v-else :size="22" />
        </button>

        <div>
          <span class="topbar-label">КОМФОРТ ОТДЫХ</span>
          <strong>Система управления туристической компанией</strong>
        </div>

        <div class="admin-user">
          <span class="user-avatar">КО</span>
          <span>Администратор</span>
        </div>
      </header>

      <section class="admin-content">
        <router-view />
      </section>
    </main>
  </div>
</template>

<style scoped>
.admin-layout {
  min-height: 100vh;
  display: flex;
  background: #f7f6f3;
  color: #34332f;
}

.admin-sidebar {
  width: 255px;
  min-height: 100vh;
  background: #fff;
  border-right: 1px solid #eae7e1;
  padding: 28px 18px 20px;
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
  z-index: 20;
}

.admin-logo {
  display: flex;
  align-items: center;
  gap: 12px;
  color: inherit;
  text-decoration: none;
  padding: 0 8px 32px;
}

.admin-logo-icon {
  width: 42px;
  height: 42px;
  border-radius: 13px;
  display: grid;
  place-items: center;
  color: #fff;
  background: #bd7965;
}

.admin-logo strong,
.admin-logo small {
  display: block;
}

.admin-logo strong {
  font-size: 16px;
}

.admin-logo small {
  margin-top: 5px;
  color: #99938b;
  font-size: 9px;
  letter-spacing: 1px;
}

.sidebar-caption {
  padding: 0 12px;
  margin-bottom: 12px;
  color: #aaa39a;
  font-size: 10px;
  letter-spacing: 1.4px;
}

.admin-navigation {
  display: grid;
  gap: 6px;
}

.admin-nav-link {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  border-radius: 9px;
  color: #77736d;
  text-decoration: none;
  font-size: 14px;
  transition: .2s;
}

.admin-nav-link:hover,
.admin-nav-link.router-link-active {
  color: #a45f4d;
  background: #f8efeb;
}

.admin-nav-link.exact-link.router-link-active:not(:first-child) {
  color: #77736d;
  background: transparent;
}

.sidebar-bottom {
  margin-top: auto;
  display: grid;
  gap: 10px;
  padding: 20px 8px 0;
}

.back-to-site {
  color: #a45f4d;
  text-decoration: none;
  font-size: 13px;
  padding: 8px 4px;
}

.logout-button {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 11px 4px;
  border: 0;
  background: transparent;
  color: #77736d;
  cursor: pointer;
  text-align: left;
  font: inherit;
  font-size: 13px;
}

.admin-main {
  min-width: 0;
  flex: 1;
}

.admin-topbar {
  height: 76px;
  padding: 0 38px;
  background: #fff;
  border-bottom: 1px solid #eae7e1;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.admin-topbar strong,
.topbar-label {
  display: block;
}

.admin-topbar strong {
  font-size: 13px;
  font-weight: 500;
}

.topbar-label {
  margin-bottom: 5px;
  color: #a45f4d;
  font-size: 9px;
  letter-spacing: 1.5px;
}

.admin-user {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #77736d;
  font-size: 13px;
}

.user-avatar {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  color: #a45f4d;
  background: #f8efeb;
  font-size: 11px;
  font-weight: 600;
}

.admin-content {
  max-width: 1400px;
  margin: 0 auto;
  padding: 38px;
}

.admin-menu-button,
.sidebar-overlay {
  display: none;
}

@media (max-width: 800px) {
  .admin-sidebar {
    position: fixed;
    top: 0;
    bottom: 0;
    left: 0;
    transform: translateX(-100%);
    transition: transform .25s;
  }

  .admin-sidebar.sidebar-open {
    transform: translateX(0);
  }

  .sidebar-overlay {
    display: block;
    position: fixed;
    inset: 0;
    z-index: 10;
    background: #0006;
  }

  .admin-menu-button {
    display: grid;
    place-items: center;
    border: 0;
    background: transparent;
    color: #555;
    cursor: pointer;
  }

  .admin-topbar {
    height: 68px;
    padding: 0 18px;
  }

  .admin-topbar strong {
    display: none;
  }

  .admin-user {
    font-size: 0;
  }

  .admin-content {
    padding: 24px 18px;
  }
}
</style>
