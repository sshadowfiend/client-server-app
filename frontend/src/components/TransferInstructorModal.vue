<script setup>
import { computed, reactive } from 'vue'
import { fullName } from '../utils/format'
import BaseModal from './BaseModal.vue'

const props = defineProps({
  instructor: { type: Object, required: true },
  departments: { type: Array, default: () => [] },
  submitting: { type: Boolean, default: false },
  error: { type: String, default: '' },
})

const emit = defineEmits(['submit', 'close'])

const form = reactive({ departmentId: '' })
const errors = reactive({ departmentId: '' })

const currentDepartment = computed(
  () => props.departments.find((item) => item.id === props.instructor.department_id) || null,
)

const availableDepartments = computed(() =>
  [...props.departments]
    .filter((item) => item.id !== props.instructor.department_id)
    .sort((a, b) => a.name.localeCompare(b.name, 'ru')),
)

function handleSubmit() {
  errors.departmentId = ''
  if (props.submitting) return

  if (!form.departmentId) {
    errors.departmentId = 'Выберите кафедру для перевода'
    return
  }
  if (form.departmentId === props.instructor.department_id) {
    errors.departmentId = 'Нельзя перевести в ту же самую кафедру'
    return
  }
  emit('submit', form.departmentId)
}
</script>

<template>
  <BaseModal
    title="Перевод преподавателя"
    :subtitle="fullName(instructor)"
    width="520px"
    :close-on-overlay="!submitting"
    @close="emit('close')"
  >
    <form id="transfer-form" class="form" novalidate @submit.prevent="handleSubmit">
      <div class="transfer-flow">
        <div class="transfer-dept">
          <span class="transfer-dept__label">Текущая кафедра</span>
          <span class="transfer-dept__value">{{ currentDepartment?.name || '—' }}</span>
        </div>
        <span class="transfer-arrow" aria-hidden="true">→</span>
        <div class="transfer-dept transfer-dept--target">
          <span class="transfer-dept__label">Новая кафедра</span>
          <span class="transfer-dept__value">
            {{
              availableDepartments.find((item) => item.id === form.departmentId)?.name || 'не выбрана'
            }}
          </span>
        </div>
      </div>

      <div v-if="availableDepartments.length" class="form-field">
        <label class="form-label" for="transfer-department">Кафедра для перевода</label>
        <select
          id="transfer-department"
          v-model="form.departmentId"
          class="input select"
          :class="{ 'input--error': errors.departmentId }"
          :disabled="submitting"
        >
          <option value="" disabled>Выберите кафедру</option>
          <option v-for="department in availableDepartments" :key="department.id" :value="department.id">
            {{ department.name }}
          </option>
        </select>
        <span v-if="errors.departmentId" class="field-error">{{ errors.departmentId }}</span>
      </div>
      <div v-else class="form-alert">Нет других кафедр для перевода.</div>

      <p class="form-hint">
        После перевода запустится автоматическая балансировка групп на обеих кафедрах.
      </p>

      <div v-if="error" class="form-alert">{{ error }}</div>
    </form>

    <template #footer>
      <button class="btn btn-ghost" type="button" :disabled="submitting" @click="emit('close')">Отмена</button>
      <button
        class="btn btn-primary"
        type="submit"
        form="transfer-form"
        :disabled="submitting || !availableDepartments.length"
      >
        <span v-if="submitting" class="btn-spinner" aria-hidden="true"></span>
        {{ submitting ? 'Перевод…' : 'Перевести' }}
      </button>
    </template>
  </BaseModal>
</template>
