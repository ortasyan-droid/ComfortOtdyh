
<script setup>
import { ref, onMounted, computed } from 'vue'
import { Plus, Search, Pencil, Trash2, X, ImagePlus } from 'lucide-vue-next'
import api from '../../services/api'

const tours = ref([])
const countries = ref([])
const search = ref('')
const modalOpen = ref(false)
const editingId = ref(null)
const loading = ref(false)
const saving = ref(false)
const error = ref('')

const selectedImage = ref(null)
const imagePreview = ref('')
const currentImagePath = ref('')

const emptyForm = () => ({
  tour_number: '',
  name: '',
  description: '',
  price: '',
  duration_days: '',
  country_id: ''
})

const form = ref(emptyForm())

const filteredTours = computed(() => {
  const value = search.value.toLowerCase().trim()

  return tours.value.filter(tour =>
    String(tour.name || '').toLowerCase().includes(value) ||
    String(tour.tour_number || '').toLowerCase().includes(value) ||
    String(tour.country?.name || '').toLowerCase().includes(value)
  )
})

function imageUrl(path) {
  if (!path) return ''
  return `http://127.0.0.1:8000${path}`
}

function clearSelectedImage() {
  if (imagePreview.value) {
    URL.revokeObjectURL(imagePreview.value)
  }

  selectedImage.value = null
  imagePreview.value = ''
}

function selectImage(event) {
  const file = event.target.files?.[0]

  if (!file) return

  const allowedTypes = ['image/jpeg', 'image/png', 'image/webp']

  if (!allowedTypes.includes(file.type)) {
    error.value = 'Выбери изображение JPG, PNG или WEBP.'
    event.target.value = ''
    return
  }

  if (file.size > 5 * 1024 * 1024) {
    error.value = 'Размер фотографии не должен превышать 5 МБ.'
    event.target.value = ''
    return
  }

  error.value = ''
  clearSelectedImage()

  selectedImage.value = file
  imagePreview.value = URL.createObjectURL(file)
}

