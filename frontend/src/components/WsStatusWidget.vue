<script setup>
import { computed } from 'vue'
import { useWsStore } from '../stores/ws'

const ws = useWsStore()

const LABELS = {
  connected: 'WebSocket подключён',
  connecting: 'Подключение к WebSocket…',
  reconnecting: 'WebSocket: переподключение…',
  disconnected: 'WebSocket отключён',
}

const label = computed(() => LABELS[ws.status] || ws.status)
const tone = computed(() => {
  if (ws.status === 'connected') return 'ok'
  if (ws.status === 'connecting' || ws.status === 'reconnecting') return 'warn'
  return 'bad'
})
</script>

<template>
  <div class="ws-widget" :class="`ws-widget--${tone}`" role="status" aria-live="polite">
    <span class="ws-indicator" aria-hidden="true"></span>
    <div class="ws-widget__text">
      <span class="ws-widget__title">{{ label }}</span>
      <span v-if="ws.balancing" class="ws-widget__sub">
        <span class="mini-spinner" aria-hidden="true"></span>
        Выполняется балансировка…
      </span>
    </div>
  </div>
</template>
