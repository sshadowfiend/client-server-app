export const API_BASE_URL = (import.meta.env.VITE_API_URL || 'http://localhost:8000').replace(/\/+$/, '')

export class ApiError extends Error {
  constructor(message, status = 0, payload = null) {
    super(message)
    this.name = 'ApiError'
    this.status = status
    this.payload = payload
  }
}

const DOMAIN_MESSAGES = {
  'Student not found': 'Студент не найден',
  "Can't transfer to the same department": 'Нельзя перевести в ту же самую кафедру',
  'No instructors on department': 'На выбранной кафедре нет преподавателей',
  'Instructor not found': 'Преподаватель не найден',
  "Can't transfer or delete last instructor":
    'Нельзя перевести или уволить последнего преподавателя кафедры, пока на ней есть студенты',
  'Department not found': 'Кафедра не найдена',
  'Group not found': 'Группа не найдена',
  'Subject not found': 'Предмет не найден',
  'Grade not found': 'Оценка не найдена',
}

const FIELD_NAMES = {
  first_name: 'Имя',
  last_name: 'Фамилия',
  birth_date: 'Дата рождения',
  department_id: 'Кафедра',
  group_id: 'Группа',
  enroll_date: 'Дата зачисления',
  employ_date: 'Дата приёма',
  value: 'Оценка',
  student_id: 'Студент',
  subject_id: 'Предмет',
}

function humanizeField(loc) {
  const key = Array.isArray(loc) ? loc[loc.length - 1] : loc
  return FIELD_NAMES[key] || key
}

function formatValidationErrors(errors) {
  return errors
    .map((error) => {
      const field = humanizeField(error.loc)
      const message = String(error.msg || 'Некорректное значение').replace(/^Value error, /, '')
      return field ? `${field}: ${message}` : message
    })
    .join('; ')
}

function extractErrorMessage(payload, status) {
  if (!payload) {
    if (status === 409) return 'Операция конфликтует с текущим состоянием данных'
    if (status === 404) return 'Запись не найдена'
    if (status >= 500) return 'Внутренняя ошибка сервера'
    return `Ошибка запроса (${status})`
  }

  if (Array.isArray(payload.detail)) {
    return formatValidationErrors(payload.detail)
  }

  if (typeof payload.detail === 'string' && DOMAIN_MESSAGES[payload.detail]) {
    return DOMAIN_MESSAGES[payload.detail]
  }

  if (typeof payload.message === 'string' && payload.message !== 'None') {
    return DOMAIN_MESSAGES[payload.message] || payload.message
  }

  if (typeof payload.detail === 'string') {
    return payload.detail
  }

  return `Ошибка запроса (${status})`
}

export async function request(path, { method = 'GET', body, query } = {}) {
  const url = new URL(`${API_BASE_URL}${path}`)

  if (query) {
    Object.entries(query).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== '') {
        url.searchParams.set(key, value)
      }
    })
  }

  const options = {
    method,
    headers: {
      Accept: 'application/json',
    },
  }

  if (body !== undefined) {
    options.headers['Content-Type'] = 'application/json'
    options.body = JSON.stringify(body)
  }

  let response
  try {
    response = await fetch(url.toString(), options)
  } catch {
    throw new ApiError('Не удалось подключиться к серверу. Проверьте, что бэкенд запущен.', 0)
  }

  if (response.status === 204) {
    return null
  }

  const text = await response.text()
  let payload = null
  if (text) {
    try {
      payload = JSON.parse(text)
    } catch {
      payload = text
    }
  }

  if (!response.ok) {
    throw new ApiError(extractErrorMessage(payload, response.status), response.status, payload)
  }

  return payload
}
