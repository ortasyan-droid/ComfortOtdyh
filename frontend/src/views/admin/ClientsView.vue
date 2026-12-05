
<script setup>
import { ref, onMounted, computed } from 'vue'
import { Plus, Search, Pencil, Trash2, X } from 'lucide-vue-next'
import api from '../../services/api'

import {
  getClients,
  createClient,
  updateClient,
  deleteClient
} from '../../services/clients'

const clients = ref([])
const tours = ref([])
const search = ref('')
const modalOpen = ref(false)
const editingId = ref(null)
const loading = ref(false)
const saving = ref(false)
const deletingId = ref(null)
const error = ref('')
const successMessage = ref('')

const emptyForm = () => ({
  client_number: '',
  full_name: '',
  phone: '',
  tour_id: '',
  status: 'Новая'
})

const form = ref(emptyForm())

const filteredClients = computed(() => {
  const value = search.value.toLowerCase().trim()

  if (!value) return clients.value

  return clients.value.filter(client => {
    const tour = tours.value.find(item => item.id === client.tour_id)

    return (
      String(client.client_number || '').toLowerCase().includes(value) ||
      String(client.full_name || '').toLowerCase().includes(value) ||
      String(client.phone || '').toLowerCase().includes(value) ||
      String(tour?.name || '').toLowerCase().includes(value) ||
      String(client.status || '').toLowerCase().includes(value)
    )
  })
})

function getTourName(tourId) {
  const tour = tours.value.find(item => item.id === tourId)
  return tour ? tour.name : 'Не выбран'
}

function getStatusClass(status) {
  switch (status) {
    case 'Подтверждена':
      return 'status-confirmed'
    case 'Отменена':
      return 'status-cancelled'
    default:
      return 'status-new'
  }
}

