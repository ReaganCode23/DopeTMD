<script setup lang="ts">
import { Database } from 'lucide-vue-next';
</script>

<template>
  <div class="space-y-6">
    <div class="p-6 rounded-2xl bg-white border border-gray-200 shadow-xs flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="p-2.5 rounded-xl bg-emerald-50 text-emerald-700 border border-emerald-200">
          <Database class="w-6 h-6" />
        </div>
        <div>
          <h2 class="text-lg font-bold text-gray-900">Data Extractor</h2>
          <p class="text-xs text-gray-500">Extract bandgaps, Fermi energies, and electronic properties.</p>
        </div>
      </div>
      <span class="px-2.5 py-1 text-xs font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200 rounded-full">
        Step 3
      </span>
    </div>

    <div class="p-12 rounded-2xl bg-white border border-gray-200 border-dashed text-center">
      <p class="text-sm font-medium text-gray-500">Property extraction tables and metrics will be rendered here.</p>
    </div>
  </div>
</template>
