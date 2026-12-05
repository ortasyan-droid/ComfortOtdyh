<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { Search, MapPin, Clock3 } from 'lucide-vue-next'
import { useRoute, RouterLink } from 'vue-router'
import api from '../../services/api'

const route = useRoute()

const tours = ref([])
const search = ref(String(route.query.q || ''))
const loading = ref(false)
const loadError = ref('')

watch(
  () => route.query.q,
  value => {
    search.value = String(value || '')
  }
)

const countryFilter = computed(() =>
  String(route.query.country || '').toLowerCase()
)

const filteredTours = computed(() => {
  const value = search.value.trim().toLowerCase()

  return tours.value.filter(tour => {
    const country = tour.country?.name || ''

    const matchesSearch = [
      tour.name,
      tour.tour_number,
      tour.description,
      country
    ].some(item => String(item || '').toLowerCase().includes(value))

    const matchesCountry = !countryFilter.value ||
      country.toLowerCase() === countryFilter.value

    return matchesSearch && matchesCountry
  })
})

function countryName(tour) {
  return tour.country?.name || 'Страна не указана'
}

function imageUrl(path) {
  if (!path) return ''

  return `http://127.0.0.1:8000${path}`
}

function formatPrice(price) {
  const value = Number(price)

  if (!Number.isFinite(value)) return 'Цена уточняется'

  return value.toLocaleString('ru-RU') + ' ₽'
}

async function loadTours() {
  loading.value = true
  loadError.value = ''

  try {
    const response = await api.get('/tours/')
    tours.value = response.data
  } catch (error) {
    console.error('Ошибка загрузки каталога:', error)
    loadError.value = 'Не удалось загрузить каталог туров.'
  } finally {
    loading.value = false
  }
}

onMounted(loadTours)
</script>

<template>
  <main class="catalog-page">
    <section class="catalog-heading">
      <span class="section-label">КОМФОРТОТДЫХ</span>
      <h1>Каталог туров</h1>
      <p>
        Выбирайте направление, знакомьтесь с предложениями
        и находите путешествие для себя.
      </p>
    </section>

    <section class="catalog-content">
      <div class="catalog-toolbar">
        <div class="catalog-search">
          <Search :size="19" />

          <input
            v-model="search"
            type="search"
            placeholder="Название тура или страна"
            aria-label="Поиск туров"
          />
        </div>

        <span class="catalog-count">
          Найдено туров: {{ filteredTours.length }}
        </span>
      </div>

      <p v-if="countryFilter" class="filter-description">
        Направление: {{ route.query.country }}
      </p>

      <div v-if="loading" class="catalog-empty">
        Загружаем предложения...
      </div>

      <div v-else-if="loadError" class="catalog-empty">
        {{ loadError }}
      </div>

      <div v-else-if="filteredTours.length" class="catalog-grid">
        <RouterLink
          v-for="tour in filteredTours"
          :key="tour.id"
          :to="{ name: 'tour-detail', params: { id: tour.id } }"
          class="tour-card"
        >
          <div class="tour-card-image">
            <img
              v-if="tour.image_path"
              :src="imageUrl(tour.image_path)"
              :alt="tour.name"
              loading="lazy"
            />

            <div v-else class="tour-image-placeholder">
              <MapPin :size="36" />
              <span>Фотография пока не добавлена</span>
            </div>

            <span class="tour-number">
              № {{ tour.tour_number }}
            </span>
          </div>

          <div class="tour-card-content">
            <div class="tour-card-top">
              <span class="tour-country">
                <MapPin :size="14" />
                {{ countryName(tour) }}
              </span>
            </div>

            <h2>{{ tour.name }}</h2>

            <p class="tour-description">
              {{ tour.description || 'Информация о туре уточняется.' }}
            </p>

            <div class="tour-card-bottom">
              <span class="tour-duration">
                <Clock3 :size="16" />
                {{ tour.duration_days }} дней
              </span>

              <strong class="tour-price">
                {{ formatPrice(tour.price) }}
              </strong>
            </div>
          </div>
        </RouterLink>
      </div>

      <div v-else class="catalog-empty">
        <h2>Подходящих туров пока нет</h2>
        <p>Попробуйте изменить поисковый запрос.</p>
      </div>
    </section>
  </main>
