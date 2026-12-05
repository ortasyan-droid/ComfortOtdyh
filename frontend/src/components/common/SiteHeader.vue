
<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { Plane, Menu, X, ArrowRight, LogOut, LayoutDashboard } from 'lucide-vue-next'
import { authState, logout } from '../../services/auth'

const router = useRouter()
const menuOpen = ref(false)

const isAdmin = computed(() => {
  return localStorage.getItem('user_role') === 'admin'
})

const closeMenu = () => {
  menuOpen.value = false
}

const handleLogout = () => {
  logout()
  closeMenu()
  router.push('/')
}
</script>

<template>
  <header class="site-header">
    <div class="header-container">
      <router-link to="/" class="site-logo" @click="closeMenu">
        <span class="logo-icon">
          <Plane :size="23" />
        </span>

        <span class="logo-text">
          <strong>Комфорт<span>Отдых</span></strong>
          <small>ПУТЕШЕСТВИЯ С УДОВОЛЬСТВИЕМ</small>
        </span>
      </router-link>

      <button
        class="mobile-menu-button"
        type="button"
        :aria-label="menuOpen ? 'Закрыть меню' : 'Открыть меню'"
        @click="menuOpen = !menuOpen"
      >
        <X v-if="menuOpen" :size="24" />
        <Menu v-else :size="24" />
      </button>

      <nav
        class="main-navigation"
        :class="{ 'navigation-open': menuOpen }"
      >
        <router-link to="/" @click="closeMenu">Главная</router-link>
        <router-link to="/tours" @click="closeMenu">Туры</router-link>
        <router-link to="/countries" @click="closeMenu">Страны</router-link>
        <router-link to="/hotels" @click="closeMenu">Отели</router-link>

        <div class="mobile-navigation-actions">
          <template v-if="authState">
            <router-link
              v-if="isAdmin"
              to="/admin"
              class="header-login"
              @click="closeMenu"
            >
              Панель управления
            </router-link>

            <router-link
              v-else
              to="/account"
              class="header-login"
              @click="closeMenu"
            >
              Личный кабинет
            </router-link>

            <button
              class="header-register"
              type="button"
              @click="handleLogout"
            >
              Выйти <LogOut :size="16" />
            </button>
          </template>

          <template v-else>
            <router-link
              to="/login"
              class="header-login"
              @click="closeMenu"
            >
              Войти
            </router-link>

            <router-link
              to="/register"
              class="header-register"
              @click="closeMenu"
            >
              Регистрация <ArrowRight :size="16" />
            </router-link>
          </template>
        </div>
      </nav>

      <div class="header-actions">
        <template v-if="authState">
          <router-link
            v-if="isAdmin"
            to="/admin"
            class="header-login"
          >
            <LayoutDashboard :size="17" />
            Управление
          </router-link>

          <router-link
            v-else
            to="/account"
            class="header-login"
          >
            Личный кабинет
          </router-link>

          <button
            class="header-register"
            type="button"
            @click="handleLogout"
          >
            Выйти <LogOut :size="16" />
          </button>
        </template>

        <template v-else>
          <router-link to="/login" class="header-login">
            Войти
          </router-link>

          <router-link to="/register" class="header-register">
            Личный кабинет
            <ArrowRight :size="16" />
          </router-link>
        </template>
      </div>
    </div>
  </header>
</template>
