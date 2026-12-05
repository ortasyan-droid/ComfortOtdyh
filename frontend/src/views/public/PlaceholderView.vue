<script setup>
import { useRoute } from 'vue-router'
import { ArrowLeft, Plane } from 'lucide-vue-next'

const route = useRoute()
</script>

<template>
  <section class="placeholder-page">
    <div class="placeholder-content">
      <div class="placeholder-icon">
        <Plane :size="32" />
      </div>

      <span class="section-label">КОМФОРТОТДЫХ</span>

      <h1>{{ route.meta.title }}</h1>

      <p>{{ route.meta.description }}</p>

      <router-link to="/" class="primary-link">
        <ArrowLeft :size="18" />
        Вернуться на главную
      </router-link>
    </div>
  </section>
</template>

<style scoped>
.placeholder-page {
  min-height: 65vh;
  display: grid;
  place-items: center;
  padding: 50px 20px;
  background: #fff8f3;
}

.placeholder-content {
  max-width: 560px;
  text-align: center;
}

.placeholder-icon {
  width: 75px;
  height: 75px;
  display: grid;
  place-items: center;
  margin: 0 auto 25px;
  border-radius: 22px;
  color: #fff;
  background: #f47735;
}

.placeholder-content h1 {
  margin: 18px 0;
  font-size: clamp(30px, 5vw, 44px);
}

.placeholder-content p {
  margin-bottom: 25px;
  color: #77736f;
  line-height: 1.8;
}
</style>