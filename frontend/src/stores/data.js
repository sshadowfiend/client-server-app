import { defineStore } from 'pinia'
import { computed, ref } from 'vue'
import { api } from '../api'

export const useDataStore = defineStore('data', () => {
  const departments = ref([])
  const groups = ref([])
  const instructors = ref([])
  const subjects = ref([])
  const students = ref([])

  const loaded = ref(false)
  const loading = ref(false)
  const error = ref('')

  let inflightPromise = null
  let rerunOptions = null

  async function fetchAllInternal({ silent }) {
    if (!silent) loading.value = true
    error.value = ''

    try {
      const [departmentsData, groupsData, instructorsData, subjectsData, studentsData] =
        await Promise.all([
          api.getDepartments(),
          api.getGroups(),
          api.getInstructors(),
          api.getSubjects(),
          api.getStudents(),
        ])

      departments.value = departmentsData || []
      groups.value = groupsData || []
      instructors.value = instructorsData || []
      subjects.value = subjectsData || []
      students.value = studentsData || []
      loaded.value = true
    } catch (err) {
      error.value = err?.message || 'Не удалось загрузить данные'
      throw err
    } finally {
      if (!silent) loading.value = false
    }
  }

  function loadAll({ silent = false } = {}) {
    if (inflightPromise) {
      if (!rerunOptions) {
        rerunOptions = { silent }
      } else {
        rerunOptions.silent = rerunOptions.silent && silent
      }
      return inflightPromise
    }

    inflightPromise = (async () => {
      try {
        let options = { silent }
        // eslint-disable-next-line no-constant-condition
        while (true) {
          rerunOptions = null
          await fetchAllInternal(options)
          if (!rerunOptions) break
          options = rerunOptions
        }
      } finally {
        inflightPromise = null
      }
    })()

    return inflightPromise
  }

  function reloadAll({ silent = true } = {}) {
    return loadAll({ silent })
  }

  async function waitForIdle() {
    while (inflightPromise) {
      try {
        await inflightPromise
      } catch {
        // Ошибка уже сохранена в error и будет показана в интерфейсе
      }
    }
  }

  const departmentMap = computed(() => new Map(departments.value.map((item) => [item.id, item])))
  const groupMap = computed(() => new Map(groups.value.map((item) => [item.id, item])))
  const instructorMap = computed(() => new Map(instructors.value.map((item) => [item.id, item])))
  const subjectMap = computed(() => new Map(subjects.value.map((item) => [item.id, item])))

  function getDepartmentName(id) {
    return departmentMap.value.get(id)?.name || '—'
  }

  function getGroup(student) {
    if (!student?.group_id) return null
    return groupMap.value.get(student.group_id) || null
  }

  function getGroupName(student) {
    return getGroup(student)?.name || null
  }

  function getGroupCurator(student) {
    const group = getGroup(student)
    if (!group?.instructor_id) return null
    return instructorMap.value.get(group.instructor_id) || null
  }

  function getGroupCuratorName(student) {
    const curator = getGroupCurator(student)
    return curator ? `${curator.last_name} ${curator.first_name}` : null
  }

  function getSubjectName(id) {
    return subjectMap.value.get(id)?.name || 'Предмет не найден'
  }

  function getInstructorName(id) {
    const instructor = instructorMap.value.get(id)
    return instructor ? `${instructor.last_name} ${instructor.first_name}` : '—'
  }

  function upsertInstructor(instructor) {
    const index = instructors.value.findIndex((item) => item.id === instructor.id)
    if (index === -1) {
      instructors.value = [...instructors.value, instructor]
    } else {
      instructors.value = instructors.value.map((item) =>
        item.id === instructor.id ? { ...item, ...instructor } : item,
      )
    }
  }

  function removeInstructor(id) {
    instructors.value = instructors.value.filter((item) => item.id !== id)
  }

  function upsertStudent(student) {
    const index = students.value.findIndex((item) => item.id === student.id)
    if (index === -1) {
      students.value = [...students.value, student]
    } else {
      students.value = students.value.map((item) =>
        item.id === student.id ? { ...item, ...student } : item,
      )
    }
  }

  function removeStudent(id) {
    students.value = students.value.filter((item) => item.id !== id)
  }

  return {
    departments,
    groups,
    instructors,
    subjects,
    students,
    loaded,
    loading,
    error,
    loadAll,
    reloadAll,
    waitForIdle,
    departmentMap,
    groupMap,
    instructorMap,
    subjectMap,
    getDepartmentName,
    getGroup,
    getGroupName,
    getGroupCurator,
    getGroupCuratorName,
    getSubjectName,
    getInstructorName,
    upsertInstructor,
    removeInstructor,
    upsertStudent,
    removeStudent,
  }
})
