
<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { Plus, Search, FolderOpen } from 'lucide-vue-next'

const route = useRoute()

const settings = {
  countries: {
    title: 'Страны',
    subtitle: 'Управление странами и туристическими направлениями',
    description: 'Здесь будут отображаться все добавленные страны.',
    button: 'Добавить страну',
    search: 'Поиск страны...'
  },
  clients: {
    title: 'Клиенты',
    subtitle: 'База клиентов туристической компании',
    description: 'Здесь будут отображаться зарегистрированные клиенты.',
    button: 'Добавить клиента',
    search: 'Поиск клиента...'
  },
  tours: {
    title: 'Туры',
    subtitle: 'Управление туристическими предложениями',
    description: 'Здесь будут отображаться созданные туры и их направления.',
    button: 'Добавить тур',
    search: 'Поиск тура...'
  },
  hotels: {
    title: 'Отели и номера',
    subtitle: 'Управление размещением и гостиничными номерами',
    description: 'Здесь будут отображаться отели и информация о номерах.',
    button: 'Добавить отель',
    search: 'Поиск отеля...'
  }
}

const page = computed(() => settings[route.meta.resource] || settings.countries)
</script>

<template>
  <div class="resource-page">
    <div class="eyebrow">УПРАВЛЕНИЕ ДАННЫМИ</div>

    <div class="page-heading">
      <div>
        <h1>{{ page.title }}</h1>
        <p>{{ page.subtitle }}</p>
      </div>

      <button class="add-button" type="button" disabled>
        <Plus :size="18" />
        {{ page.button }}
      </button>
    </div>

    <div class="toolbar">
      <div class="search-field">
        <Search :size="18" />
        <input type="search" :placeholder="page.search" disabled />
      </div>

      <span class="records-count">Записей: 0</span>
    </div>

    <div class="empty-state">
      <div class="empty-icon">
        <FolderOpen :size="30" />
      </div>

      <h2>Пока здесь ничего нет</h2>
      <p>{{ page.description }}</p>
      <span>Подключение данных будет следующим этапом.</span>
    </div>
  </div>
</template>

<style scoped>
.eyebrow {
  color: #b47763;
  font-size: 10px;
  letter-spacing: 1.6px;
  margin-bottom: 10px;
}

.page-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  margin-bottom: 28px;
}

h1 {
  margin: 0;
  font-family: Georgia, serif;
  font-size: clamp(29px, 4vw, 38px);
  font-weight: 400;
}

.page-heading p {
  margin: 9px 0 0;
  color: #8d8982;
  font-size: 14px;
}

.add-button {
  display: flex;
  align-items: center;
  gap: 9px;
  padding: 12px 17px;
  border: 0;
  background: #bd7965;
  color: #fff;
  font: inherit;
  font-size: 13px;
  opacity: .65;
  cursor: not-allowed;
}

.toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 18px;
}

.search-field {
  width: min(100%, 380px);
  height: 44px;
  padding: 0 13px;
  display: flex;
  align-items: center;
  gap: 10px;
  color: #a29b92;
  background: #fff;
  border: 1px solid #eeeae4;
}

.search-field input {
  width: 100%;
  border: 0;
  outline: 0;
  color: #555;
  background: transparent;
  font: inherit;
  font-size: 13px;
}

.records-count {
  color: #99938b;
  font-size: 12px;
}

.empty-state {
  min-height: 330px;
  padding: 45px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  background: #fff;
  border: 1px solid #eeeae4;
}

.empty-icon {
  width: 62px;
  height: 62px;
  display: grid;
  place-items: center;
  color: #b47763;
  background: #f8efeb;
  border-radius: 50%;
}

.empty-state h2 {
  margin: 20px 0 8px;
  font-family: Georgia, serif;
  font-size: 23px;
  font-weight: 400;
}

.empty-state p {
  margin: 0;
  color: #77736d;
  font-size: 13px;
}

.empty-state span {
  margin-top: 10px;
  color: #aaa39a;
  font-size: 11px;
}

@media (max-width: 600px) {
  .page-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .toolbar {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
