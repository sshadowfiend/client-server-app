<script setup>
import { useToastsStore } from '../stores/toasts'

const toasts = useToastsStore()

const ICONS = {
  success: '✓',
  error: '!',
  warning: '!',
  info: 'i',
}
</script>

<template>
  <Teleport to="body">
    <div class="toast-container" aria-live="polite">
      <TransitionGroup name="toast">
        <div v-for="toast in toasts.items" :key="toast.id" class="toast" :class="`toast--${toast.type}`">
          <span class="toast__icon" aria-hidden="true">{{ ICONS[toast.type] || 'i' }}</span>
          <span class="toast__text">{{ toast.message }}</span>
          <button class="toast__close" type="button" aria-label="Закрыть уведомление" @click="toasts.remove(toast.id)">
            ×
          </button>
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>
