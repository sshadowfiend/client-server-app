export const GRADE_OPTIONS = [
  { value: 5, label: '5 — Отлично' },
  { value: 4, label: '4 — Хорошо' },
  { value: 3, label: '3 — Удовлетворительно' },
  { value: 2, label: '2 — Неудовлетворительно' },
]

const GRADE_WORDS = {
  5: 'Отлично',
  4: 'Хорошо',
  3: 'Удовлетворительно',
  2: 'Неудовлетворительно',
}

export function gradeWord(value) {
  return GRADE_WORDS[Number(value)] || '—'
}

export function formatDate(value) {
  if (!value) return '—'
  const match = String(value).match(/^(\d{4})-(\d{2})-(\d{2})/)
  if (!match) return String(value)
  return `${match[3]}.${match[2]}.${match[1]}`
}

export function fullName(person) {
  if (!person) return '—'
  return `${person.last_name || ''} ${person.first_name || ''}`.trim() || '—'
}

export function todayIso() {
  const now = new Date()
  const year = now.getFullYear()
  const month = String(now.getMonth() + 1).padStart(2, '0')
  const day = String(now.getDate()).padStart(2, '0')
  return `${year}-${month}-${day}`
}
