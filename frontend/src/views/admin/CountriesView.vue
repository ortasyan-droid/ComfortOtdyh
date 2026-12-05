
<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { Globe2, Plus, Trash2, RefreshCw, ImagePlus } from 'lucide-vue-next'

import {
  getCountries,
  createCountry,
  uploadCountryImage,
  deleteCountry
} from '../../services/countries'

const countries = ref([])
const countryName = ref('')
const selectedImage = ref(null)
const imagePreview = ref('')
const loading = ref(false)
const saving = ref(false)
const deletingId = ref(null)
const errorMessage = ref('')
const successMessage = ref('')

function imageUrl(path) {
  return path ? `http://127.0.0.1:8000${path}` : ''
}

function clearPreview() {
  if (imagePreview.value) {
    URL.revokeObjectURL(imagePreview.value)
  }

  imagePreview.value = ''
  selectedImage.value = null
}

function selectImage(event) {
  const file = event.target.files?.[0]

  if (!file) return

  const allowedTypes = ['image/jpeg', 'image/png', 'image/webp']

  if (!allowedTypes.includes(file.type)) {
    errorMessage.value = 'Выбери фотографию в формате JPG, PNG или WEBP.'
    event.target.value = ''
    return
  }

  if (file.size > 5 * 1024 * 1024) {
    errorMessage.value = 'Размер фотографии не должен превышать 5 МБ.'
    event.target.value = ''
    return
  }

  errorMessage.value = ''
  clearPreview()

  selectedImage.value = file
  imagePreview.value = URL.createObjectURL(file)
}

async function loadCountries() {
  loading.value = true
  errorMessage.value = ''

  try {
    countries.value = await getCountries()
  } catch (error) {
    errorMessage.value = 'Не удалось загрузить список стран.'
    console.error(error)
  } finally {
    loading.value = false
  }
}

async function addCountry() {
  const name = countryName.value.trim()

  if (name.length < 2) {
    errorMessage.value = 'Введите название страны.'
    return
  }

  saving.value = true
  errorMessage.value = ''
  successMessage.value = ''

  try {
    const country = await createCountry(name)

    if (selectedImage.value) {
      try {
        await uploadCountryImage(country.id, selectedImage.value)
        successMessage.value = 'Страна и фотография успешно добавлены.'
      } catch (error) {
        successMessage.value = 'Страна добавлена, но фотографию загрузить не удалось.'
        console.error(error)
      }
    } else {
      successMessage.value = 'Страна успешно добавлена.'
    }

    countryName.value = ''
    clearPreview()
    await loadCountries()
  } catch (error) {
    errorMessage.value =
      error.response?.data?.detail || 'Не удалось добавить страну.'
  } finally {
    saving.value = false
  }
}

async function replaceCountryImage(event, country) {
  const file = event.target.files?.[0]

  if (!file) return

  const allowedTypes = ['image/jpeg', 'image/png', 'image/webp']

  if (!allowedTypes.includes(file.type)) {
    errorMessage.value = 'Поддерживаются JPG, PNG и WEBP.'
    event.target.value = ''
    return
  }

  if (file.size > 5 * 1024 * 1024) {
    errorMessage.value = 'Размер фотографии не должен превышать 5 МБ.'
    event.target.value = ''
    return
  }

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await uploadCountryImage(country.id, file)
    successMessage.value = `Фотография страны «${country.name}» обновлена.`
    await loadCountries()
  } catch (error) {
    errorMessage.value =
      error.response?.data?.detail || 'Не удалось загрузить фотографию.'
  } finally {
    event.target.value = ''
  }
}

async function removeCountry(country) {
  if (!confirm(`Удалить страну «${country.name}»?`)) return

  deletingId.value = country.id
  errorMessage.value = ''
  successMessage.value = ''

  try {
    await deleteCountry(country.id)
    successMessage.value = 'Страна удалена.'
    await loadCountries()
  } catch (error) {
    errorMessage.value =
      error.response?.data?.detail || 'Не удалось удалить страну.'
  } finally {
    deletingId.value = null
  }
}

