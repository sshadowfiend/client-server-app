<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { api } from '../api'
import { useDataStore } from '../stores/data'
import { useToastsStore } from '../stores/toasts'
import { GRADE_OPTIONS, fullName } from '../utils/format'

const route = useRoute()
const dataStore = useDataStore()
const toasts = useToastsStore()

const studentId = computed(() => route.params.id)
const student = computed(
  () => dataStore.students.find((item) => item.id === studentId.value) || null,
)

const grades = ref([])
const loading = ref(true)
const loadError = ref('')

const addForm = reactive({
  subjectId: '',
  value: 5,
})
const addError = ref('')
const adding = ref(false)

const pendingChanges = ref({})
const savingChanges = ref(false)

const confirmingDeleteId = ref(null)
const deletingId = ref(null)

const groupName = computed(() => dataStore.getGroupName(student.value))

const departmentSubjects = computed(() =>
  dataStore.subjects
    .filter((subject) => subject.department_id === student.value?.department_id)
    .sort((a, b) => a.name.localeCompare(b.name, 'ru')),
)

const hasPendingChanges = computed(() => Object.keys(pendingChanges.value).length > 0)

const sortedGrades = computed(() =>
  [...grades.value].sort((a, b) =>
    dataStore.getSubjectName(a.subject_id).localeCompare(dataStore.getSubjectName(b.subject_id), 'ru'),
  ),
)

const averageGrade = computed(() => {
  if (!grades.value.length) return null
  const sum = grades.value.reduce((acc, grade) => acc + Number(grade.value), 0)
  return (sum / grades.value.length).toFixed(2)
})

watch(
  departmentSubjects,
  (subjects) => {
    if (!subjects.length) {
      addForm.subjectId = ''
      return
    }
    const exists = subjects.some((subject) => subject.id === addForm.subjectId)
    if (!exists) {
      addForm.subjectId = subjects[0].id
    }
  },
  { immediate: true },
)

watch(studentId, () => {
  pendingChanges.value = {}
  confirmingDeleteId.value = null
  addError.value = ''
  loadGrades()
})

function retryData() {
  dataStore.loadAll({ silent: dataStore.loaded }).catch(() => {})
}

async function refreshData() {
  try {
    await dataStore.reloadAll({ silent: true })
  } catch {
    // Ошибка отображается в баннере
  }
}

async function loadGrades() {
  loading.value = true
  loadError.value = ''
  pendingChanges.value = {}
  try {
    const data = await api.getStudentGrades(studentId.value)
    grades.value = data?.grades || []
  } catch (err) {
    grades.value = []
    loadError.value = err?.message || 'Не удалось загрузить оценки'
  } finally {
    loading.value = false
  }
}

async function addGrade() {
  addError.value = ''
  if (adding.value) return
  if (!addForm.subjectId) {
    addError.value = 'Выберите предмет'
    return
  }
  if (!departmentSubjects.value.some((subject) => subject.id === addForm.subjectId)) {
    addError.value = 'Предмет должен относиться к кафедре студента'
    return
  }
  if (![2, 3, 4, 5].includes(Number(addForm.value))) {
    addError.value = 'Выберите оценку от 2 до 5'
    return
  }

  adding.value = true
  try {
    const created = await api.createGrade({
      value: Number(addForm.value),
      student_id: studentId.value,
      subject_id: addForm.subjectId,
    })
    grades.value = [...grades.value, created]
    addForm.value = 5
    toasts.success('Оценка добавлена')
  } catch (err) {
    addError.value = err?.message || 'Не удалось добавить оценку'
  } finally {
    adding.value = false
  }
}

function setGradeValue(grade, value) {
  const next = { ...pendingChanges.value }
  if (Number(value) === Number(grade.value)) {
    delete next[grade.id]
  } else {
    next[grade.id] = Number(value)
  }
  pendingChanges.value = next
  confirmingDeleteId.value = null
}

async function saveChanges() {
  const entries = Object.entries(pendingChanges.value)
  if (!entries.length || savingChanges.value) return

  savingChanges.value = true
  const updatedIds = []
  try {
    for (const [gradeId, value] of entries) {
      const updated = await api.updateGrade(gradeId, Number(value))
      grades.value = grades.value.map((item) => (item.id === gradeId ? updated : item))
      updatedIds.push(gradeId)
    }
    const next = { ...pendingChanges.value }
    updatedIds.forEach((id) => delete next[id])
    pendingChanges.value = next
    toasts.success('Оценки сохранены')
  } catch (err) {
    const next = { ...pendingChanges.value }
    updatedIds.forEach((id) => delete next[id])
    pendingChanges.value = next
    toasts.error(err?.message || 'Не удалось сохранить оценки')
  } finally {
    savingChanges.value = false
  }
}

function askDelete(grade) {
  confirmingDeleteId.value = grade.id
}

function cancelDelete() {
  confirmingDeleteId.value = null
}

async function confirmDelete(grade) {
  if (deletingId.value) return
  deletingId.value = grade.id
  try {
    await api.deleteGrade(grade.id)
    grades.value = grades.value.filter((item) => item.id !== grade.id)
    if (pendingChanges.value[grade.id] !== undefined) {
      const next = { ...pendingChanges.value }
      delete next[grade.id]
      pendingChanges.value = next
    }
    confirmingDeleteId.value = null
    toasts.success('Оценка удалена')
  } catch (err) {
    toasts.error(err?.message || 'Не удалось удалить оценку')
  } finally {
    deletingId.value = null
  }
}

