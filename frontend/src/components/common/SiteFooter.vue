<script setup>
import { Plane, MapPin, Phone, Mail } from 'lucide-vue-next'
</script>

<template>
  <footer class="site-footer">
    <div class="footer-container">
      <div class="footer-main">
        <div class="footer-brand">
          <router-link to="/" class="site-logo footer-logo">
            <span class="logo-icon">
              <Plane :size="23" />
            </span>

            <span class="logo-text">
              <strong>Комфорт<span>Отдых</span></strong>
              <small>ПУТЕШЕСТВИЯ С УДОВОЛЬСТВИЕМ</small>
            </span>
          </router-link>

          <p>
            Помогаем находить новые места, планировать путешествия
            и создавать воспоминания.
          </p>
        </div>

        <div class="footer-column">
          <h3>Навигация</h3>
          <router-link to="/">Главная</router-link>
          <router-link to="/tours">Туры</router-link>
          <router-link to="/countries">Страны</router-link>
          <router-link to="/hotels">Отели</router-link>
        </div>

        <div class="footer-column">
          <h3>Пользователям</h3>
          <router-link to="/login">Войти</router-link>
          <router-link to="/register">Регистрация</router-link>
          <router-link to="/account">Личный кабинет</router-link>
        </div>

        <div class="footer-column footer-contacts">
          <h3>Контакты</h3>
          <span><MapPin :size="17" /> Контактная информация</span>
          <span><Phone :size="17" /> Телефон компании</span>
          <span><Mail :size="17" /> Электронная почта</span>
        </div>
      </div>

      <div class="footer-bottom">
        <span>© {{ new Date().getFullYear() }} КомфортОтдых</span>
        <span>Путешествия начинаются здесь</span>
      </div>
    </div>
  </footer>
</template>