onMounted(loadCountries)
onBeforeUnmount(clearPreview)
</script>

<template>
  <div class="countries-page">
    <div class="page-heading">
      <div>
        <div class="eyebrow">УПРАВЛЕНИЕ ДАННЫМИ</div>
        <h1>Страны</h1>
        <p>Управление туристическими направлениями</p>
      </div>

      <button
        class="refresh-button"
        type="button"
        :disabled="loading"
        @click="loadCountries"
      >
        <RefreshCw :size="16" />
        Обновить
      </button>
    </div>

    <section class="country-form">
      <h2>Добавить страну</h2>

      <form @submit.prevent="addCountry">
        <input
          v-model="countryName"
          type="text"
          placeholder="Название страны"
          maxlength="100"
          required
        />

        <label class="file-button">
          <ImagePlus :size="17" />
          Выбрать фото
          <input
            type="file"
            accept="image/jpeg,image/png,image/webp"
            @change="selectImage"
          />
        </label>

        <button type="submit" :disabled="saving">
          <Plus :size="17" />
          {{ saving ? 'Добавление...' : 'Добавить' }}
        </button>
      </form>

      <div v-if="imagePreview" class="image-preview">
        <img :src="imagePreview" alt="Предварительный просмотр фотографии" />
        <div>
          <span>{{ selectedImage?.name }}</span>
          <button type="button" @click="clearPreview">
            Убрать фото
          </button>
        </div>
      </div>

      <p class="form-hint">
        Поддерживаются JPG, PNG и WEBP. Максимальный размер — 5 МБ.
      </p>
    </section>

    <p v-if="errorMessage" class="message error">
      {{ errorMessage }}
    </p>

    <p v-if="successMessage" class="message success">
      {{ successMessage }}
    </p>

    <section class="country-list">
      <div class="list-heading">
        <div>
          <h2>
            <Globe2 :size="19" />
            Список стран
          </h2>
          <p>Всего записей: {{ countries.length }}</p>
        </div>
      </div>

      <div v-if="loading" class="empty-state">
        Загрузка данных...
      </div>

      <div v-else-if="countries.length === 0" class="empty-state">
        Стран пока нет. Добавь первое направление.
      </div>

      <div v-else class="table-wrapper">
        <table>
          <thead>
            <tr>
              <th>Фото</th>
              <th>ID</th>
              <th>Название страны</th>
              <th>Действия</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="country in countries" :key="country.id">
              <td>
                <img
                  v-if="country.image_path"
                  :src="imageUrl(country.image_path)"
                  :alt="country.name"
                  class="country-thumbnail"
                />
                <span v-else class="no-image">Нет фото</span>
              </td>

              <td>{{ country.id }}</td>
              <td class="country-name">{{ country.name }}</td>

              <td>
                <div class="actions">
                  <label class="upload-button" title="Загрузить фотографию">
                    <ImagePlus :size="16" />
                    Фото
                    <input
                      type="file"
                      accept="image/jpeg,image/png,image/webp"
                      @change="replaceCountryImage($event, country)"
                    />
                  </label>

                  <button
                    class="delete-button"
                    type="button"
                    :disabled="deletingId === country.id"
                    @click="removeCountry(country)"
                  >
                    <Trash2 :size="16" />
                    Удалить
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>
</template>

<style scoped>
.countries-page {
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
  margin: 8px 0 0;
  color: var(--muted);
  font-size: 16px;
}

.refresh-button,
.file-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 14px;
  color: var(--terracotta);
  background: var(--white);
  border: 1px solid var(--line);
  font-family: var(--body-font);
  font-size: 15px;
  cursor: pointer;
}

.refresh-button:disabled {
  opacity: 0.5;
  cursor: wait;
}

