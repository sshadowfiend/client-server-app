<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { api } from '../api'
import ConfirmModal from '../components/ConfirmModal.vue'
import GradesDrawer from '../components/GradesDrawer.vue'
import StudentFormModal from '../components/StudentFormModal.vue'
import TransferStudentModal from '../components/TransferStudentModal.vue'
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
const groupFilter = ref('')
const selectedStudentId = ref(null)

const formModal = ref(null)
const transferTarget = ref(null)
const deleteTarget = ref(null)
const submitting = ref(false)
const modalError = ref('')

const selectedStudent = computed(
  () => data.students.find((student) => student.id === selectedStudentId.value) || null,
)

const sortedDepartments = computed(() =>
  [...data.departments].sort((a, b) => a.name.localeCompare(b.name, 'ru')),
)

const filterGroups = computed(() => {
  const groups = departmentFilter.value
    ? data.groups.filter((group) => group.department_id === departmentFilter.value)
    : data.groups
  return [...groups].sort((a, b) => a.name.localeCompare(b.name, 'ru'))
})

watch(departmentFilter, () => {
  if (
    groupFilter.value &&
    groupFilter.value !== 'none' &&
    !filterGroups.value.some((group) => group.id === groupFilter.value)
  ) {
    groupFilter.value = ''
  }
})

watch(selectedStudent, (student) => {
  if (!student && selectedStudentId.value) {
    selectedStudentId.value = null
  }
})

const rows = computed(() => {
  const query = search.value.trim().toLowerCase()

  return data.students
    .map((student) => ({
      student,
      groupName: data.getGroupName(student),
      curatorName: data.getGroupCuratorName(student),
      departmentName: data.getDepartmentName(student.department_id),
    }))
    .filter((row) => {
      if (departmentFilter.value && row.student.department_id !== departmentFilter.value) {
        return false
      }
      if (groupFilter.value === 'none' && row.student.group_id) {
        return false
      }
      if (
        groupFilter.value &&
        groupFilter.value !== 'none' &&
        row.student.group_id !== groupFilter.value
      ) {
        return false
      }
      if (query) {
        const haystack = [
          fullName(row.student),
          row.groupName || '',
          row.curatorName || '',
          row.departmentName,
        ]
          .join(' ')
          .toLowerCase()
        if (!haystack.includes(query)) return false
      }
      return true
    })
    .sort((a, b) => fullName(a.student).localeCompare(fullName(b.student), 'ru'))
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
  formModal.value = { mode: 'create', student: null }
}

function openEdit(student) {
  modalError.value = ''
  formModal.value = { mode: 'edit', student }
}

function closeFormModal() {
  if (submitting.value) return
  formModal.value = null
  modalError.value = ''
}

function openTransfer(student) {
  if (ws.balancing) return
  modalError.value = ''
  transferTarget.value = student
}

function closeTransferModal() {
  if (submitting.value) return
  transferTarget.value = null
  modalError.value = ''
}

function openDelete(student) {
  if (ws.balancing) return
  modalError.value = ''
  deleteTarget.value = student
}

function closeDeleteModal() {
  if (submitting.value) return
  deleteTarget.value = null
  modalError.value = ''
}

async function handleFormSubmit(payload) {
  if (submitting.value || ws.balancing) return
  modalError.value = ''

  if (formModal.value?.mode === 'edit') {
    submitting.value = true
    try {
      const updated = await api.updateStudent(formModal.value.student.id, payload)
      data.upsertStudent(updated)
      formModal.value = null
      toasts.success('Данные студента обновлены')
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
      request: () => api.createStudent(payload),
      applyResponse: (created) => data.upsertStudent(created),
      onApplied: () => {
        formModal.value = null
      },
      affectedDeps: [payload.department_id],
      successMessage: `Студент ${fullName(payload)} зачислен`,
    })
  } catch (err) {
    modalError.value = err?.message || 'Не удалось зачислить студента'
  } finally {
    submitting.value = false
  }
}

async function handleTransfer(targetDepartmentId) {
  if (submitting.value || ws.balancing || !transferTarget.value) return

  const student = transferTarget.value
  modalError.value = ''
  submitting.value = true

  try {
    await runBalancedMutation({
      request: () => api.transferStudent(student.id, targetDepartmentId),
      applyResponse: (updated) => data.upsertStudent(updated),
      onApplied: () => {
        transferTarget.value = null
      },
      affectedDeps: [student.department_id, targetDepartmentId],
      successMessage: `Студент ${fullName(student)} переведён на кафедру «${data.getDepartmentName(
        targetDepartmentId,
      )}»`,
    })
  } catch (err) {
    modalError.value = err?.message || 'Не удалось перевести студента'
  } finally {
    submitting.value = false
  }
}

