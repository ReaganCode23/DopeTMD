<script setup lang="ts">
import { LineChart } from 'lucide-vue-next';
</script>

<template>
  <div class="space-y-6">
    <div class="p-6 rounded-2xl bg-white border border-gray-200 shadow-xs flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="p-2.5 rounded-xl bg-amber-50 text-amber-700 border border-amber-200">
          <LineChart class="w-6 h-6" />
        </div>
        <div>
          <h2 class="text-lg font-bold text-gray-900">Results Analyzer</h2>
          <p class="text-xs text-gray-500">Plot interactive Band Structures & Density of States (DOS).</p>
        </div>
      </div>
      <span class="px-2.5 py-1 text-xs font-semibold bg-amber-50 text-amber-700 border border-amber-200 rounded-full">
        Step 4
      </span>
    </div>

    <div class="p-12 rounded-2xl bg-white border border-gray-200 border-dashed text-center">
      <p class="text-sm font-medium text-gray-500">Interactive charts and band structure graphs will be displayed here.</p>
    </div>
  </div>
</template>
