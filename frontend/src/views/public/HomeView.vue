<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import {
  Search,
  ArrowRight,
  MapPin
} from 'lucide-vue-next'

import { getCountries } from '../../services/countries'

const router = useRouter()

const searchQuery = ref('')
const selectedMood = ref('')
const countries = ref([])
const countriesLoading = ref(false)

function imageUrl(path) {
  if (!path) return ''
  return `http://127.0.0.1:8000${path}`
}

const destinations = computed(() =>
  countries.value.map(country => ({
    id: country.id,
    name: country.name,
    description: 'Идея для следующего путешествия',
    detail: 'Посмотреть туры',
    image: imageUrl(country.image_path),
    type: 'НАПРАВЛЕНИЕ'
  }))
)

const uploadedImages = computed(() =>
  countries.value.filter(country => country.image_path)
)

const heroImage = computed(() =>
  uploadedImages.value.length
    ? imageUrl(uploadedImages.value[0].image_path)
    : ''
)

const aboutImage = computed(() =>
  uploadedImages.value.length > 1
    ? imageUrl(uploadedImages.value[1].image_path)
    : heroImage.value
)

const moods = [
  {
    id: 'sea',
    title: 'Отдохнуть у моря',
    description: 'Пляж, солнце и никаких спешек'
  },
  {
    id: 'city',
    title: 'Посмотреть новые города',
    description: 'Прогулки, архитектура и интересные места'
  },
  {
    id: 'nature',
    title: 'Побыть ближе к природе',
    description: 'Горы, леса и спокойная обстановка'
  },
  {
    id: 'adventure',
    title: 'Попробовать что-то новое',
    description: 'Необычные места и новые впечатления'
  }
]

const advantages = [
  {
    title: 'Удобный поиск',
    description: 'Можно посмотреть доступные туры и выбрать подходящее направление.'
  },
  {
    title: 'Разные варианты отдыха',
    description: 'Пляжные поездки, города и путешествия на природе.'
  },
  {
    title: 'Заявка на путешествие',
    description: 'Вы можете оставить заявку на понравившийся тур.'
  }
]

async function loadCountries() {
  countriesLoading.value = true

  try {
    countries.value = await getCountries()
  } catch (error) {
    console.error('Ошибка загрузки стран:', error)
    countries.value = []
  } finally {
    countriesLoading.value = false
  }
}

function searchTours() {
  router.push({
    name: 'tours',
    query: searchQuery.value ? { q: searchQuery.value } : {}
  })
}

function chooseMood(moodId) {
  selectedMood.value = selectedMood.value === moodId ? '' : moodId
}

function findByMood() {
  router.push({
    name: 'tours',
    query: selectedMood.value ? { mood: selectedMood.value } : {}
  })
}

function openDestination(destination) {
  router.push({
    name: 'tours',
    query: { country: destination.name }
  })
}

onMounted(loadCountries)
</script>

