<script setup>
import BaseModal from './BaseModal.vue'

defineProps({
  title: { type: String, required: true },
  message: { type: String, required: true },
  confirmText: { type: String, default: 'Удалить' },
  loading: { type: Boolean, default: false },
  error: { type: String, default: '' },
})

const emit = defineEmits(['confirm', 'close'])
</script>

<template>
  <BaseModal :title="title" width="440px" :close-on-overlay="!loading" @close="emit('close')">
    <p class="confirm-text">{{ message }}</p>
    <div v-if="error" class="form-alert">{{ error }}</div>

    <template #footer>
      <button class="btn btn-ghost" type="button" :disabled="loading" @click="emit('close')">Отмена</button>
      <button class="btn btn-danger" type="button" :disabled="loading" @click="emit('confirm')">
        <span v-if="loading" class="btn-spinner" aria-hidden="true"></span>
        {{ loading ? 'Удаление…' : confirmText }}
      </button>
    </template>
  </BaseModal>
</template>
