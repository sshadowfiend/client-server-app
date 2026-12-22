<script setup>
import { computed, onBeforeUnmount, onMounted, reactive, ref, watch } from 'vue'
import { api } from '../api'
import { useDataStore } from '../stores/data'
import { useToastsStore } from '../stores/toasts'
import { GRADE_OPTIONS, formatDate, fullName, gradeWord } from '../utils/format'

const props = defineProps({
  student: { type: Object, required: true },
})

const emit = defineEmits(['close'])

const dataStore = useDataStore()
const toasts = useToastsStore()

const grades = ref([])
const loading = ref(true)
const loadError = ref('')

const addForm = reactive({
  subjectId: '',
  value: 5,
})
const addError = ref('')
const adding = ref(false)

const editingId = ref(null)
const editValue = ref(5)
const savingId = ref(null)

const confirmingDeleteId = ref(null)
const deletingId = ref(null)

const groupName = computed(() => dataStore.getGroupName(props.student))
const curator = computed(() => dataStore.getGroupCurator(props.student))
const departmentName = computed(() => dataStore.getDepartmentName(props.student.department_id))

const departmentSubjects = computed(() =>
  dataStore.subjects
    .filter((subject) => subject.department_id === props.student.department_id)
    .sort((a, b) => a.name.localeCompare(b.name, 'ru')),
)

const subjectGroups = computed(() => {
  if (!departmentSubjects.value.length) return []
  return [{ label: departmentName.value, items: departmentSubjects.value }]
})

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

function handleKeydown(event) {
  if (event.key === 'Escape') {
    emit('close')
  }
}

