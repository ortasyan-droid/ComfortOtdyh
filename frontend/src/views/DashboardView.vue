<script setup>
import { computed, ref } from 'vue'
import {
  RouterLink,
  RouterView,
  useRoute,
  useRouter
} from 'vue-router'

import {
  Plane,
  Globe,
  Users,
  Hotel,
  LogOut,
  Menu,
  X,
  ChevronRight,
  UserRound
} from 'lucide-vue-next'

import {
  getUserFullName,
  logout as authLogout
} from '../services/auth'

const route = useRoute()
const router = useRouter()
const menuOpen = ref(false)

const isAdmin = computed(() => {
  return localStorage.getItem('user_role') === 'admin'
})

const navigation = [
  {
    title: 'Туры',
    path: '/admin/tours',
    icon: Plane
  },
  {
    title: 'Страны',
    path: '/admin/countries',
    icon: Globe
  },
  {
    title: 'Клиенты',
    path: '/admin/clients',
    icon: Users
  },
  {
    title: 'Отели',
    path: '/admin/hotels',
    icon: Hotel
  }
]

const currentPage = computed(() => {
  return navigation.find(item => item.path === route.path)
})

const pageTitle = computed(() => {
  return route.meta.title || currentPage.value?.title || 'Панель управления'
})

function closeMenu() {
  menuOpen.value = false
}

function logout() {
  authLogout()
  closeMenu()
  router.push('/login')
}
</script>

<template>
  <div class="admin-layout">
    <div
      v-if="menuOpen"
      class="admin-sidebar-overlay"
      @click="closeMenu"
    ></div>

    <aside
      class="admin-sidebar"
      :class="{ 'admin-sidebar-open': menuOpen }"
    >
      <div class="admin-sidebar-header">
        <RouterLink
          to="/"
          class="admin-brand"
          @click="closeMenu"
        >
          <span class="admin-brand-icon">
            <Plane :size="21" />
          </span>

          <span class="admin-brand-text">
            <strong>КомфортОтдых</strong>
            <small>ТУРИСТИЧЕСКАЯ КОМПАНИЯ</small>
          </span>
        </RouterLink>

        <button
          class="admin-mobile-close"
          type="button"
          aria-label="Закрыть меню"
          @click="closeMenu"
        >
          <X :size="20" />
        </button>
      </div>

      <div class="admin-sidebar-content">
        <p
          v-if="isAdmin"
          class="admin-menu-title"
        >
          УПРАВЛЕНИЕ
        </p>

        <nav class="admin-navigation">
          <RouterLink
            v-for="item in navigation"
            :key="item.path"
            :to="item.path"
            class="admin-nav-link"
            active-class="admin-nav-link-active"
            @click="closeMenu"
          >
            <component :is="item.icon" :size="19" />
            <span>{{ item.title }}</span>
          </RouterLink>
        </nav>

        <div class="admin-sidebar-note">
          <strong>КомфортОтдых</strong>
          Информационная система управления туристическими предложениями.
        </div>
      </div>

      <div class="admin-sidebar-footer">
        <div class="admin-profile">
          <span class="admin-profile-icon">
            <UserRound :size="19" />
          </span>

          <span class="admin-profile-text">
            <strong>{{ getUserFullName() }}</strong>
            <small>Администратор</small>
          </span>
        </div>

        <button
          class="admin-logout"
          type="button"
          @click="logout"
        >
          <LogOut :size="18" />
          Выйти из системы
        </button>
      </div>
    </aside>

    <div class="admin-main">
      <header class="admin-topbar">
        <div class="admin-topbar-left">
          <button
            class="admin-mobile-menu"
            type="button"
            aria-label="Открыть меню"
            @click="menuOpen = true"
          >
            <Menu :size="21" />
          </button>

          <div class="admin-breadcrumb">
            <span>Панель управления</span>
            <ChevronRight :size="15" />
            <strong>{{ pageTitle }}</strong>
          </div>
        </div>

        <div class="admin-topbar-user">
          <UserRound :size="19" />
          <span>{{ getUserFullName() }}</span>
        </div>
      </header>

      <main class="admin-content">
        <RouterView />
      </main>

      <footer class="admin-footer">
        <span>© 2026 КомфортОтдых</span>
        <span>Информационная система туристической компании</span>
      </footer>
    </div>
  </div>
</template>