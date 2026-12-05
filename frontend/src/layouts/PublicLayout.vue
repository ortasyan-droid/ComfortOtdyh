<script setup>
import SiteHeader from '../components/common/SiteHeader.vue'
import SiteFooter from '../components/common/SiteFooter.vue'
</script>

<template>
  <div class="public-layout">
    <SiteHeader />

    <main>
      <router-view />
    </main>

    <SiteFooter />
  </div>
</template>