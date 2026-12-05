
<script setup>
import { ref } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { Plane, ArrowRight, ArrowLeft } from 'lucide-vue-next'
import { login } from '../../services/auth'

const router = useRouter()
const route = useRoute()

const email = ref('')
const password = ref('')
const errorMessage = ref('')
const loading = ref(false)

const handleLogin = async () => {
  console.log('HANDLE LOGIN WORKS')

  errorMessage.value = ''

  if (!email.value || !password.value) {
    errorMessage.value = 'Заполните все поля.'
    console.log('LOGIN: EMPTY FIELDS')
    return
  }

  loading.value = true

  try {
    console.log('LOGIN: SENDING REQUEST')
    console.log('LOGIN EMAIL:', email.value)

    const user = await login(email.value, password.value)

    console.log('LOGIN SUCCESS')
    console.log('USER ROLE:', user.role)
    console.log('USER FULL NAME:', user.full_name)

    const redirect = route.query.redirect

    if (redirect) {
      await router.push(redirect)
    } else if (user.role === 'admin') {
      await router.push('/admin/tours')
    } else {
      await router.push('/account')
    }
  } catch (error) {
    console.error('LOGIN ERROR:', error)
    console.error('LOGIN ERROR RESPONSE:', error.response?.data)
    console.error('LOGIN ERROR STATUS:', error.response?.status)

    errorMessage.value =
      error.response?.data?.detail ||
      error.message ||
      'Не удалось войти. Проверьте email и пароль.'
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

      <h1>С возвращением!</h1>

      <p class="auth-description">
        Войдите в систему управления КомфортОтдых.
      </p>

      <form class="auth-form" @submit.prevent="handleLogin">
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
          placeholder="Введите пароль"
          autocomplete="current-password"
        />

        <p v-if="errorMessage" class="auth-error">
          {{ errorMessage }}
        </p>

        <button
          type="submit"
          class="auth-submit"
          :disabled="loading"
        >
          {{ loading ? 'Выполняется вход...' : 'Войти в аккаунт' }}
          <ArrowRight :size="18" />
        </button>
      </form>

      <p class="auth-switch">
        Нет аккаунта?
        <RouterLink to="/register">
          Зарегистрироваться
        </RouterLink>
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
  padding: 70px 20px 85px;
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
  margin: 0 auto 30px;
  display: grid;
  place-items: center;
  color: white;
  background: #b47d65;
  border-radius: 22px;
}

.auth-eyebrow {
  margin: 0 0 16px;
  color: #a87560;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
}

.auth-content h1 {
  margin: 0;
  color: #302d2a;
  font-size: clamp(30px, 5vw, 42px);
  font-weight: 500;
}

.auth-description {
  margin: 16px 0 32px;
  color: #81766e;
  line-height: 1.6;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 10px;
  text-align: left;
}

.auth-form label {
  margin-top: 8px;
  color: #49413c;
  font-size: 14px;
  font-weight: 600;
}

.auth-form input {
  width: 100%;
  padding: 14px 15px;
  border: 1px solid #e5d9d0;
  border-radius: 8px;
  outline: none;
  background: #fff;
  color: #302d2a;
  font: inherit;
}

.auth-form input:focus {
  border-color: #b47d65;
  box-shadow: 0 0 0 3px rgb(180 125 101 / 12%);
}

.auth-error {
  margin: 5px 0;
  color: #b64242;
  font-size: 13px;
}

.auth-submit {
  min-height: 50px;
  margin-top: 14px;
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
  transition: background 0.2s;
}

.auth-submit:hover {
  background: #94644e;
}

.auth-submit:disabled {
  opacity: 0.65;
  cursor: wait;
}

.auth-switch {
  margin: 24px 0;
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
    min-height: 520px;
    padding: 50px 22px;
  }
}
</style>
