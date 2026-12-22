<script setup>
import { computed, onMounted, ref } from 'vue'
import { api } from '../api'
import ConfirmModal from '../components/ConfirmModal.vue'
import InstructorFormModal from '../components/InstructorFormModal.vue'
import TransferInstructorModal from '../components/TransferInstructorModal.vue'
import { useDataStore } from '../stores/data'
import { useToastsStore } from '../stores/toasts'
import { useWsStore } from '../stores/ws'
import { runBalancedMutation } from '../utils/balancedMutation'
import { formatDate, fullName } from '../utils/format'

const data = useDataStore()
const ws = useWsStore()
const toasts = useToastsStore()

const search = ref('')
const departmentFilter = ref('')

const formModal = ref(null)
const transferModal = ref(null)
const deleteTarget = ref(null)

const submitting = ref(false)
const modalError = ref('')

const sortedDepartments = computed(() =>
  [...data.departments].sort((a, b) => a.name.localeCompare(b.name, 'ru')),
)

const rows = computed(() => {
  const query = search.value.trim().toLowerCase()

  return data.instructors
    .map((instructor) => ({
      instructor,
      departmentName: data.getDepartmentName(instructor.department_id),
    }))
    .filter((row) => {
      if (departmentFilter.value && row.instructor.department_id !== departmentFilter.value) {
        return false
      }
      if (query) {
        const haystack = [fullName(row.instructor), row.departmentName].join(' ').toLowerCase()
        if (!haystack.includes(query)) return false
      }
      return true
    })
    .sort((a, b) => fullName(a.instructor).localeCompare(fullName(b.instructor), 'ru'))
})

function retry() {
  data.loadAll({ silent: data.loaded }).catch(() => {})
}

async function refresh() {
  try {
    await data.reloadAll({ silent: true })
  } catch {
    // Ошибка отображается в баннере
  }
}

function openCreate() {
  if (ws.balancing) return
  modalError.value = ''
  formModal.value = { mode: 'create', instructor: null }
}

function openEdit(instructor) {
  modalError.value = ''
  formModal.value = { mode: 'edit', instructor }
}

function closeFormModal() {
  if (submitting.value) return
  formModal.value = null
  modalError.value = ''
}

function openTransfer(instructor) {
  if (ws.balancing) return
  modalError.value = ''
  transferModal.value = instructor
}

function closeTransferModal() {
  if (submitting.value) return
  transferModal.value = null
  modalError.value = ''
}

function openDelete(instructor) {
  if (ws.balancing) return
  modalError.value = ''
  deleteTarget.value = instructor
}

function closeDeleteModal() {
  if (submitting.value) return
  deleteTarget.value = null
  modalError.value = ''
}

async function handleFormSubmit(payload) {
  if (submitting.value || ws.balancing) return
  modalError.value = ''

  if (formModal.value.mode === 'edit') {
    submitting.value = true
    try {
      const updated = await api.updateInstructor(formModal.value.instructor.id, payload)
      data.upsertInstructor(updated)
      formModal.value = null
      toasts.success('Данные преподавателя обновлены')
    } catch (err) {
      modalError.value = err?.message || 'Не удалось сохранить изменения'
    } finally {
      submitting.value = false
    }
    return
  }

  submitting.value = true
  try {
    await runBalancedMutation({
      request: () => api.createInstructor(payload),
      applyResponse: (created) => data.upsertInstructor(created),
      onApplied: () => {
        formModal.value = null
      },
      affectedDeps: [payload.department_id],
      successMessage: `Преподаватель ${fullName(payload)} принят на работу`,
    })
  } catch (err) {
    modalError.value = err?.message || 'Не удалось принять преподавателя'
  } finally {
    submitting.value = false
  }
}

async function handleTransfer(targetDepartmentId) {
  if (submitting.value || ws.balancing || !transferModal.value) return

  const instructor = transferModal.value
  modalError.value = ''
  submitting.value = true

  try {
    await runBalancedMutation({
      request: () => api.transferInstructor(instructor.id, targetDepartmentId),
      applyResponse: (updated) => data.upsertInstructor(updated),
      onApplied: () => {
        transferModal.value = null
      },
      affectedDeps: [instructor.department_id, targetDepartmentId],
      successMessage: `${fullName(instructor)} переведён на кафедру «${data.getDepartmentName(
        targetDepartmentId,
      )}»`,
    })
  } catch (err) {
    modalError.value = err?.message || 'Не удалось перевести преподавателя'
  } finally {
    submitting.value = false
  }
}

async function handleDelete() {
  if (submitting.value || ws.balancing || !deleteTarget.value) return

  const instructor = deleteTarget.value
  modalError.value = ''
  submitting.value = true

  try {
    await runBalancedMutation({
      request: () => api.deleteInstructor(instructor.id),
      applyResponse: () => data.removeInstructor(instructor.id),
      onApplied: () => {
        deleteTarget.value = null
      },
      affectedDeps: [instructor.department_id],
      successMessage: `Преподаватель ${fullName(instructor)} уволен`,
    })
  } catch (err) {
    modalError.value = err?.message || 'Не удалось уволить преподавателя'
  } finally {
    submitting.value = false
  }
}

onMounted(() => {
  if (!data.loaded) {
    retry()
  } else {
    refresh()
  }
})
</script>