async function handleDelete() {
  if (submitting.value || ws.balancing || !deleteTarget.value) return

  const student = deleteTarget.value
  modalError.value = ''
  submitting.value = true

  try {
    await runBalancedMutation({
      request: () => api.deleteStudent(student.id),
      applyResponse: () => data.removeStudent(student.id),
      onApplied: () => {
        deleteTarget.value = null
      },
      affectedDeps: [student.department_id],
      successMessage: `Студент ${fullName(student)} отчислен`,
    })
  } catch (err) {
    modalError.value = err?.message || 'Не удалось отчислить студента'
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
        <h1 class="page-title">Студенты</h1>
        <p class="page-subtitle">Список студентов, их группы, кураторы и успеваемость</p>
      </div>
      <div class="page-head__actions">
        <div class="page-stats">
          <div class="stat-card">
            <span class="stat-card__label">Всего студентов</span>
            <strong class="stat-card__value">{{ data.students.length }}</strong>
          </div>
          <div class="stat-card">
            <span class="stat-card__label">Групп</span>
            <strong class="stat-card__value">{{ data.groups.length }}</strong>
          </div>
        </div>
        <button class="btn btn-primary btn-lg" type="button" :disabled="ws.balancing" @click="openCreate">
          <span aria-hidden="true">+</span>
          Зачислить студента
        </button>
      </div>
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
              placeholder="Поиск по ФИО, группе или куратору"
              aria-label="Поиск студентов"
            />
          </div>

          <div class="toolbar-filters">
            <select v-model="departmentFilter" class="input select toolbar-select" aria-label="Фильтр по кафедре">
              <option value="">Все кафедры</option>
              <option v-for="department in sortedDepartments" :key="department.id" :value="department.id">
                {{ department.name }}
              </option>
            </select>

            <select v-model="groupFilter" class="input select toolbar-select" aria-label="Фильтр по группе">
              <option value="">Все группы</option>
              <option value="none">Без группы</option>
              <option v-for="group in filterGroups" :key="group.id" :value="group.id">
                {{ group.name }}
              </option>
            </select>
          </div>
        </div>

        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th>Студент</th>
                <th>Дата рождения</th>
                <th>Зачислен</th>
                <th>Кафедра</th>
                <th>Группа</th>
                <th>Куратор</th>
                <th class="col-actions">Действия</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in rows" :key="row.student.id">
                <td>
                  <span class="cell-primary">{{ fullName(row.student) }}</span>
                </td>
                <td class="cell-nowrap">{{ formatDate(row.student.birth_date) }}</td>
                <td class="cell-nowrap">{{ formatDate(row.student.enroll_date) }}</td>
                <td>{{ row.departmentName }}</td>
                <td>
                  <span v-if="row.groupName" class="tag tag--blue">{{ row.groupName }}</span>
                  <span v-else class="tag tag--muted">Не распределён</span>
                </td>
                <td>
                  <span v-if="row.curatorName">{{ row.curatorName }}</span>
                  <span v-else class="muted">Не назначен</span>
                </td>
                <td class="col-actions">
                  <div class="row-actions">
                    <button
                      class="btn btn-secondary btn-sm"
                      type="button"
                      @click="selectedStudentId = row.student.id"
                    >
                      Оценки
                    </button>
                    <button
                      class="btn btn-ghost btn-sm"
                      type="button"
                      @click="openEdit(row.student)"
                    >
                      Изменить
                    </button>
                    <button
                      class="btn btn-ghost btn-sm"
                      type="button"
                      :disabled="ws.balancing"
                      @click="openTransfer(row.student)"
                    >
                      Перевести
                    </button>
                    <button
                      class="btn btn-ghost btn-sm btn-ghost--danger"
                      type="button"
                      :disabled="ws.balancing"
                      @click="openDelete(row.student)"
                    >
                      Отчислить
                    </button>
                  </div>
                </td>
              </tr>

              <tr v-if="!rows.length">
                <td colspan="7">
                  <div class="empty-state">
                    <div class="empty-state__icon" aria-hidden="true">⌕</div>
                    <p class="empty-state__title">Студенты не найдены</p>
                    <p class="empty-state__text">
                      {{
                        data.students.length
                          ? 'Попробуйте изменить параметры поиска или фильтры.'
                          : 'В системе пока нет студентов — зачислите первого.'
                      }}
                    </p>
                    <button
                      v-if="!data.students.length"
                      class="btn btn-primary"
                      type="button"
                      :disabled="ws.balancing"
                      @click="openCreate"
                    >
                      Зачислить студента
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="table-footer">
          Показано {{ rows.length }} из {{ data.students.length }}
        </div>
      </div>
    </template>

    <GradesDrawer
      v-if="selectedStudent"
      :key="selectedStudent.id"
      :student="selectedStudent"
      @close="selectedStudentId = null"
    />

    <StudentFormModal
      v-if="formModal"
      :key="`${formModal.mode}-${formModal.student?.id || 'new'}`"
      :mode="formModal.mode"
      :student="formModal.student"
      :departments="data.departments"
      :submitting="submitting"
      :error="modalError"
      @submit="handleFormSubmit"
      @close="closeFormModal"
    />

    <TransferStudentModal
      v-if="transferTarget"
      :key="transferTarget.id"
      :student="transferTarget"
      :departments="data.departments"
      :submitting="submitting"
      :error="modalError"
      @submit="handleTransfer"
      @close="closeTransferModal"
    />

    <ConfirmModal
      v-if="deleteTarget"
      :key="deleteTarget.id"
      title="Отчисление студента"
      :message="`Отчислить студента ${fullName(deleteTarget)}? После этого запустится перебалансировка групп кафедры «${data.getDepartmentName(
        deleteTarget.department_id,
      )}».`"
      confirm-text="Отчислить"
      :loading="submitting"
      :error="modalError"
      @confirm="handleDelete"
      @close="closeDeleteModal"
    />
  </section>
</template>
