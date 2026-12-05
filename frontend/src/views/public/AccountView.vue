
<script setup>
import { ref, onMounted } from 'vue'
import api from '../../services/api'
import {
  UserRound,
  Mail,
  Phone,
  Plane,
  CalendarDays,
  Wallet,
  Ticket,
  RefreshCw,
  AlertCircle,
  Clock,
  CheckCircle2,
  XCircle
} from 'lucide-vue-next'

const account = ref(null)
const bookings = ref([])
const loading = ref(true)
const error = ref('')

const loadAccount = async () => {
  loading.value = true
  error.value = ''

  try {
    const response = await api.get('/account/me')

    account.value = response.data.user
    bookings.value = response.data.bookings || []
  } catch (err) {
    error.value =
      err.response?.data?.detail ||
      'Не удалось загрузить личный кабинет. Попробуйте позже.'
  } finally {
    loading.value = false
  }
}

const formatPrice = (price) => {
  if (price === null || price === undefined) {
    return 'Стоимость не указана'
  }

  return new Intl.NumberFormat('ru-RU', {
    style: 'currency',
    currency: 'RUB',
    maximumFractionDigits: 0
  }).format(price)
}

const getStatusClass = (status) => {
  switch (status) {
    case 'Новая':
      return 'status-new'
    case 'Подтверждена':
      return 'status-confirmed'
    case 'Завершена':
      return 'status-completed'
    case 'Отменена':
      return 'status-cancelled'
    default:
      return 'status-default'
  }
}

const getStatusIcon = (status) => {
  switch (status) {
    case 'Новая':
      return Clock
    case 'Подтверждена':
      return CheckCircle2
    case 'Завершена':
      return CheckCircle2
    case 'Отменена':
      return XCircle
    default:
      return AlertCircle
  }
}

onMounted(() => {
  loadAccount()
})
</script>