<template>
  <section class="page container">
    <div class="page-head">
      <div>
        <p class="eyebrow">Управление составом</p>
        <h1 class="page-title">Преподаватели</h1>
        <p class="page-subtitle">Приём, редактирование, переводы между кафедрами и увольнение</p>
      </div>
      <button class="btn btn-primary btn-lg" type="button" :disabled="ws.balancing" @click="openCreate">
        <span aria-hidden="true">+</span>
        Принять преподавателя
      </button>
    </div>

    <div v-if="!data.loaded && data.loading" class="state-block">
      <span class="loader" aria-hidden="true"></span>
      <span>Загрузка данных…</span>
    </div>

    <div v-else-if="!data.loaded && data.error" class="state-block state-block--error">
      <p class="state-block__title">Не удалось загрузить данные</p>
      <p class="state-block__text">{{ data.error }}</p>
      <button class="btn btn-primary" type="button" @click="retry">Повторить</button>
    </div>

    <template v-else>
      <div v-if="ws.balancing" class="alert-banner alert-banner--info">
        <span class="mini-spinner" aria-hidden="true"></span>
        <span>
          Выполняется балансировка групп. Ответ API уже применён — таблица обновится автоматически
          после завершения.
        </span>
      </div>

      <div v-if="data.error" class="alert-banner alert-banner--warning">
        <span>Не удалось обновить данные: {{ data.error }}</span>
        <button class="btn btn-ghost btn-sm" type="button" @click="refresh">Обновить</button>
      </div>

      <div class="card">
        <div class="toolbar">
          <div class="search-box">
            <svg
              class="search-box__icon"
              viewBox="0 0 24 24"
              width="18"
              height="18"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              aria-hidden="true"
            >
              <circle cx="11" cy="11" r="7" />
              <path d="m20 20-3.5-3.5" stroke-linecap="round" />
            </svg>
            <input
              v-model="search"
              class="input search-box__input"
              type="search"
              placeholder="Поиск по ФИО или кафедре"
              aria-label="Поиск преподавателей"
            />
          </div>

          <div class="toolbar-filters">
            <select
              v-model="departmentFilter"
              class="input select toolbar-select"
              aria-label="Фильтр по кафедре"
            >
              <option value="">Все кафедры</option>
              <option v-for="department in sortedDepartments" :key="department.id" :value="department.id">
                {{ department.name }}
              </option>
            </select>
          </div>
        </div>

        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th>Преподаватель</th>
                <th>Дата рождения</th>
                <th>Дата приёма</th>
                <th>Кафедра</th>
                <th class="col-actions">Действия</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in rows" :key="row.instructor.id">
                <td>
                  <span class="cell-primary">{{ fullName(row.instructor) }}</span>
                </td>
                <td class="cell-nowrap">{{ formatDate(row.instructor.birth_date) }}</td>
                <td class="cell-nowrap">{{ formatDate(row.instructor.employ_date) }}</td>
                <td>
                  <span class="tag tag--violet">{{ row.departmentName }}</span>
                </td>
                <td class="col-actions">
                  <div class="row-actions">
                    <button
                      class="btn btn-ghost btn-sm"
                      type="button"
                      @click="openEdit(row.instructor)"
                    >
                      Изменить
                    </button>
                    <button
                      class="btn btn-secondary btn-sm"
                      type="button"
                      :disabled="ws.balancing"
                      @click="openTransfer(row.instructor)"
                    >
                      Перевести
                    </button>
                    <button
                      class="btn btn-ghost btn-sm btn-ghost--danger"
                      type="button"
                      :disabled="ws.balancing"
                      @click="openDelete(row.instructor)"
                    >
                      Уволить
                    </button>
                  </div>
                </td>
              </tr>

              <tr v-if="!rows.length">
                <td colspan="5">
                  <div class="empty-state">
                    <div class="empty-state__icon" aria-hidden="true">⌕</div>
                    <p class="empty-state__title">Преподаватели не найдены</p>
                    <p class="empty-state__text">
                      {{
                        data.instructors.length
                          ? 'Попробуйте изменить параметры поиска или фильтр.'
                          : 'В системе пока нет преподавателей — примите первого сотрудника.'
                      }}
                    </p>
                    <button
                      v-if="!data.instructors.length"
                      class="btn btn-primary"
                      type="button"
                      :disabled="ws.balancing"
                      @click="openCreate"
                    >
                      Принять преподавателя
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="table-footer">
          Показано {{ rows.length }} из {{ data.instructors.length }}
        </div>
      </div>
    </template>

    <InstructorFormModal
      v-if="formModal"
      :key="`${formModal.mode}-${formModal.instructor?.id || 'new'}`"
      :mode="formModal.mode"
      :instructor="formModal.instructor"
      :departments="data.departments"
      :submitting="submitting"
      :error="modalError"
      @submit="handleFormSubmit"
      @close="closeFormModal"
    />

    <TransferInstructorModal
      v-if="transferModal"
      :key="transferModal.id"
      :instructor="transferModal"
      :departments="data.departments"
      :submitting="submitting"
      :error="modalError"
      @submit="handleTransfer"
      @close="closeTransferModal"
    />

    <ConfirmModal
      v-if="deleteTarget"
      :key="deleteTarget.id"
      title="Увольнение преподавателя"
      :message="`Уволить преподавателя ${fullName(deleteTarget)}? После этого запустится перебалансировка групп кафедры «${data.getDepartmentName(
        deleteTarget.department_id,
      )}».`"
      confirm-text="Уволить"
      :loading="submitting"
      :error="modalError"
      @confirm="handleDelete"
      @close="closeDeleteModal"
    />
  </section>
</template>