</template>

<style scoped>
.catalog-page {
  min-height: 65vh;
  padding: 65px max(32px, calc((100% - 1240px) / 2)) 90px;
  color: var(--ink);
  background: var(--white);
  font-family: var(--body-font);
}

.catalog-heading {
  max-width: 700px;
  margin-bottom: 38px;
}

.catalog-heading h1 {
  margin: 15px 0;
  color: var(--ink);
  font-family: var(--heading-font);
  font-size: clamp(32px, 4vw, 46px);
  font-weight: 500;
}

.catalog-heading p {
  margin: 0;
  color: var(--muted);
  font-size: 19px;
  line-height: 1.5;
}

.catalog-content {
  border-top: 1px solid var(--line);
  padding-top: 25px;
}

.catalog-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  margin-bottom: 22px;
}

.catalog-search {
  width: min(100%, 430px);
  height: 48px;
  padding: 0 14px;
  display: flex;
  align-items: center;
  gap: 11px;
  color: var(--terracotta);
  border: 1px solid var(--line);
  background: var(--paper);
}

.catalog-search input {
  width: 100%;
  border: 0;
  outline: 0;
  color: var(--ink);
  background: transparent;
  font-family: var(--body-font);
  font-size: 16px;
}

.catalog-count,
.filter-description {
  color: var(--muted);
  font-size: 15px;
}

.filter-description {
  margin: 0 0 18px;
}

.catalog-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px;
}

.tour-card {
  min-width: 0;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  color: inherit;
  text-decoration: none;
  background: var(--paper);
  border: 1px solid var(--line);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.tour-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 30px rgba(53, 49, 46, 0.08);
}

.tour-card-image {
  position: relative;
  width: 100%;
  height: 250px;
  overflow: hidden;
  background: var(--sand);
}

.tour-card-image img {
  width: 100%;
  height: 100%;
  display: block;
  object-fit: cover;
  transition: transform 0.4s ease;
}

.tour-card:hover .tour-card-image img {
  transform: scale(1.04);
}

.tour-image-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  color: var(--muted);
  font-size: 15px;
}

.tour-number {
  position: absolute;
  top: 16px;
  left: 16px;
  padding: 7px 12px;
  color: var(--white);
  background: var(--terracotta);
  font-size: 13px;
  letter-spacing: 0.5px;
}

.tour-card-content {
  padding: 23px;
  display: flex;
  flex-direction: column;
  flex: 1;
}

.tour-card-top {
  margin-bottom: 14px;
}

.tour-country,
.tour-duration {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--muted);
  font-size: 14px;
}

.tour-country svg,
.tour-duration svg {
  color: var(--terracotta);
}

.tour-card h2 {
  margin: 0 0 12px;
  color: var(--ink);
  font-family: var(--heading-font);
  font-size: 21px;
  font-weight: 500;
  line-height: 1.4;
}

.tour-description {
  margin: 0 0 24px;
  color: var(--muted);
  font-size: 16px;
  line-height: 1.5;
}

.tour-card-bottom {
  margin-top: auto;
  padding-top: 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  border-top: 1px solid var(--line);
}

.tour-price {
  color: var(--terracotta);
  font-size: 20px;
  font-weight: 600;
}

.catalog-empty {
  padding: 55px 20px;
  color: var(--muted);
  text-align: center;
  border: 1px solid var(--line);
  background: var(--paper);
  font-size: 16px;
}

.catalog-empty h2 {
  margin: 0 0 10px;
  color: var(--ink);
  font-family: var(--heading-font);
  font-size: 22px;
  font-weight: 500;
}

.catalog-empty p {
  margin: 0;
}

@media (max-width: 760px) {
  .catalog-page {
    padding: 45px 20px 65px;
  }

  .catalog-toolbar {
    align-items: flex-start;
    flex-direction: column;
  }

  .catalog-search {
    width: 100%;
  }

  .catalog-grid {
    grid-template-columns: 1fr;
  }

  .tour-card-image {
    height: 230px;
  }
}

@media (max-width: 420px) {
  .tour-card-content {
    padding: 17px;
  }

  .tour-card-bottom {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