async function loadData() {
  loading.value = true

  try {
    const [toursResponse, countriesResponse] = await Promise.all([
      api.get('/tours/'),
      api.get('/countries/')
    ])

    tours.value = toursResponse.data
    countries.value = countriesResponse.data
  } catch (e) {
    console.error('Ошибка загрузки туров:', e)
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editingId.value = null
  form.value = emptyForm()
  currentImagePath.value = ''
  clearSelectedImage()
  error.value = ''
  modalOpen.value = true
}

function openEdit(tour) {
  editingId.value = tour.id

  form.value = {
    tour_number: tour.tour_number,
    name: tour.name,
    description: tour.description || '',
    price: tour.price,
    duration_days: tour.duration_days,
    country_id: tour.country_id
  }

  currentImagePath.value = tour.image_path || ''
  clearSelectedImage()
  error.value = ''
  modalOpen.value = true
}

function closeModal() {
  if (saving.value) return

  modalOpen.value = false
  error.value = ''
  clearSelectedImage()
}

async function saveTour() {
  error.value = ''

  if (!form.value.country_id) {
    error.value = 'Выбери страну.'
    return
  }

  if (Number(form.value.price) <= 0) {
    error.value = 'Укажи корректную стоимость тура.'
    return
  }

  if (Number(form.value.duration_days) <= 0) {
    error.value = 'Укажи длительность тура.'
    return
  }

  const payload = {
    tour_number: form.value.tour_number.trim(),
    name: form.value.name.trim(),
    description: form.value.description.trim(),
    price: Number(form.value.price),
    duration_days: Number(form.value.duration_days),
    country_id: Number(form.value.country_id)
  }

  saving.value = true

  try {
    let savedTour

    if (editingId.value !== null) {
      const response = await api.put(
        `/tours/${editingId.value}`,
        payload
      )
      savedTour = response.data
    } else {
      const response = await api.post('/tours/', payload)
      savedTour = response.data

      // сохраняем id, чтобы повторно не создавать тур при ошибке загрузки фото
      editingId.value = savedTour.id
    }

    if (selectedImage.value) {
      const imageData = new FormData()
      imageData.append('image', selectedImage.value)

      const imageResponse = await api.post(
        `/images/tours/${savedTour.id}`,
        imageData,
        {
          headers: {
            'Content-Type': 'multipart/form-data'
          }
        }
      )

      currentImagePath.value = imageResponse.data.image_path
    }

    modalOpen.value = false
    clearSelectedImage()
    await loadData()
  } catch (e) {
    error.value =
      e.response?.data?.detail || 'Не удалось сохранить тур или фотографию.'
  } finally {
    saving.value = false
  }
}

async function deleteTour(tour) {
  if (!confirm(`Удалить тур «${tour.name}»?`)) return

  try {
    await api.delete(`/tours/${tour.id}`)
    await loadData()
  } catch (e) {
    alert(e.response?.data?.detail || 'Ошибка удаления')
  }
}

onMounted(loadData)
</script>

<template>
  <div class="tours-page">
    <div class="eyebrow">УПРАВЛЕНИЕ ДАННЫМИ</div>

    <div class="page-heading">
      <div>
        <h1>Туры</h1>
        <p>Управление туристическими предложениями</p>
      </div>

      <button class="add-button" type="button" @click="openCreate">
        <Plus :size="18" />
        Добавить тур
      </button>
    </div>

    <div class="toolbar">
      <div class="search-field">
        <Search :size="18" />
        <input v-model="search" placeholder="Поиск тура..." />
      </div>

      <span class="records-count">
        Записей: {{ filteredTours.length }}
      </span>
    </div>

    <div v-if="loading" class="empty-state">
      Загрузка...
    </div>

    <div v-else-if="filteredTours.length" class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>Фото</th>
            <th>Номер</th>
            <th>Название</th>
            <th>Страна</th>
            <th>Длительность</th>
            <th>Цена</th>
            <th>Действия</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="tour in filteredTours" :key="tour.id">
            <td>
              <img
                v-if="tour.image_path"
                :src="imageUrl(tour.image_path)"
                :alt="tour.name"
                class="tour-thumbnail"
              />
              <span v-else class="no-image">—</span>
            </td>

            <td>{{ tour.tour_number }}</td>
            <td>{{ tour.name }}</td>
            <td>{{ tour.country?.name || tour.country_id }}</td>
            <td>{{ tour.duration_days }} дней</td>
            <td>{{ Number(tour.price).toLocaleString('ru-RU') }} ₽</td>

            <td>
              <div class="actions">
                <button
                  class="icon-button"
                  type="button"
                  title="Редактировать"
                  @click="openEdit(tour)"
                >
                  <Pencil :size="16" />
                </button>

                <button
                  class="icon-button delete"
                  type="button"
                  title="Удалить"
                  @click="deleteTour(tour)"
                >
                  <Trash2 :size="16" />
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else class="empty-state">
      <h2>Туров пока нет</h2>
      <p>Добавь первое туристическое предложение.</p>
    </div>

    <!-- Форма тура -->
    <div
      v-if="modalOpen"
      class="modal-overlay"
      @click.self="closeModal"
    >
      <div class="modal">
        <div class="modal-header">
          <h2>
            {{ editingId !== null ? 'Редактировать тур' : 'Новый тур' }}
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

        <form @submit.prevent="saveTour">
          <label>
            Номер тура
            <input
              v-model="form.tour_number"
              type="text"
              placeholder="Например, TOUR-001"
              required
              maxlength="50"
            />
          </label>

          <label>
            Название
            <input
              v-model="form.name"
              type="text"
              placeholder="Название тура"
              required
              minlength="2"
              maxlength="150"
            />
          </label>

          <label>
            Страна
            <select v-model="form.country_id" required>
              <option value="" disabled>Выбери страну</option>

              <option
                v-for="country in countries"
                :key="country.id"
                :value="country.id"
              >
                {{ country.name }}
              </option>
            </select>
          </label>

          <label>
            Описание
            <textarea
              v-model="form.description"
              rows="3"
              placeholder="Описание туристического предложения"
            ></textarea>
          </label>

          <div class="form-row">
            <label>
              Цена (₽)
              <input
                v-model="form.price"
                type="number"
                min="0.01"
                step="0.01"
                required
              />
            </label>

            <label>
              Длительность (дни)
              <input
                v-model="form.duration_days"
                type="number"
                min="1"
                step="1"
                required
              />
            </label>
          </div>

          <label class="image-label">
            Фотография тура
            <input
              type="file"
              accept=".jpg,.jpeg,.png,.webp,image/jpeg,image/png,image/webp"
              @change="selectImage"
            />
            <span class="field-hint">JPG, PNG или WEBP, до 5 МБ</span>
          </label>

          <div v-if="imagePreview || currentImagePath" class="image-preview">
            <img
              :src="imagePreview || imageUrl(currentImagePath)"
              alt="Предварительный просмотр фотографии тура"
            />

            <button
              v-if="selectedImage"
              type="button"
              class="remove-image"
              @click="clearSelectedImage"
            >
              Убрать выбранное фото
            </button>
          </div>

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
.tours-page {
  color: var(--ink);
  font-family: var(--body-font, 'PT Sans Narrow', sans-serif);
}

.eyebrow {
  margin-bottom: 10px;
  color: var(--terracotta);
  font-size: 13px;
  letter-spacing: 1.5px;
}

.page-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 28px;
}

.page-heading h1 {
  margin: 0;
  color: var(--ink);
  font-family: var(--heading-font, 'Comfortaa', sans-serif);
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
  justify-content: space-between;
  align-items: center;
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
  padding: 13px 15px;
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

.tour-thumbnail {
  width: 65px;
  height: 48px;
  display: block;
  object-fit: cover;
}

.no-image {
  color: var(--muted);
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
  cursor: not-allowed;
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

/* Форма тура */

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
  margin-bottom: 22px;
}

.modal-header h2 {
  margin: 0;
  color: var(--ink);
  font-family: var(--heading-font, 'Comfortaa', sans-serif);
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
  font-family: var(--body-font);
  font-size: 15px;
}

.modal label input,
.modal label select,
.modal label textarea {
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

.modal label textarea {
  min-height: 85px;
  resize: vertical;
}

.modal label input:focus,
.modal label select:focus,
.modal label textarea:focus {
  border-color: var(--terracotta);
}

.modal label input::placeholder,
.modal label textarea::placeholder {
  color: #aaa19a;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
}

.image-label input[type="file"] {
  padding: 9px;
  cursor: pointer;
}

.field-hint {
  color: var(--muted);
  font-size: 12px;
}

.image-preview {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 9px;
}

.image-preview img {
  width: 100%;
  max-height: 190px;
  display: block;
  object-fit: cover;
  border: 1px solid var(--line);
}

.remove-image {
  padding: 6px 10px;
  color: #a34d48;
  background: transparent;
  border: 1px solid var(--line);
  font-family: var(--body-font);
  font-size: 13px;
  cursor: pointer;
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

@media (max-width: 600px) {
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

  .form-row {
    grid-template-columns: 1fr;
  }

  .modal-actions {
    flex-direction: column-reverse;
  }

  .modal-actions button {
    width: 100%;
  }
}
</style>