.country-form,
.country-list {
  padding: 22px;
  background: var(--white);
  border: 1px solid var(--line);
}

.country-form {
  margin-bottom: 20px;
}

.country-form h2,
.list-heading h2 {
  margin: 0;
  color: var(--ink);
  font-family: var(--heading-font);
  font-size: 20px;
  font-weight: 500;
}

.country-form form {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 17px;
}

.country-form form > input {
  min-width: 180px;
  min-height: 43px;
  flex: 1;
  padding: 10px 12px;
  border: 1px solid var(--line);
  outline: none;
  color: var(--ink);
  font-family: var(--body-font);
  font-size: 15px;
}

.country-form form > input:focus {
  border-color: var(--terracotta);
}

.file-button {
  position: relative;
  min-height: 43px;
  color: var(--ink);
  overflow: hidden;
}

.file-button input,
.upload-button input {
  position: absolute;
  width: 1px;
  height: 1px;
  opacity: 0;
}

.country-form form > button {
  min-height: 43px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 0 18px;
  color: #fff;
  background: var(--terracotta);
  border: 1px solid var(--terracotta);
  font-family: var(--body-font);
  font-size: 15px;
  cursor: pointer;
}

.country-form form > button:hover:not(:disabled) {
  background: #95634f;
}

.country-form form > button:disabled {
  opacity: 0.6;
  cursor: wait;
}

.image-preview {
  margin-top: 15px;
  display: flex;
  align-items: center;
  gap: 14px;
}

.image-preview img {
  width: 100px;
  height: 72px;
  object-fit: cover;
  border: 1px solid var(--line);
}

.image-preview div {
  display: flex;
  flex-direction: column;
  gap: 8px;
  color: var(--muted);
  font-size: 13px;
}

.image-preview button {
  width: fit-content;
  padding: 5px 0;
  color: var(--terracotta);
  background: none;
  border: 0;
  font-family: var(--body-font);
  cursor: pointer;
}

.form-hint {
  margin: 12px 0 0;
  color: var(--muted);
  font-size: 13px;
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

.list-heading {
  margin-bottom: 18px;
}

.list-heading h2 {
  display: flex;
  align-items: center;
  gap: 9px;
}

.list-heading h2 svg {
  color: var(--terracotta);
}

.list-heading p {
  margin: 7px 0 0;
  color: var(--muted);
  font-size: 14px;
}

.table-wrapper {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-family: var(--body-font);
  font-size: 15px;
}

th {
  padding: 13px;
  color: var(--muted);
  background: var(--paper);
  font-weight: 600;
}

td {
  padding: 12px 13px;
  color: var(--ink);
  border-bottom: 1px solid var(--line);
}

.country-name {
  font-weight: 600;
}

.country-thumbnail {
  width: 70px;
  height: 48px;
  display: block;
  object-fit: cover;
}

.no-image {
  color: var(--muted);
  font-size: 13px;
}

.actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.upload-button,
.delete-button {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  padding: 7px 10px;
  overflow: hidden;
  color: var(--terracotta);
  background: transparent;
  border: 1px solid var(--line);
  font-family: var(--body-font);
  font-size: 14px;
  cursor: pointer;
}

.upload-button:hover {
  background: var(--paper);
}

.delete-button {
  color: #a34d48;
  border-color: #ead8d4;
}

.delete-button:hover {
  background: #fbefed;
}

.delete-button:disabled {
  opacity: 0.5;
  cursor: wait;
}

.empty-state {
  padding: 35px 15px;
  color: var(--muted);
  text-align: center;
  font-size: 15px;
}

@media (max-width: 600px) {
  .page-heading {
    align-items: flex-start;
  }

  .country-form,
  .country-list {
    padding: 17px;
  }

  .country-form form {
    flex-direction: column;
  }

  .country-form form > input,
  .country-form form > button,
  .country-form form > .file-button {
    width: 100%;
  }
}
</style>