async function loadData() {
  loading.value = true
  error.value = ''

  try {
    const [clientsData, toursResponse] = await Promise.all([
      getClients(),
      api.get('/tours/')
    ])

    clients.value = clientsData
    tours.value = toursResponse.data
  } catch (e) {
    console.error('Ошибка загрузки клиентов:', e)
    error.value = 'Не удалось загрузить список клиентов.'
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editingId.value = null
  form.value = emptyForm()
  error.value = ''
  successMessage.value = ''
  modalOpen.value = true
}

function openEdit(client) {
  editingId.value = client.id

  form.value = {
    client_number: client.client_number,
    full_name: client.full_name,
    phone: client.phone,
    tour_id: client.tour_id ?? '',
    status: client.status || 'Новая'
  }

  error.value = ''
  successMessage.value = ''
  modalOpen.value = true
}

function closeModal() {
  if (saving.value) return

  modalOpen.value = false
  error.value = ''
}

async function saveClient() {
  error.value = ''

  const payload = {
    client_number: form.value.client_number.trim(),
    full_name: form.value.full_name.trim(),
    phone: form.value.phone.trim(),
    tour_id: form.value.tour_id
      ? Number(form.value.tour_id)
      : null,
    status: form.value.status || 'Новая'
  }

  if (!payload.client_number) {
    error.value = 'Введите номер клиента.'
    return
  }

  if (payload.full_name.length < 2) {
    error.value = 'Введите ФИО клиента.'
    return
  }

  if (payload.phone.length < 5) {
    error.value = 'Введите корректный номер телефона.'
    return
  }

  saving.value = true

  try {
    if (editingId.value !== null) {
      await updateClient(editingId.value, payload)
      successMessage.value = 'Данные клиента обновлены.'
    } else {
      await createClient(payload)
      successMessage.value = 'Клиент успешно добавлен.'
    }

    modalOpen.value = false
    await loadData()
  } catch (e) {
    error.value =
      e.response?.data?.detail || 'Не удалось сохранить данные клиента.'
  } finally {
    saving.value = false
  }
}

async function removeClient(client) {
  if (!confirm(`Удалить клиента «${client.full_name}»?`)) return

  deletingId.value = client.id
  error.value = ''
  successMessage.value = ''

  try {
    await deleteClient(client.id)
    successMessage.value = 'Клиент удалён.'
    await loadData()
  } catch (e) {
    error.value =
      e.response?.data?.detail || 'Не удалось удалить клиента.'
  } finally {
    deletingId.value = null
  }
}

onMounted(loadData)
</script>

<template>
  <div class="clients-page">
    <div class="eyebrow">УПРАВЛЕНИЕ ДАННЫМИ</div>

    <div class="page-heading">
      <div>
        <h1>Клиенты</h1>
        <p>Информация о клиентах туристической компании</p>
      </div>

      <button
        class="add-button"
        type="button"
        @click="openCreate"
      >
        <Plus :size="18" />
        Добавить клиента
      </button>
    </div>

    <div class="toolbar">
      <div class="search-field">
        <Search :size="18" />

        <input
          v-model="search"
          type="search"
          placeholder="Поиск по имени, номеру, телефону или статусу..."
        />
      </div>

      <span class="records-count">
        Записей: {{ filteredClients.length }}
      </span>
    </div>

    <p v-if="error && !modalOpen" class="message error">
      {{ error }}
    </p>

    <p v-if="successMessage" class="message success">
      {{ successMessage }}
    </p>

    <div v-if="loading" class="empty-state">
      Загрузка...
    </div>

    <div v-else-if="filteredClients.length" class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>Номер</th>
            <th>ФИО клиента</th>
            <th>Телефон</th>
            <th>Тур</th>
            <th>Статус заявки</th>
            <th>Действия</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="client in filteredClients" :key="client.id">
            <td>{{ client.client_number }}</td>
            <td class="client-name">{{ client.full_name }}</td>
            <td>{{ client.phone }}</td>
            <td>{{ getTourName(client.tour_id) }}</td>

            <td>
              <span
                class="status-badge"
                :class="getStatusClass(client.status)"
              >
                {{ client.status || 'Новая' }}
              </span>
            </td>

            <td>
              <div class="actions">
                <button
                  class="icon-button"
                  type="button"
                  title="Редактировать"
                  @click="openEdit(client)"
                >
                  <Pencil :size="16" />
                </button>

                <button
                  class="icon-button delete"
                  type="button"
                  title="Удалить"
                  :disabled="deletingId === client.id"
                  @click="removeClient(client)"
                >
                  <Trash2 :size="16" />
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="!loading" class="empty-state">
      <h2>
        {{ search ? 'Клиенты не найдены' : 'Клиентов пока нет' }}
      </h2>

      <p>
        {{
          search
            ? 'Попробуй изменить поисковый запрос.'
            : 'Добавь первого клиента компании.'
        }}
      </p>
    </div>

    <div
      v-if="modalOpen"
      class="modal-overlay"
      @click.self="closeModal"
    >
      <div class="modal">
        <div class="modal-header">
          <h2>
            {{ editingId !== null ? 'Редактировать клиента' : 'Новый клиент' }}
          </h2>

          <button
            class="icon-button"
            type="button"
            :disabled="saving"
            @click="closeModal"
          >
            <X :size="20" />
          </button>
        </div>

        <form @submit.prevent="saveClient">
          <label>
            Номер клиента
            <input
              v-model="form.client_number"
              type="text"
              placeholder="Например, CL-001"
              maxlength="50"
              required
            />
          </label>

          <label>
            ФИО
            <input
              v-model="form.full_name"
              type="text"
              placeholder="Фамилия Имя Отчество"
              minlength="2"
              maxlength="150"
              required
            />
          </label>

          <label>
            Номер телефона
            <input
              v-model="form.phone"
              type="tel"
              placeholder="+7 900 000-00-00"
              maxlength="30"
              required
            />
          </label>

          <label>
            Тур
            <select v-model="form.tour_id">
              <option value="">Не выбран</option>

              <option
                v-for="tour in tours"
                :key="tour.id"
                :value="tour.id"
              >
                {{ tour.name }}
              </option>
            </select>
          </label>

          <label>
            Статус заявки
            <select v-model="form.status">
              <option value="Новая">Новая</option>
              <option value="Подтверждена">Подтверждена</option>
              <option value="Отменена">Отменена</option>
            </select>
          </label>

          <p v-if="error" class="error-message">
            {{ error }}
          </p>

          <div class="modal-actions">
            <button
              class="cancel-button"
              type="button"
              :disabled="saving"
              @click="closeModal"
            >
              Отмена
            </button>

            <button
              class="save-button"
              type="submit"
              :disabled="saving"
            >
              {{ saving ? 'Сохранение...' : 'Сохранить' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<style scoped>
.clients-page {
  color: var(--ink);
  font-family: var(--body-font);
}

.eyebrow {
  margin-bottom: 10px;
  color: var(--terracotta);
  font-size: 13px;
  letter-spacing: 1.5px;
}

.page-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  margin-bottom: 28px;
}

.page-heading h1 {
  margin: 0;
  color: var(--ink);
  font-family: var(--heading-font);
  font-size: clamp(29px, 4vw, 38px);
  font-weight: 500;
}

.page-heading p {
  margin: 9px 0 0;
  color: var(--muted);
  font-size: 16px;
}

.add-button,
.save-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 9px;
  padding: 11px 17px;
  border: 1px solid var(--terracotta);
  background: var(--terracotta);
  color: #fff;
  font-family: var(--body-font);
  font-size: 15px;
  cursor: pointer;
}

.add-button:hover,
.save-button:hover:not(:disabled) {
  background: #95634f;
}

.toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 18px;
}