<template>
  <div class="account-page">
    <div class="account-container">
      <div class="page-heading">
        <div>
          <span class="heading-label">ЛИЧНЫЙ КАБИНЕТ</span>
          <h1>Мой профиль</h1>
          <p>
            Управляйте своими данными и отслеживайте бронирования.
          </p>
        </div>

        <button
          class="refresh-button"
          type="button"
          :disabled="loading"
          @click="loadAccount"
        >
          <RefreshCw :size="18" :class="{ spinning: loading }" />
          Обновить
        </button>
      </div>

      <div v-if="loading" class="loading-state">
        <div class="loader"></div>
        <p>Загружаем ваш личный кабинет...</p>
      </div>

      <div v-else-if="error" class="error-state">
        <AlertCircle :size="42" />
        <h2>Не удалось загрузить данные</h2>
        <p>{{ error }}</p>

        <button
          class="primary-button"
          type="button"
          @click="loadAccount"
        >
          Попробовать снова
        </button>
      </div>

      <template v-else-if="account">
        <section class="profile-card">
          <div class="profile-top">
            <div class="avatar">
              <UserRound :size="34" />
            </div>

            <div class="profile-title">
              <span class="profile-label">Ваш аккаунт</span>
              <h2>{{ account.full_name }}</h2>
              <span class="role-badge">
                {{ account.role === 'admin' ? 'Администратор' : 'Клиент' }}
              </span>
            </div>
          </div>

          <div class="profile-divider"></div>

          <div class="profile-details">
            <div class="detail-item">
              <div class="detail-icon">
                <UserRound :size="19" />
              </div>

              <div>
                <span class="detail-label">ФИО</span>
                <p>{{ account.full_name }}</p>
              </div>
            </div>

            <div class="detail-item">
              <div class="detail-icon">
                <Mail :size="19" />
              </div>

              <div>
                <span class="detail-label">Электронная почта</span>
                <p>{{ account.email }}</p>
              </div>
            </div>
          </div>
        </section>

        <section class="bookings-section">
          <div class="section-heading">
            <div>
              <span class="heading-label">ВАШИ ПУТЕШЕСТВИЯ</span>
              <h2>Мои бронирования</h2>
              <p>
                Здесь отображаются заявки, оформленные через ваш аккаунт.
              </p>
            </div>

            <div class="booking-count">
              <Ticket :size="19" />
              <span>{{ bookings.length }}</span>
            </div>
          </div>

          <div v-if="bookings.length === 0" class="empty-state">
            <div class="empty-icon">
              <Plane :size="38" />
            </div>

            <h3>У вас пока нет бронирований</h3>

            <p>
              Выберите интересующий вас тур и отправьте заявку.
              Она появится здесь после оформления.
            </p>

            <RouterLink to="/tours" class="primary-button">
              Найти путешествие
            </RouterLink>
          </div>

          <div v-else class="bookings-list">
            <article
              v-for="booking in bookings"
              :key="booking.id"
              class="booking-card"
            >
              <div class="booking-header">
                <div class="booking-number">
                  <span class="booking-label">Номер заявки</span>
                  <strong>{{ booking.client_number }}</strong>
                </div>

                <div
                  class="status-badge"
                  :class="getStatusClass(booking.status)"
                >
                  <component
                    :is="getStatusIcon(booking.status)"
                    :size="16"
                  />
                  {{ booking.status }}
                </div>
              </div>

              <div class="booking-divider"></div>

              <div class="booking-content">
                <div class="tour-icon">
                  <Plane :size="26" />
                </div>

                <div class="tour-info">
                  <span class="tour-label">Забронированный тур</span>

                  <h3>
                    {{ booking.tour?.name || 'Тур не указан' }}
                  </h3>

                  <div
                    v-if="booking.tour?.country"
                    class="tour-country"
                  >
                    <span class="country-dot"></span>
                    {{ booking.tour.country.name }}
                  </div>

                  <div
                    v-if="booking.tour?.duration_days"
                    class="tour-duration"
                  >
                    <CalendarDays :size="15" />
                    {{ booking.tour.duration_days }}
                    {{
                      booking.tour.duration_days === 1
                        ? 'день'
                        : booking.tour.duration_days < 5
                          ? 'дня'
                          : 'дней'
                    }}
                  </div>
                </div>

                <div class="tour-price">
                  <span class="price-label">Стоимость тура</span>
                  <strong>
                    {{ formatPrice(booking.tour?.price) }}
                  </strong>
                </div>
              </div>

              <div class="booking-footer">
                <div class="booking-contact">
                  <Phone :size="16" />
                  {{ booking.phone }}
                </div>

                <div class="booking-status-text">
                  Статус заявки:
                  <strong>{{ booking.status }}</strong>
                </div>
              </div>
            </article>
          </div>
        </section>
      </template>
    </div>
  </div>
</template>

