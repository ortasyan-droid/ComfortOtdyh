
import api from './api'

export async function getCountries() {
  const response = await api.get('/countries/')
  return response.data
}

export async function createCountry(name) {
  const response = await api.post('/countries/', { name })
  return response.data
}

export async function uploadCountryImage(countryId, image) {
  const formData = new FormData()
  formData.append('image', image)

  const response = await api.post(
    `/images/countries/${countryId}`,
    formData
  )

  return response.data
}

export async function deleteCountry(id) {
  const response = await api.delete(`/countries/${id}`)
  return response.data
}