onMounted(() => {
  loadGrades()
  if (!dataStore.loaded) {
    retryData()
  } else {
    refreshData()
  }
})
</script>

<template>
  <section class="page container">
    <router-link to="/students" class="back-link">← Все студенты</router-link>

    <div v-if="!dataStore.loaded && dataStore.loading" class="state-block">
      <span class="loader" aria-hidden="true"></span>
      <span>Загрузка данных…</span>
    </div>

    <div v-else-if="!dataStore.loaded && dataStore.error" class="state-block state-block--error">
      <p class="state-block__title">Не удалось загрузить данные</p>
      <p class="state-block__text">{{ dataStore.error }}</p>
      <button class="btn btn-primary" type="button" @click="retryData">Повторить</button>
    </div>

    <div v-else-if="!student" class="state-block state-block--error">
      <p class="state-block__title">Студент не найден</p>
      <p class="state-block__text">Возможно, студент был отчислен или ссылка устарела.</p>
    </div>

    <div v-else class="card grades-page">
      <div class="grades-page__body">
        <header class="grades-header">
          <h2 class="grades-header__name">{{ fullName(student) }}</h2>
          <p class="grades-header__meta">
            Группа: {{ groupName || 'не распределён' }} · Средний балл: {{ averageGrade || '—' }}
          </p>
        </header>

        <form class="grade-add-bar" novalidate @submit.prevent="addGrade">
          <select
            id="grade-subject"
            v-model="addForm.subjectId"
            class="input select grade-add-bar__subject"
            aria-label="Предмет"
            :disabled="adding || !departmentSubjects.length"
          >
            <option v-if="!departmentSubjects.length" value="">Нет предметов кафедры</option>
            <option v-for="subject in departmentSubjects" :key="subject.id" :value="subject.id">
              {{ subject.name }}
            </option>
          </select>

          <select
            id="grade-value"
            v-model.number="addForm.value"
            class="input select grade-add-bar__value"
            aria-label="Оценка"
            :disabled="adding"
          >
            <option v-for="option in GRADE_OPTIONS" :key="option.value" :value="option.value">
              {{ option.label }}
            </option>
          </select>

          <button
            class="btn btn-primary btn-sm grade-add-bar__btn"
            type="submit"
            :disabled="adding || !addForm.subjectId"
          >
            {{ adding ? 'Добавление…' : 'Добавить' }}
          </button>

          <button
            class="btn btn-secondary btn-sm grade-add-bar__btn grade-add-bar__save"
            type="button"
            :disabled="!hasPendingChanges || savingChanges"
            @click="saveChanges"
          >
            {{ savingChanges ? 'Сохранение…' : 'Сохранить изменения' }}
          </button>
        </form>
        <p v-if="addError" class="field-error add-grade-error">{{ addError }}</p>

        <section class="grades-panel">
          <h3 class="grades-panel__title">Оценки студента</h3>

          <div v-if="loading" class="state-block state-block--compact">
            <span class="loader" aria-hidden="true"></span>
            <span>Загрузка оценок…</span>
          </div>

          <div v-else-if="loadError" class="state-block state-block--compact state-block--error">
            <span>{{ loadError }}</span>
            <button class="btn btn-ghost btn-sm" type="button" @click="loadGrades">Повторить</button>
          </div>

          <div v-else-if="!grades.length" class="empty-state">
            <div class="empty-state__icon" aria-hidden="true">☆</div>
            <p class="empty-state__title">Оценок пока нет</p>
            <p class="empty-state__text">Выберите предмет и оценку выше, чтобы добавить первую.</p>
          </div>

          <div v-else class="table-wrap">
            <table class="data-table grades-table">
              <thead>
                <tr>
                  <th>Предмет</th>
                  <th class="col-grade">Оценка</th>
                  <th class="col-actions">Действия</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="grade in sortedGrades" :key="grade.id">
                  <td>{{ dataStore.getSubjectName(grade.subject_id) }}</td>
                  <td class="col-grade">
                    <select
                      class="grade-select"
                      :value="pendingChanges[grade.id] ?? grade.value"
                      :disabled="savingChanges || deletingId === grade.id"
                      aria-label="Оценка"
                      @change="setGradeValue(grade, $event.target.value)"
                    >
                      <option v-for="option in GRADE_OPTIONS" :key="option.value" :value="option.value">
                        {{ option.label }}
                      </option>
                    </select>
                  </td>
                  <td class="col-actions">
                    <div v-if="confirmingDeleteId === grade.id" class="row-actions">
                      <span class="confirm-inline-text">Удалить?</span>
                      <button
                        class="btn btn-danger btn-sm"
                        type="button"
                        :disabled="deletingId === grade.id"
                        @click="confirmDelete(grade)"
                      >
                        {{ deletingId === grade.id ? '…' : 'Да' }}
                      </button>
                      <button
                        class="btn btn-ghost btn-sm"
                        type="button"
                        :disabled="deletingId === grade.id"
                        @click="cancelDelete"
                      >
                        Нет
                      </button>
                    </div>

                    <div v-else class="row-actions">
                      <button
                        class="btn btn-ghost btn-sm btn-ghost--danger"
                        type="button"
                        :disabled="deletingId === grade.id || savingChanges"
                        @click="askDelete(grade)"
                      >
                        Удалить
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>
      </div>
    </div>
  </section>
</template>