<style scoped>
.account-page {
  min-height: 100vh;
  background: var(--white, #ffffff);
  padding: 48px 20px 80px;
  color: var(--ink, #292521);
  font-family: var(--body-font, sans-serif);
}

.account-container {
  max-width: 1120px;
  margin: 0 auto;
}

/* заголовок страницы */
.page-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 24px;
  margin-bottom: 36px;
}

.heading-label {
  display: inline-block;
  color: var(--terracotta, #b85e43);
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 1.8px;
  margin-bottom: 12px;
}

.page-heading h1 {
  margin: 0;
  font-family: var(--heading-font, sans-serif);
  font-size: 38px;
  font-weight: 700;
  letter-spacing: -0.8px;
  color: var(--ink, #292521);
}

.page-heading p,
.section-heading p {
  margin: 12px 0 0;
  color: var(--muted, #817970);
  font-size: 14px;
  line-height: 1.7;
}

/* кнопки */
.refresh-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 9px;
  padding: 12px 18px;
  border: 1px solid var(--line, #e8e1da);
  border-radius: 10px;
  background: var(--white, #ffffff);
  color: var(--ink, #292521);
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.25s ease;
}

.refresh-button:hover {
  border-color: var(--terracotta, #b85e43);
  color: var(--terracotta, #b85e43);
}

.refresh-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* профиль */
.profile-card {
  background: var(--white, #ffffff);
  border: 1px solid var(--line, #e8e1da);
  border-radius: 18px;
  padding: 30px;
  box-shadow: 0 8px 28px rgba(41, 37, 33, 0.035);
}

.profile-top {
  display: flex;
  align-items: center;
  gap: 20px;
}

.avatar {
  width: 76px;
  height: 76px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--terracotta, #b85e43);
  background: var(--paper, #f8f4ef);
}

.profile-label {
  display: block;
  color: var(--muted, #817970);
  font-size: 12px;
  margin-bottom: 7px;
}

.profile-title h2 {
  margin: 0 0 10px;
  font-family: var(--heading-font, sans-serif);
  font-size: 23px;
  font-weight: 700;
  color: var(--ink, #292521);
}

.role-badge {
  display: inline-flex;
  padding: 5px 11px;
  border-radius: 20px;
  background: #f5e8e2;
  color: var(--terracotta, #b85e43);
  font-size: 11px;
  font-weight: 700;
}

.profile-divider,
.booking-divider {
  height: 1px;
  background: var(--line, #e8e1da);
  margin: 26px 0;
}

.profile-details {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 14px;
}

.detail-icon {
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  border-radius: 12px;
  color: var(--terracotta, #b85e43);
  background: var(--paper, #f8f4ef);
}

.detail-label {
  display: block;
  color: var(--muted, #817970);
  font-size: 12px;
  margin-bottom: 5px;
}

.detail-item p {
  margin: 0;
  font-size: 14px;
  font-weight: 600;
  color: var(--ink, #292521);
  overflow-wrap: anywhere;
}

/* бронирования */
.bookings-section {
  margin-top: 54px;
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 28px;
}

.section-heading h2 {
  margin: 0;
  font-family: var(--heading-font, sans-serif);
  font-size: 29px;
  font-weight: 700;
  letter-spacing: -0.5px;
  color: var(--ink, #292521);
}

.booking-count {
  min-width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 0 14px;
  border-radius: 12px;
  color: var(--terracotta, #b85e43);
  background: var(--paper, #f8f4ef);
  font-size: 16px;
  font-weight: 700;
}

.bookings-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.booking-card {
  padding: 26px;
  background: var(--white, #ffffff);
  border: 1px solid var(--line, #e8e1da);
  border-radius: 18px;
  box-shadow: 0 8px 28px rgba(41, 37, 33, 0.035);
  transition: 0.25s ease;
}

.booking-card:hover {
  border-color: #d9b8a9;
  transform: translateY(-2px);
}

.booking-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
}

.booking-label {
  display: block;
  color: var(--muted, #817970);
  font-size: 12px;
  margin-bottom: 6px;
}

.booking-number strong {
  color: var(--terracotta, #b85e43);
  font-size: 15px;
  letter-spacing: 0.5px;
}

.status-badge {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 9px 13px;
  border-radius: 30px;
  font-size: 12px;
  font-weight: 700;
  white-space: nowrap;
}

.status-new {
  color: #a56d25;
  background: #fbf2e4;
}

.status-confirmed {
  color: #397b52;
  background: #eaf3eb;
}

.status-completed {
  color: var(--terracotta, #b85e43);
  background: #f5e8e2;
}

.status-cancelled {
  color: #b94a45;
  background: #f9eaea;
}

.status-default {
  color: #77716a;
  background: #f1eee9;
}

/* информация о туре */
.booking-content {
  display: flex;
  align-items: center;
  gap: 20px;
}

.tour-icon {
  width: 62px;
  height: 62px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--terracotta, #b85e43);
  background: var(--paper, #f8f4ef);
  border-radius: 16px;
}

.tour-info {
  flex: 1;
  min-width: 0;
}

.tour-label,
.price-label {
  display: block;
  color: var(--muted, #817970);
  font-size: 12px;
  margin-bottom: 7px;
}

.tour-info h3 {
  margin: 0;
  font-family: var(--heading-font, sans-serif);
  font-size: 19px;
  font-weight: 700;
  color: var(--ink, #292521);
  overflow-wrap: anywhere;
}

.tour-country,
.tour-duration {
  display: flex;
  align-items: center;
  gap: 7px;
  color: var(--muted, #817970);
  font-size: 13px;
  margin-top: 9px;
}

.country-dot {
  width: 7px;
  height: 7px;
  background: var(--terracotta, #b85e43);
  border-radius: 50%;
}

.tour-price {
  text-align: right;
  flex-shrink: 0;
}

.tour-price strong {
  font-size: 20px;
  font-weight: 800;
  color: var(--terracotta, #b85e43);
}

/* нижняя часть заявки */
.booking-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding-top: 20px;
  margin-top: 24px;
  border-top: 1px solid var(--line, #e8e1da);
  color: var(--muted, #817970);
  font-size: 13px;
}

.booking-contact {
  display: flex;
  align-items: center;
  gap: 8px;
}

.booking-status-text strong {
  color: var(--ink, #292521);
}

/* пустое состояние, загрузка, ошибка */
.empty-state,
.error-state,
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 60px 24px;
  background: var(--paper, #f8f4ef);
  border: 1px solid var(--line, #e8e1da);
  border-radius: 18px;
}

.empty-icon {
  width: 76px;
  height: 76px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 18px;
  background: #f1e2d9;
  color: var(--terracotta, #b85e43);
  margin-bottom: 20px;
}

.empty-state h3,
.error-state h2 {
  margin: 0;
  font-family: var(--heading-font, sans-serif);
  font-size: 21px;
  font-weight: 700;
  color: var(--ink, #292521);
}

.empty-state p,
.error-state p,
.loading-state p {
  max-width: 420px;
  margin: 12px 0 24px;
  color: var(--muted, #817970);
  font-size: 14px;
  line-height: 1.7;
}

.error-state {
  color: #b94a45;
}

.error-state h2 {
  margin-top: 16px;
}

/* основная кнопка */
.primary-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 13px 22px;
  border: 1px solid var(--terracotta, #b85e43);
  border-radius: 10px;
  background: var(--terracotta, #b85e43);
  color: #ffffff;
  font-size: 14px;
  font-weight: 700;
  text-decoration: none;
  cursor: pointer;
  transition: 0.25s ease;
}

.primary-button:hover {
  background: #994b35;
  border-color: #994b35;
  transform: translateY(-1px);
}

/* анимации */
.loader {
  width: 42px;
  height: 42px;
  border: 4px solid #f1e2d9;
  border-top-color: var(--terracotta, #b85e43);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

.spinning {
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

/* адаптивность */
@media (max-width: 700px) {
  .account-page {
    padding: 30px 14px 60px;
  }

  .page-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .page-heading h1 {
    font-size: 30px;
  }

  .profile-card {
    padding: 22px;
  }

  .profile-details {
    grid-template-columns: 1fr;
    gap: 20px;
  }

  .section-heading {
    align-items: flex-start;
  }

  .section-heading h2 {
    font-size: 24px;
  }

  .booking-card {
    padding: 20px;
  }

  .booking-content {
    flex-wrap: wrap;
  }

  .tour-info {
    flex-basis: calc(100% - 82px);
  }

  .tour-price {
    width: 100%;
    text-align: left;
    padding-left: 82px;
  }

  .booking-footer {
    align-items: flex-start;
    flex-direction: column;
  }

  .booking-status-text {
    line-height: 1.6;
  }

  .booking-header {
    align-items: flex-start;
    flex-direction: column;
  }
}

@media (max-width: 420px) {
  .profile-top {
    align-items: flex-start;
    flex-direction: column;
  }

  .tour-info h3 {
    font-size: 17px;
  }

  .tour-price strong {
    font-size: 18px;
  }
}
</style>