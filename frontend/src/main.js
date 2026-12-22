import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import { router } from './router'
import { useDataStore } from './stores/data'
import { useWsStore } from './stores/ws'
import './styles/main.css'

const app = createApp(App)
const pinia = createPinia()
app.use(pinia)
app.use(router)

const ws = useWsStore(pinia)
const data = useDataStore(pinia)

let lastRefreshErrorNotified = false

function refreshAfterWs() {
  data
    .reloadAll({ silent: true })
    .then(() => {
      lastRefreshErrorNotified = false
    })
    .catch(() => {
      if (!lastRefreshErrorNotified) {
        lastRefreshErrorNotified = true
        console.error('Не удалось обновить данные после события WebSocket:', data.error)
      }
    })
}

ws.setListeners({
  onBalance: (event) => {
    if (event.status === 'completed') {
      refreshAfterWs()
    }
  },
  onReconnect: () => {
    refreshAfterWs()
  },
})

ws.connect()

app.mount('#app')
