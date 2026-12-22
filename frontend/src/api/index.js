import { request } from './http'

export const api = {
  getDepartments() {
    return request('/departments')
  },

  getGroups() {
    return request('/groups')
  },

  getSubjects() {
    return request('/subjects')
  },

  getStudents() {
    return request('/students')
  },

  createStudent(payload) {
    return request('/students', { method: 'POST', body: payload })
  },

  updateStudent(studentId, payload) {
    return request(`/students/${studentId}`, { method: 'PATCH', body: payload })
  },

  deleteStudent(studentId) {
    return request(`/students/${studentId}`, { method: 'DELETE' })
  },

  transferStudent(studentId, newDepartmentId) {
    return request(`/students/${studentId}/transfer`, {
      method: 'POST',
      query: { new_department_id: newDepartmentId },
    })
  },

  getStudentGrades(studentId) {
    return request(`/students/${studentId}/grades`)
  },

  createGrade(payload) {
    return request('/grades', { method: 'POST', body: payload })
  },

  updateGrade(gradeId, value) {
    return request(`/grades/${gradeId}`, { method: 'PATCH', body: { value } })
  },

  deleteGrade(gradeId) {
    return request(`/grades/${gradeId}`, { method: 'DELETE' })
  },

  getInstructors() {
    return request('/instructors')
  },

  createInstructor(payload) {
    return request('/instructors', { method: 'POST', body: payload })
  },

  updateInstructor(instructorId, payload) {
    return request(`/instructors/${instructorId}`, { method: 'PATCH', body: payload })
  },

  deleteInstructor(instructorId) {
    return request(`/instructors/${instructorId}`, { method: 'DELETE' })
  },

  transferInstructor(instructorId, newDepartmentId) {
    return request(`/instructors/${instructorId}/transfer`, {
      method: 'POST',
      query: { new_department_id: newDepartmentId },
    })
  },
}
