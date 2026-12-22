<script setup>
import { reactive } from 'vue'
import { todayIso } from '../utils/format'
import BaseModal from './BaseModal.vue'

const props = defineProps({
  mode: { type: String, default: 'create' },
  student: { type: Object, default: null },
  departments: { type: Array, default: () => [] },
  submitting: { type: Boolean, default: false },
  error: { type: String, default: '' },
})

const emit = defineEmits(['submit', 'close'])

const isEdit = props.mode === 'edit'
const form = reactive({
  firstName: props.student?.first_name || '',
  lastName: props.student?.last_name || '',
  birthDate: props.student?.birth_date || '',
  departmentId: '',
})

const errors = reactive({
  firstName: '',
  lastName: '',
  birthDate: '',
  departmentId: '',
})

const maxDate = todayIso()
const minDate = '1900-01-01'

const sortedDepartments = [...props.departments].sort((a, b) =>
  a.name.localeCompare(b.name, 'ru'),
)

function clearErrors() {
  errors.firstName = ''
  errors.lastName = ''
  errors.birthDate = ''
  errors.departmentId = ''
}

function validate() {
  clearErrors()
  let valid = true

  const first = form.firstName.trim()
  const last = form.lastName.trim()

  if (first.length < 2 || first.length > 30) {
    errors.firstName = 'Имя должно содержать от 2 до 30 символов'
    valid = false
  }
  if (last.length < 2 || last.length > 30) {
    errors.lastName = 'Фамилия должна содержать от 2 до 30 символов'
    valid = false
  }
  if (!form.birthDate) {
    errors.birthDate = 'Укажите дату рождения'
    valid = false
  } else if (!/^\d{4}-\d{2}-\d{2}$/.test(form.birthDate)) {
    errors.birthDate = 'Некорректная дата'
    valid = false
  } else if (form.birthDate > maxDate) {
    errors.birthDate = 'Дата рождения не может быть в будущем'
    valid = false
  } else if (form.birthDate < minDate) {
    errors.birthDate = 'Дата рождения не может быть раньше 1900 года'
    valid = false
  }
  if (!isEdit && !form.departmentId) {
    errors.departmentId = 'Выберите кафедру'
    valid = false
  }

  return valid
}

function handleSubmit() {
  if (props.submitting || !validate()) return

  const payload = {
    first_name: form.firstName.trim(),
    last_name: form.lastName.trim(),
    birth_date: form.birthDate,
  }
  if (!isEdit) {
    payload.department_id = form.departmentId
  }
  emit('submit', payload)
}
</script>

<template>
  <BaseModal
    :title="isEdit ? 'Редактирование студента' : 'Зачисление студента'"
    :subtitle="
      isEdit ? 'Измените личные данные студента' : 'Заполните данные нового студента'
    "
    width="560px"
    :close-on-overlay="!submitting"
    @close="emit('close')"
  >
    <form id="student-form" class="form" novalidate @submit.prevent="handleSubmit">
      <div class="form-row">
        <div class="form-field">
          <label class="form-label" for="student-last-name">Фамилия</label>
          <input
            id="student-last-name"
            v-model="form.lastName"
            class="input"
            :class="{ 'input--error': errors.lastName }"
            type="text"
            maxlength="40"
            placeholder="Иванов"
            :disabled="submitting"
            autocomplete="off"
          />
          <span v-if="errors.lastName" class="field-error">{{ errors.lastName }}</span>
        </div>

        <div class="form-field">
          <label class="form-label" for="student-first-name">Имя</label>
          <input
            id="student-first-name"
            v-model="form.firstName"
            class="input"
            :class="{ 'input--error': errors.firstName }"
            type="text"
            maxlength="40"
            placeholder="Иван"
            :disabled="submitting"
            autocomplete="off"
          />
          <span v-if="errors.firstName" class="field-error">{{ errors.firstName }}</span>
        </div>
      </div>

      <div class="form-field">
        <label class="form-label" for="student-birth-date">Дата рождения</label>
        <input
          id="student-birth-date"
          v-model="form.birthDate"
          class="input"
          :class="{ 'input--error': errors.birthDate }"
          type="date"
          :min="minDate"
          :max="maxDate"
          :disabled="submitting"
        />
        <span v-if="errors.birthDate" class="field-error">{{ errors.birthDate }}</span>
      </div>

      <div v-if="!isEdit" class="form-field">
        <label class="form-label" for="student-department">Кафедра</label>
        <select
          id="student-department"
          v-model="form.departmentId"
          class="input select"
          :class="{ 'input--error': errors.departmentId }"
          :disabled="submitting"
        >
          <option value="" disabled>Выберите кафедру</option>
          <option v-for="department in sortedDepartments" :key="department.id" :value="department.id">
            {{ department.name }}
          </option>
        </select>
        <span v-if="errors.departmentId" class="field-error">{{ errors.departmentId }}</span>
      </div>

      <p v-if="!isEdit" class="form-hint">
        После зачисления студент будет распределён в группу автоматической балансировкой.
      </p>

      <div v-if="error" class="form-alert">{{ error }}</div>
    </form>

    <template #footer>
      <button class="btn btn-ghost" type="button" :disabled="submitting" @click="emit('close')">Отмена</button>
      <button class="btn btn-primary" type="submit" form="student-form" :disabled="submitting">
        <span v-if="submitting" class="btn-spinner" aria-hidden="true"></span>
        {{ submitting ? 'Сохранение…' : isEdit ? 'Сохранить изменения' : 'Зачислить' }}
      </button>
    </template>
  </BaseModal>
</template>
