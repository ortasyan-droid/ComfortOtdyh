
import { ref } from 'vue'
import api from './api'

export const authState = ref(
  Boolean(localStorage.getItem('access_token'))
)

export async function login(email, password) {
  const response = await api.post('/auth/login', {
    email,
    password
  })

  localStorage.setItem('access_token', response.data.access_token)
  localStorage.setItem('user_role', response.data.role)
  localStorage.setItem('user_full_name', response.data.full_name)

  authState.value = true

  return response.data
}

export async function register(email, fullName, password) {
  const response = await api.post('/auth/register', {
    email,
    full_name: fullName,
    password
  })

  return response.data
}

export function logout() {
  localStorage.removeItem('access_token')
  localStorage.removeItem('user_role')
  localStorage.removeItem('user_full_name')

  authState.value = false
}

export function isAuthenticated() {
  return Boolean(localStorage.getItem('access_token'))
}

export function isAdmin() {
  return localStorage.getItem('user_role') === 'admin'
}

export function getUserFullName() {
  return localStorage.getItem('user_full_name') || 'Пользователь'
}
