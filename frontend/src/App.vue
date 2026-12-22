<script setup>
import ToastContainer from './components/ToastContainer.vue'
import WsStatusWidget from './components/WsStatusWidget.vue'
</script>

<template>
  <div class="app-shell">
    <header class="app-header">
      <div class="container header-inner">
        <nav class="main-nav" aria-label="Разделы">
          <router-link to="/students" class="nav-link">Студенты</router-link>
          <router-link to="/instructors" class="nav-link">Преподаватели</router-link>
        </nav>
      </div>
    </header>

    <main class="app-main">
      <router-view />
    </main>

    <WsStatusWidget />
    <ToastContainer />
  </div>
</template>
