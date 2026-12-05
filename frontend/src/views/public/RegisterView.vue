
<script setup>
import { ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { Plane, ArrowRight, ArrowLeft } from 'lucide-vue-next'
import { register } from '../../services/auth'

const router = useRouter()

const fullName = ref('')
const email = ref('')
const password = ref('')
const errorMessage = ref('')
const successMessage = ref('')
const loading = ref(false)

const handleRegister = async () => {
  errorMessage.value = ''
  successMessage.value = ''

  if (!fullName.value.trim() || !email.value || !password.value) {
    errorMessage.value = 'Заполните все поля.'
    return
  }

  if (password.value.length < 8) {
    errorMessage.value = 'Пароль должен содержать не менее 8 символов.'
    return
  }

  loading.value = true

  try {
    await register(email.value, fullName.value, password.value)
    successMessage.value = 'Аккаунт создан. Теперь войдите в систему.'

    setTimeout(() => {
      router.push('/login')
    }, 1000)
  } catch (error) {
    const detail = error.response?.data?.detail
    errorMessage.value =
      typeof detail === 'string'
        ? detail
        : 'Не удалось зарегистрироваться. Возможно, этот email уже используется.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-content">
      <div class="auth-icon">
        <Plane :size="30" />
      </div>

      <p class="auth-eyebrow">КОМФОРТОТДЫХ</p>
      <h1>Создать аккаунт</h1>
      <p class="auth-description">Зарегистрируйтесь для работы с системой.</p>

      <form class="auth-form" @submit.prevent="handleRegister">
        <label for="fullName">ФИО</label>
        <input
          id="fullName"
          v-model.trim="fullName"
          type="text"
          placeholder="Иванов Иван Иванович"
          autocomplete="name"
        />

        <label for="email">Электронная почта</label>
        <input
          id="email"
          v-model.trim="email"
          type="email"
          placeholder="example@mail.com"
          autocomplete="email"
        />

        <label for="password">Пароль</label>
        <input
          id="password"
          v-model="password"
          type="password"
          placeholder="Не менее 8 символов"
          autocomplete="new-password"
        />

        <p v-if="errorMessage" class="auth-error">{{ errorMessage }}</p>
        <p v-if="successMessage" class="auth-success">{{ successMessage }}</p>

        <button type="submit" class="auth-submit" :disabled="loading">
          {{ loading ? 'Создаём аккаунт...' : 'Зарегистрироваться' }}
          <ArrowRight :size="18" />
        </button>
      </form>

      <p class="auth-switch">
        Уже есть аккаунт?
        <RouterLink to="/login">Войти</RouterLink>
      </p>

      <RouterLink to="/" class="auth-back">
        <ArrowLeft :size="16" />
        Вернуться на главную
      </RouterLink>
    </section>
  </main>
</template>

<style scoped>
.auth-page {
  min-height: 560px;
  padding: 60px 20px 75px;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #fbf7f2;
}

.auth-content {
  width: 100%;
  max-width: 430px;
  text-align: center;
}

.auth-icon {
  width: 76px;
  height: 76px;
  margin: 0 auto 25px;
  display: grid;
  place-items: center;
  color: white;
  background: #b47d65;
  border-radius: 22px;
}

.auth-eyebrow {
  margin: 0 0 14px;
  color: #a87560;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
}

.auth-content h1 {
  margin: 0;
  color: #302d2a;
  font-size: clamp(30px, 5vw, 40px);
  font-weight: 500;
}

.auth-description {
  margin: 14px 0 25px;
  color: #81766e;
  line-height: 1.6;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 9px;
  text-align: left;
}

.auth-form label {
  margin-top: 7px;
  color: #49413c;
  font-size: 14px;
  font-weight: 600;
}

.auth-form input {
  width: 100%;
  padding: 13px 15px;
  border: 1px solid #e5d9d0;
  border-radius: 8px;
  outline: none;
  background: white;
  color: #302d2a;
  font: inherit;
}

.auth-form input:focus {
  border-color: #b47d65;
  box-shadow: 0 0 0 3px rgb(180 125 101 / 12%);
}

.auth-error,
.auth-success {
  margin: 5px 0;
  font-size: 13px;
}

.auth-error {
  color: #b64242;
}

.auth-success {
  color: #397c55;
}

.auth-submit {
  min-height: 50px;
  margin-top: 12px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
  border: 0;
  border-radius: 7px;
  background: #ad795f;
  color: white;
  font: inherit;
  cursor: pointer;
}

.auth-submit:hover {
  background: #94644e;
}

.auth-submit:disabled {
  opacity: 0.65;
  cursor: wait;
}

.auth-switch {
  margin: 22px 0;
  color: #81766e;
  font-size: 14px;
}

.auth-switch a {
  color: #a87560;
  font-weight: 600;
  text-decoration: none;
}

.auth-back {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #8a7468;
  font-size: 14px;
  text-decoration: none;
}

@media (max-width: 600px) {
  .auth-page {
    padding: 45px 22px;
  }
}
</style>
