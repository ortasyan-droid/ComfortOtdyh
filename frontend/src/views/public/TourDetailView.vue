
<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { MapPin, Clock3, ArrowLeft, Send } from 'lucide-vue-next'
import api from '../../services/api'

const route = useRoute()

const tour = ref(null)
const loading = ref(true)
const errorMessage = ref('')

const fullName = ref('')
const phone = ref('')
const bookingLoading = ref(false)
const bookingMessage = ref('')
const bookingError = ref('')

function imageUrl(path) {
  if (!path) return ''

  return `http://127.0.0.1:8000${path}`
}

function formatPrice(price) {
  const value = Number(price)

  if (!Number.isFinite(value)) return 'Цена уточняется'

  return value.toLocaleString('ru-RU') + ' ₽'
}

async function loadTour() {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('/tours/')

    tour.value = response.data.find(
      item => String(item.id) === String(route.params.id)
    )

    if (!tour.value) {
      errorMessage.value = 'Тур не найден.'
    }
  } catch (error) {
    console.error('Ошибка загрузки тура:', error)
    errorMessage.value = 'Не удалось загрузить информацию о туре.'
  } finally {
    loading.value = false
  }
}

async function submitBooking() {
  bookingMessage.value = ''
  bookingError.value = ''

  if (!fullName.value.trim() || !phone.value.trim()) {
    bookingError.value = 'Заполните ФИО и номер телефона.'
    return
  }

  if (fullName.value.trim().length < 2) {
    bookingError.value = 'Введите корректное ФИО.'
    return
  }

  if (phone.value.trim().length < 5) {
    bookingError.value = 'Введите корректный номер телефона.'
    return
  }

  bookingLoading.value = true

  try {
    await api.post('/clients/booking', {
      full_name: fullName.value.trim(),
      phone: phone.value.trim(),
      tour_id: tour.value.id
    })

    bookingMessage.value =
      'Заявка успешно отправлена! Наш менеджер свяжется с вами.'

    fullName.value = ''
    phone.value = ''
  } catch (error) {
    console.error('Ошибка отправки заявки:', error)

    bookingError.value =
      error.response?.data?.detail ||
      'Не удалось отправить заявку. Попробуйте позже.'
  } finally {
    bookingLoading.value = false
  }
}

onMounted(loadTour)
</script>

<template>
  <main class="tour-detail-page">
    <div v-if="loading" class="detail-message">
      Загружаем информацию о туре...
    </div>

    <div v-else-if="errorMessage" class="detail-message">
      <h2>{{ errorMessage }}</h2>

      <RouterLink to="/tours" class="back-link">
        <ArrowLeft :size="18" />
        Вернуться к каталогу
      </RouterLink>
    </div>

    <template v-else-if="tour">
      <RouterLink to="/tours" class="back-link">
        <ArrowLeft :size="18" />
        Вернуться к каталогу
      </RouterLink>

      <section class="tour-detail">
        <div class="tour-detail-image">
          <img
            v-if="tour.image_path"
            :src="imageUrl(tour.image_path)"
            :alt="tour.name"
          />

          <div v-else class="image-placeholder">
            <MapPin :size="40" />
            <span>Фотография пока не добавлена</span>
          </div>
        </div>

        <div class="tour-detail-content">
          <span class="tour-number">
            ТУР № {{ tour.tour_number }}
          </span>

          <h1>{{ tour.name }}</h1>

          <div class="tour-info">
            <span>
              <MapPin :size="18" />
              {{ tour.country?.name || 'Страна не указана' }}
            </span>

            <span>
              <Clock3 :size="18" />
              {{ tour.duration_days }} дней
            </span>
          </div>

          <div class="tour-description">
            <h2>О путешествии</h2>

            <p>
              {{ tour.description || 'Описание тура уточняется.' }}
            </p>
          </div>

          <div class="tour-detail-price">
            <span>Стоимость тура</span>

            <strong>{{ formatPrice(tour.price) }}</strong>
          </div>
        </div>
      </section>

      <section class="booking-section">
        <div class="booking-heading">
          <span class="booking-label">ВАШЕ ПУТЕШЕСТВИЕ</span>

          <h2>Забронировать тур</h2>

          <p>
            Оставьте свои контактные данные, и наш менеджер
            свяжется с вами для уточнения деталей.
          </p>
        </div>

        <form class="booking-form" @submit.prevent="submitBooking">
          <div class="booking-tour">
            <span>Выбранный тур</span>
            <strong>{{ tour.name }}</strong>
          </div>

          <div class="form-group">
            <label for="booking-name">Ваше ФИО</label>

            <input
              id="booking-name"
              v-model="fullName"
              type="text"
              placeholder="Иванов Иван Иванович"
              maxlength="150"
              required
            />
          </div>

          <div class="form-group">
            <label for="booking-phone">Номер телефона</label>

            <input
              id="booking-phone"
              v-model="phone"
              type="tel"
              placeholder="+7 (999) 123-45-67"
              maxlength="30"
              required
            />
          </div>

          <p v-if="bookingError" class="booking-error">
            {{ bookingError }}
          </p>

          <p v-if="bookingMessage" class="booking-success">
            {{ bookingMessage }}
          </p>

          <button
            class="booking-button"
            type="submit"
            :disabled="bookingLoading"
          >
            <Send :size="18" />

            {{
              bookingLoading
                ? 'Отправляем заявку...'
                : 'Оставить заявку'
            }}
          </button>

          <span class="booking-note">
            Нажимая на кнопку, вы отправляете заявку на бронирование тура.
          </span>
        </form>
      </section>
    </template>
  </main>