.search-field {
  width: min(100%, 430px);
  height: 44px;
  padding: 0 13px;
  display: flex;
  align-items: center;
  gap: 10px;
  color: var(--muted);
  background: var(--white);
  border: 1px solid var(--line);
}

.search-field input {
  width: 100%;
  border: 0;
  outline: 0;
  color: var(--ink);
  background: transparent;
  font-family: var(--body-font);
  font-size: 15px;
}

.records-count {
  color: var(--muted);
  font-size: 14px;
}

.table-wrapper {
  overflow-x: auto;
  background: var(--white);
  border: 1px solid var(--line);
}

table {
  width: 100%;
  border-collapse: collapse;
  font-family: var(--body-font);
  font-size: 15px;
}

th,
td {
  padding: 14px 15px;
  text-align: left;
  border-bottom: 1px solid var(--line);
}

th {
  color: var(--muted);
  font-weight: 600;
  background: var(--paper);
}

td {
  color: var(--ink);
}

.client-name {
  font-weight: 600;
}

.actions {
  display: flex;
  gap: 8px;
}

.icon-button {
  display: grid;
  place-items: center;
  padding: 7px;
  border: 1px solid var(--line);
  background: var(--white);
  color: #77736d;
  cursor: pointer;
}

.icon-button:hover {
  color: var(--terracotta);
  background: var(--paper);
}

.icon-button.delete {
  color: #b85c52;
}

.icon-button:disabled {
  opacity: 0.5;
  cursor: wait;
}

.status-badge {
  display: inline-block;
  padding: 6px 10px;
  font-size: 13px;
  white-space: nowrap;
}

.status-new {
  color: #966a2e;
  background: #f8edda;
}

.status-confirmed {
  color: #397c55;
  background: #eaf5ed;
}

.status-cancelled {
  color: #a33b3b;
  background: #faeaea;
}

.empty-state {
  min-height: 220px;
  padding: 35px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  background: var(--white);
  border: 1px solid var(--line);
}

.empty-state h2 {
  margin: 0;
  color: var(--ink);
  font-family: var(--heading-font);
  font-weight: 500;
}

.empty-state p {
  color: var(--muted);
}

.message {
  margin: 14px 0;
  padding: 11px 13px;
  font-size: 14px;
}

.error {
  color: #a33b3b;
  background: #faeaea;
  border: 1px solid #efd0ce;
}

.success {
  color: #397c55;
  background: #eaf5ed;
  border: 1px solid #d5e9d9;
}

.modal-overlay {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: grid;
  place-items: center;
  padding: 20px;
  background: rgba(35, 30, 25, 0.45);
}

.modal {
  width: min(100%, 520px);
  max-height: 90vh;
  overflow-y: auto;
  padding: 25px;
  background: var(--white);
  border: 1px solid var(--line);
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 22px;
}

.modal-header h2 {
  margin: 0;
  color: var(--ink);
  font-family: var(--heading-font);
  font-size: 23px;
  font-weight: 500;
}

.modal form {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.modal label {
  display: flex;
  flex-direction: column;
  gap: 7px;
  color: var(--muted);
  font-size: 15px;
}

.modal label input,
.modal label select {
  width: 100%;
  min-height: 43px;
  padding: 10px 11px;
  border: 1px solid var(--line);
  border-radius: 0;
  outline: none;
  background: var(--white);
  color: var(--ink);
  font-family: var(--body-font);
  font-size: 15px;
}

.modal label input:focus,
.modal label select:focus {
  border-color: var(--terracotta);
}

.modal label input::placeholder {
  color: #aaa19a;
}

.error-message {
  margin: 0;
  color: #b85c52;
  font-size: 14px;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 5px;
}

.cancel-button {
  padding: 10px 17px;
  border: 1px solid var(--line);
  background: var(--white);
  color: var(--ink);
  font-family: var(--body-font);
  font-size: 15px;
  cursor: pointer;
}

.cancel-button:hover {
  background: var(--paper);
}

.save-button:disabled {
  opacity: 0.6;
  cursor: wait;
}

@media (max-width: 650px) {
  .page-heading,
  .toolbar {
    align-items: flex-start;
    flex-direction: column;
  }

  .search-field {
    width: 100%;
  }

  .modal {
    padding: 20px;
  }

  .modal-actions {
    flex-direction: column-reverse;
  }

  .modal-actions button {
    width: 100%;
  }
}
</style>