<template>
  <div class="home-page">
    <section class="hero-section">
      <div class="hero-container">
        <div class="hero-content">
          <div class="hero-kicker">
            <span class="hero-kicker-line"></span>
            ПУТЕШЕСТВИЯ И ОТДЫХ
          </div>

          <h1>
            Иногда хочется
            <span>просто уехать.</span>
          </h1>

          <p class="hero-description">
            Новые места, смена обстановки и немного времени для себя.
            Найдите поездку, которая вам подходит.
          </p>

          <form class="hero-search" @submit.prevent="searchTours">
            <div class="search-input-wrapper">
              <MapPin :size="19" />

              <input
                v-model="searchQuery"
                type="text"
                placeholder="Куда хотите поехать?"
                aria-label="Страна или город"
              />
            </div>

            <button type="submit" class="search-button">
              <Search :size="18" />
              Найти тур
            </button>
          </form>

          <div class="hero-caption">
            <span>КОМФОРТОТДЫХ</span>
            <span>Выбирайте то, что нравится</span>
          </div>
        </div>

        <div class="hero-image-wrap">
          <img
            v-if="heroImage"
            :src="heroImage"
            alt="Туристическое направление"
          />

          <div
            v-else
            style="width: 100%; height: 100%; min-height: 500px; display: grid; place-items: center; padding: 30px; background: var(--sand); color: var(--muted); text-align: center;"
          >
            Добавьте фотографию страны в разделе «Страны»
          </div>

          <div class="hero-image-note">
            <span>ИДЕИ ДЛЯ ОТДЫХА</span>
            <strong>Иногда перемены начинаются с поездки</strong>
          </div>
        </div>
      </div>
    </section>

    <section class="destinations-section section-container">
      <div class="section-heading">
        <div>
          <span class="section-label">КУДА ПОЕХАТЬ</span>

          <h2>Популярные <span>направления</span></h2>

          <p>
            Посмотрите страны, которые доступны для выбора.
          </p>
        </div>

        <router-link to="/countries" class="text-link">
          Все страны <ArrowRight :size="17" />
        </router-link>
      </div>

      <div class="destination-grid">
        <div v-if="countriesLoading" class="destination-empty">
          Загружаем направления...
        </div>

        <div
          v-else-if="!destinations.length"
          class="destination-empty"
        >
          Здесь пока нет стран. Они появятся после добавления
          в административной панели.
        </div>

        <article
          v-for="(destination, index) in destinations"
          :key="destination.id"
          class="destination-card"
          :class="{ 'destination-card-featured': index === 0 }"
          @click="openDestination(destination)"
        >
          <div class="destination-image">
            <img
              v-if="destination.image"
              :src="destination.image"
              :alt="destination.name"
            />

            <div
              v-else
              style="width: 100%; height: 100%; min-height: 190px; display: grid; place-items: center; padding: 20px; color: var(--muted); background: var(--sand); text-align: center;"
            >
              Фотография пока не добавлена
            </div>
          </div>

          <div class="destination-info">
            <span class="destination-type">
              {{ destination.type }}
            </span>

            <h3>{{ destination.name }}</h3>

            <p>{{ destination.description }}</p>

            <span class="destination-detail">
              {{ destination.detail }}
            </span>

            <span class="destination-arrow">
              <ArrowRight :size="18" />
            </span>
          </div>
        </article>
      </div>
    </section>

    <section class="mood-section">
      <div class="mood-container section-container">
        <div class="mood-intro">
          <span class="section-label">ВЫБОР ОТДЫХА</span>

          <h2>Какой отдых <span>вам нужен?</span></h2>

          <p>
            Если пока не определились с направлением,
            начните с того, чего вам сейчас хочется.
          </p>
        </div>

        <div class="mood-options">
          <button
            v-for="mood in moods"
            :key="mood.id"
            type="button"
            class="mood-option"
            :class="{ 'mood-option-active': selectedMood === mood.id }"
            :aria-pressed="selectedMood === mood.id"
            @click="chooseMood(mood.id)"
          >
            <span class="mood-option-text">
              <strong>{{ mood.title }}</strong>
              <small>{{ mood.description }}</small>
            </span>

            <span class="mood-check">
              <ArrowRight :size="17" />
            </span>
          </button>
        </div>

        <div class="mood-action">
          <span v-if="selectedMood">
            Вы выбрали вариант отдыха
          </span>

          <span v-else>
            Выберите один из вариантов
          </span>

          <button
            type="button"
            class="primary-link"
            :disabled="!selectedMood"
            @click="findByMood"
          >
            Найти туры <ArrowRight :size="18" />
          </button>
        </div>
      </div>
    </section>

    <section class="about-section section-container">
      <div class="about-visual">
        <img
          v-if="aboutImage"
          :src="aboutImage"
          alt="Туристическое направление"
        />

        <div
          v-else
          style="width: 100%; height: 440px; display: grid; place-items: center; padding: 30px; background: var(--sand); color: var(--muted); text-align: center;"
        >
          Фотографии появятся после добавления стран
        </div>

        <div class="about-stamp">
          <span>КОМФОРТОТДЫХ</span>
          <strong>Планируйте свой отдых</strong>
        </div>
      </div>

      <div class="about-content">
        <span class="section-label">О НАС</span>

        <h2>
          От идеи
          <span>до путешествия.</span>
        </h2>

        <p>
          КомфортОтдых — сайт туристической компании,
          на котором можно познакомиться с направлениями,
          посмотреть доступные туры и оставить заявку.
        </p>

        <p>
          Здесь собрана основная информация, которая поможет
          выбрать подходящий вариант отдыха.
        </p>

        <router-link to="/tours" class="text-link about-link">
          Посмотреть туры <ArrowRight :size="18" />
        </router-link>
      </div>
    </section>

    <section class="advantages-section section-container">
      <div class="section-heading">
        <div>
          <span class="section-label">ЧТО ЕСТЬ НА САЙТЕ</span>

          <h2>Всё для <span>выбора поездки.</span></h2>

          <p>
            Основные возможности сайта для планирования отдыха.
          </p>
        </div>
      </div>

      <div class="advantages-grid">
        <article
          v-for="item in advantages"
          :key="item.title"
          class="advantage-card"
        >
          <h3>{{ item.title }}</h3>
          <p>{{ item.description }}</p>
        </article>
      </div>
    </section>

    <section class="cta-section">
      <div class="cta-container">
        <div>
          <span class="section-label">ВЫБИРАЕМ ПУТЕШЕСТВИЕ</span>

          <h2>Есть идеи для следующей поездки?</h2>

          <p>
            Посмотрите доступные туры и выберите то, что вам подходит.
          </p>
        </div>

        <router-link to="/tours" class="cta-button">
          Смотреть туры <ArrowRight :size="18" />
        </router-link>
      </div>
    </section>
  </div>
</template>