<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import ToastContainer from './components/ToastContainer.vue'

const route = useRoute()

const isStudentsSection = computed(() => route.path.startsWith('/students'))
const isInstructorsSection = computed(() => route.path.startsWith('/instructors'))
</script>

<template>
  <div class="app-shell">
    <header class="app-header">
      <div class="container header-inner">
        <nav class="main-nav" aria-label="Разделы">
          <router-link
            to="/students"
            class="nav-link"
            :class="{ 'router-link-active': isStudentsSection }"
          >
            Студенты
          </router-link>
          <router-link
            to="/instructors"
            class="nav-link"
            :class="{ 'router-link-active': isInstructorsSection }"
          >
            Преподаватели
          </router-link>
        </nav>
      </div>
    </header>

    <main class="app-main">
      <router-view />
    </main>

    <ToastContainer />
  </div>
</template>