</template>

<style scoped>
.tour-detail-page {
  min-height: 65vh;
  padding: 55px max(32px, calc((100% - 1240px) / 2)) 90px;
  color: var(--ink);
  background: var(--white);
  font-family: var(--body-font);
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  margin-bottom: 28px;
  color: var(--terracotta);
  font-size: 16px;
  text-decoration: none;
  transition: color 0.2s ease;
}

.back-link:hover {
  color: var(--ink);
}

.tour-detail {
  overflow: hidden;
  display: grid;
  grid-template-columns: 1fr 1fr;
  border: 1px solid var(--line);
  background: var(--paper);
}

.tour-detail-image {
  min-height: 450px;
  background: var(--sand);
}

.tour-detail-image img {
  width: 100%;
  height: 100%;
  min-height: 450px;
  display: block;
  object-fit: cover;
}

.image-placeholder {
  min-height: 450px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 14px;
  color: var(--muted);
}

.tour-detail-content {
  padding: 40px;
  display: flex;
  flex-direction: column;
}

.tour-number {
  color: var(--terracotta);
  font-size: 13px;
  letter-spacing: 1px;
}

.tour-detail-content h1 {
  margin: 18px 0;
  font-family: var(--heading-font);
  font-size: clamp(28px, 3vw, 40px);
  font-weight: 500;
  line-height: 1.35;
}

.tour-info {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  padding-bottom: 22px;
  border-bottom: 1px solid var(--line);
}

.tour-info span {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--muted);
  font-size: 16px;
}

.tour-info svg {
  color: var(--terracotta);
}

.tour-description {
  margin-top: 25px;
}

.tour-description h2 {
  margin: 0 0 14px;
  font-family: var(--heading-font);
  font-size: 22px;
  font-weight: 500;
}

.tour-description p {
  margin: 0;
  color: var(--muted);
  font-size: 17px;
  line-height: 1.7;
  white-space: pre-line;
}

.tour-detail-price {
  margin-top: auto;
  padding-top: 30px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.tour-detail-price span {
  color: var(--muted);
  font-size: 15px;
}

.tour-detail-price strong {
  color: var(--terracotta);
  font-size: 30px;
  font-weight: 600;
}

.booking-section {
  margin-top: 65px;
  padding: 50px;
  display: grid;
  grid-template-columns: 0.8fr 1.2fr;
  gap: 50px;
  background: var(--paper);
  border: 1px solid var(--line);
}

.booking-heading {
  padding-top: 15px;
}

.booking-label {
  color: var(--terracotta);
  font-size: 12px;
  letter-spacing: 2px;
}

.booking-heading h2 {
  margin: 18px 0;
  font-family: var(--heading-font);
  font-size: 32px;
  font-weight: 500;
}

.booking-heading p {
  color: var(--muted);
  font-size: 17px;
  line-height: 1.7;
}

.booking-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.booking-tour {
  padding: 18px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  background: var(--white);
  border: 1px solid var(--line);
}

.booking-tour span {
  color: var(--muted);
  font-size: 14px;
}

.booking-tour strong {
  color: var(--terracotta);
  font-size: 17px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 9px;
}

.form-group label {
  color: var(--ink);
  font-size: 16px;
}

.form-group input {
  width: 100%;
  padding: 15px 16px;
  border: 1px solid var(--line);
  outline: none;
  background: var(--white);
  color: var(--ink);
  font-family: var(--body-font);
  font-size: 16px;
  transition: border-color 0.2s ease;
}

.form-group input:focus {
  border-color: var(--terracotta);
}

.form-group input::placeholder {
  color: #b0a69e;
}

.booking-button {
  padding: 16px 22px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  border: none;
  background: var(--terracotta);
  color: var(--white);
  font-family: var(--body-font);
  font-size: 17px;
  cursor: pointer;
  transition: background 0.2s ease;
}

.booking-button:hover:not(:disabled) {
  background: var(--ink);
}

.booking-button:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}

.booking-note {
  color: var(--muted);
  font-size: 13px;
  line-height: 1.5;
}

.booking-error {
  margin: 0;
  color: #b84141;
  font-size: 15px;
}

.booking-success {
  margin: 0;
  padding: 14px;
  color: #39734b;
  background: #e8f3e9;
  font-size: 15px;
  line-height: 1.5;
}

.detail-message {
  padding: 60px 20px;
  text-align: center;
  color: var(--muted);
}

.detail-message h2 {
  margin-bottom: 20px;
  color: var(--ink);
  font-family: var(--heading-font);
  font-weight: 500;
}

@media (max-width: 900px) {
  .booking-section {
    grid-template-columns: 1fr;
    gap: 25px;
    padding: 30px;
  }
}

@media (max-width: 760px) {
  .tour-detail-page {
    padding: 40px 20px 60px;
  }

  .tour-detail {
    grid-template-columns: 1fr;
  }

  .tour-detail-image,
  .tour-detail-image img,
  .image-placeholder {
    min-height: 280px;
    height: 280px;
  }

  .tour-detail-content {
    padding: 25px;
  }

  .booking-section {
    margin-top: 40px;
    padding: 22px;
  }

  .booking-heading h2 {
    font-size: 26px;
  }
}
</style>
