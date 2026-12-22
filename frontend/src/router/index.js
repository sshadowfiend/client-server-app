import { createRouter, createWebHistory } from 'vue-router'
import StudentsPage from '../pages/StudentsPage.vue'
import GradesPage from '../pages/GradesPage.vue'
import InstructorsPage from '../pages/InstructorsPage.vue'

const routes = [
  { path: '/', redirect: '/students' },
  {
    path: '/students',
    name: 'students',
    component: StudentsPage,
    meta: { title: 'Студенты' },
  },
  {
    path: '/students/:id/grades',
    name: 'student-grades',
    component: GradesPage,
    meta: { title: 'Оценки студента' },
  },
  {
    path: '/instructors',
    name: 'instructors',
    component: InstructorsPage,
    meta: { title: 'Преподаватели' },
  },
  { path: '/:pathMatch(.*)*', redirect: '/students' },
]

export const router = createRouter({
  history: createWebHistory(),
  routes,
})