async function loadGrades() {
  loading.value = true
  loadError.value = ''
  try {
    const data = await api.getStudentGrades(props.student.id)
    grades.value = data?.grades || []
  } catch (err) {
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
      student_id: props.student.id,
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

function startEdit(grade) {
  editingId.value = grade.id
  editValue.value = Number(grade.value)
  confirmingDeleteId.value = null
}

function cancelEdit() {
  editingId.value = null
}

async function saveEdit(grade) {
  if (savingId.value) return
  savingId.value = grade.id
  try {
    const updated = await api.updateGrade(grade.id, Number(editValue.value))
    grades.value = grades.value.map((item) => (item.id === grade.id ? updated : item))
    editingId.value = null
    toasts.success('Оценка обновлена')
  } catch (err) {
    toasts.error(err?.message || 'Не удалось обновить оценку')
  } finally {
    savingId.value = null
  }
}

function askDelete(grade) {
  confirmingDeleteId.value = grade.id
  editingId.value = null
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
    confirmingDeleteId.value = null
    toasts.success('Оценка удалена')
  } catch (err) {
    toasts.error(err?.message || 'Не удалось удалить оценку')
  } finally {
    deletingId.value = null
  }
}

onMounted(() => {
  document.addEventListener('keydown', handleKeydown)
  document.body.classList.add('modal-open')
  loadGrades()
})

onBeforeUnmount(() => {
  document.removeEventListener('keydown', handleKeydown)
  document.body.classList.remove('modal-open')
})
</script>

<template>
  <Teleport to="body">
    <div class="drawer-overlay" @mousedown.self="emit('close')">
      <aside class="drawer" role="dialog" aria-modal="true" aria-label="Оценки студента">
        <header class="drawer-header">
          <div class="student-head">
            <div class="student-head__info">
              <h2 class="drawer-title">{{ fullName(student) }}</h2>
              <div class="student-meta">
                <span>Кафедра: {{ departmentName }}</span>
                <span>Дата рождения: {{ formatDate(student.birth_date) }}</span>
                <span>Зачислен: {{ formatDate(student.enroll_date) }}</span>
              </div>
            </div>
          </div>
          <button class="icon-btn" type="button" aria-label="Закрыть" @click="emit('close')">×</button>
        </header>

        <div class="drawer-body">
          <div class="student-facts">
            <div class="fact-card">
              <span class="fact-card__label">Группа</span>
              <span class="fact-card__value" :class="{ 'fact-card__value--muted': !groupName }">
                {{ groupName || 'Не распределён' }}
              </span>
            </div>
            <div class="fact-card">
              <span class="fact-card__label">Куратор</span>
              <span class="fact-card__value" :class="{ 'fact-card__value--muted': !curator }">
                {{ curator ? fullName(curator) : 'Не назначен' }}
              </span>
            </div>
            <div class="fact-card fact-card--compact">
              <span class="fact-card__label">Средний балл</span>
              <span class="fact-card__value">{{ averageGrade || '—' }}</span>
            </div>
          </div>

          <section class="panel add-grade-panel">
            <h3 class="panel-title">Добавить оценку</h3>
            <form class="add-grade-form" novalidate @submit.prevent="addGrade">
              <div class="form-field add-grade-form__subject">
                <label class="form-label" for="grade-subject">Предмет</label>
                <select
                  id="grade-subject"
                  v-model="addForm.subjectId"
                  class="input select"
                  :disabled="adding || !departmentSubjects.length"
                >
                  <option v-if="!departmentSubjects.length" value="">Нет предметов кафедры</option>
                  <optgroup v-for="group in subjectGroups" :key="group.label" :label="group.label">
                    <option v-for="subject in group.items" :key="subject.id" :value="subject.id">
                      {{ subject.name }}
                    </option>
                  </optgroup>
                </select>
              </div>

              <div class="form-field add-grade-form__value">
                <label class="form-label" for="grade-value">Оценка</label>
                <select id="grade-value" v-model.number="addForm.value" class="input select" :disabled="adding">
                  <option v-for="option in GRADE_OPTIONS" :key="option.value" :value="option.value">
                    {{ option.label }}
                  </option>
                </select>
              </div>

              <button
                class="btn btn-primary add-grade-form__btn"
                type="submit"
                :disabled="adding || !addForm.subjectId"
              >
                <span v-if="adding" class="btn-spinner" aria-hidden="true"></span>
                {{ adding ? 'Добавление…' : 'Добавить' }}
              </button>
            </form>
            <p v-if="addError" class="field-error add-grade-error">{{ addError }}</p>
          </section>

          <section class="panel grades-panel">
            <div class="panel-head">
              <h3 class="panel-title">Оценки студента</h3>
              <span class="count-pill">{{ grades.length }}</span>
            </div>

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
              <p class="empty-state__text">Добавьте первую оценку с помощью формы выше.</p>
            </div>

            <div v-else class="table-wrap table-wrap--drawer">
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
                    <td>
                      <span class="cell-primary">{{ dataStore.getSubjectName(grade.subject_id) }}</span>
                    </td>
                    <td class="col-grade">
                      <select
                        v-if="editingId === grade.id"
                        v-model.number="editValue"
                        class="input select select--sm"
                        :disabled="savingId === grade.id"
                        aria-label="Значение оценки"
                      >
                        <option v-for="option in GRADE_OPTIONS" :key="option.value" :value="option.value">
                          {{ option.label }}
                        </option>
                      </select>
                      <span v-else class="grade-badge" :class="`grade-badge--${grade.value}`">
                        {{ grade.value }} · {{ gradeWord(grade.value) }}
                      </span>
                    </td>
                    <td class="col-actions">
                      <div v-if="editingId === grade.id" class="row-actions">
                        <button
                          class="btn btn-primary btn-sm"
                          type="button"
                          :disabled="savingId === grade.id"
                          @click="saveEdit(grade)"
                        >
                          {{ savingId === grade.id ? '…' : 'Сохранить' }}
                        </button>
                        <button
                          class="btn btn-ghost btn-sm"
                          type="button"
                          :disabled="savingId === grade.id"
                          @click="cancelEdit"
                        >
                          Отмена
                        </button>
                      </div>

                      <div v-else-if="confirmingDeleteId === grade.id" class="row-actions">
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
                          class="btn btn-ghost btn-sm"
                          type="button"
                          :disabled="deletingId === grade.id"
                          @click="startEdit(grade)"
                        >
                          Изменить
                        </button>
                        <button
                          class="btn btn-ghost btn-sm btn-ghost--danger"
                          type="button"
                          :disabled="deletingId === grade.id"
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
      </aside>
    </div>
  </Teleport>
</template>
