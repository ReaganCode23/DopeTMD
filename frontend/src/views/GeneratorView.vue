<script setup lang="ts">
import { Zap } from 'lucide-vue-next';
</script>

<template>
  <div class="space-y-6">
    <!-- View Header Card -->
    <div class="p-6 rounded-2xl bg-white border border-gray-200 shadow-xs flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="p-2.5 rounded-xl bg-red-50 text-red-600 border border-red-200">
          <Zap class="w-6 h-6" />
        </div>
        <div>
          <h2 class="text-lg font-bold text-gray-900">Structure Generator</h2>
          <p class="text-xs text-gray-500">Configure TMD material structures and dopant parameters.</p>
        </div>
      </div>
      <span class="px-2.5 py-1 text-xs font-semibold bg-red-50 text-red-700 border border-red-200 rounded-full">
        Step 1
      </span>
    </div>

    <!-- Content Placeholder Grid -->
    <div class="p-12 rounded-2xl bg-white border border-gray-200 border-dashed text-center">
      <p class="text-sm font-medium text-gray-500">Generator form controls will be built here.</p>
    </div>
  </div>
</template>

