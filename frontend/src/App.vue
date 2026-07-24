<script setup lang="ts">
import { ref } from 'vue';
import Navbar from './components/Navbar.vue';

const activeTab = ref('generator');
</script>

<template>
  <div class="min-h-screen bg-gray-50 text-gray-900 flex flex-col font-sans antialiased">
    <!-- Navbar Component -->
    <Navbar v-model:activeTab="activeTab" />

    <main class="flex-1 max-w-7xl w-full mx-auto p-6">
      <div class="p-8 rounded-2xl bg-white border border-gray-200 shadow-sm">
        <h2 class="text-xl font-bold text-gray-800 capitalize flex items-center gap-2">
          <span>Current Tab:</span>
          <span class="text-red-600 font-semibold">{{ activeTab }}</span>
        </h2>
        <p class="text-sm text-gray-500 mt-2">Light mode initialized with LaTeX red & blue theme colors.</p>
      </div>
    </main>
  </div>
</template>


