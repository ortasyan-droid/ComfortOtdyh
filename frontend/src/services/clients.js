
import api from './api'

export async function getClients() {
  const response = await api.get('/clients/')
  return response.data
}

export async function createClient(clientData) {
  const response = await api.post('/clients/', clientData)
  return response.data
}

export async function updateClient(clientId, clientData) {
  const response = await api.put(`/clients/${clientId}`, clientData)
  return response.data
}

export async function deleteClient(clientId) {
  const response = await api.delete(`/clients/${clientId}`)
  return response.data
}
