import { defineStore } from 'pinia'
import { ref } from 'vue'

let nextId = 1

export const useToastsStore = defineStore('toasts', () => {
  const items = ref([])

  function remove(id) {
    items.value = items.value.filter((item) => item.id !== id)
  }

  function push(message, type = 'info', duration = 4500) {
    const id = nextId++
    items.value.push({ id, message, type })
    if (duration > 0) {
      window.setTimeout(() => remove(id), duration)
    }
    return id
  }

  return {
    items,
    remove,
    success: (message) => push(message, 'success'),
    error: (message) => push(message, 'error', 7000),
    info: (message) => push(message, 'info'),
    warning: (message) => push(message, 'warning', 6000),
  }
})
