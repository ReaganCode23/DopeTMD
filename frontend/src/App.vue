<script setup lang="ts">
import { ref } from 'vue';
import Navbar from './components/Navbar.vue';
import GeneratorView from './views/GeneratorView.vue';
import ProcessorView from './views/ProcessorView.vue';
import ExtractorView from './views/ExtractorView.vue';
import AnalyzerView from './views/AnalyzerView.vue';

const activeTab = ref('generator');
</script>

<template>
  <div class="min-h-screen bg-gray-50 text-gray-900 flex flex-col font-sans antialiased">
    <!-- Navbar Component -->
    <Navbar v-model:activeTab="activeTab" />

    <!-- Main Content Area with View Switcher -->
    <main class="flex-1 max-w-7xl w-full mx-auto p-4 sm:p-6">
      <GeneratorView v-if="activeTab === 'generator'" />
      <ProcessorView v-else-if="activeTab === 'processor'" />
      <ExtractorView v-else-if="activeTab === 'extractor'" />
      <AnalyzerView v-else-if="activeTab === 'analyzer'" />
    </main>
  </div>
</template>



