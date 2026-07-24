<script setup lang="ts">
import { Cpu } from 'lucide-vue-next';
</script>

<template>
  <div class="space-y-6">
    <div class="p-6 rounded-2xl bg-white border border-gray-200 shadow-xs flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="p-2.5 rounded-xl bg-blue-50 text-blue-600 border border-blue-200">
          <Cpu class="w-6 h-6" />
        </div>
        <div>
          <h2 class="text-lg font-bold text-gray-900">DFT Processor</h2>
          <p class="text-xs text-gray-500">Configure Quantum Espresso & simulation execution parameters.</p>
        </div>
      </div>
      <span class="px-2.5 py-1 text-xs font-semibold bg-blue-50 text-blue-700 border border-blue-200 rounded-full">
        Step 2
      </span>
    </div>

    <div class="p-12 rounded-2xl bg-white border border-gray-200 border-dashed text-center">
      <p class="text-sm font-medium text-gray-500">DFT calculation options & execution logs will be placed here.</p>
    </div>
  </div>
</template>
