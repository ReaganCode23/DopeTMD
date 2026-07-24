<script setup lang="ts">
import { ref } from 'vue';
import { Zap, Cpu, Database, LineChart, Menu, X } from 'lucide-vue-next';

defineProps<{
  activeTab?: string;
}>();

const emit = defineEmits<{
  (e: 'update:activeTab', tab: string): void;
}>();

const tabs = [
  { 
    id: 'generator', 
    label: 'Generator', 
    icon: Zap,
    activeColor: 'bg-red-50 text-red-600 border-red-200 shadow-xs font-semibold hover:bg-red-100/70',
    iconColor: 'text-red-500'
  },
  { 
    id: 'processor', 
    label: 'Processor', 
    icon: Cpu,
    activeColor: 'bg-blue-50 text-blue-600 border-blue-200 shadow-xs font-semibold hover:bg-blue-100/70',
    iconColor: 'text-blue-500'
  },
  { 
    id: 'extractor', 
    label: 'Extractor', 
    icon: Database,
    activeColor: 'bg-emerald-50 text-emerald-700 border-emerald-200 shadow-xs font-semibold hover:bg-emerald-100/70',
    iconColor: 'text-emerald-600'
  },
  { 
    id: 'analyzer', 
    label: 'Analyzer', 
    icon: LineChart,
    activeColor: 'bg-amber-50 text-amber-700 border-amber-200 shadow-xs font-semibold hover:bg-amber-100/70',
    iconColor: 'text-amber-600'
  },
];

const mobileMenuOpen = ref(false);

function selectTab(tabId: string) {
  emit('update:activeTab', tabId);
  mobileMenuOpen.value = false;
}
</script>

<template>
  <header class="border-b border-gray-200 bg-white shadow-xs">
    <div class="max-w-7xl mx-auto px-6 py-3 flex items-center justify-between gap-8">
      <div class="flex items-center gap-6"> 
        <!-- Basic Clean Brand Title -->
        <span class="text-base font-bold text-gray-900 tracking-tight shrink-0 flex items-center gap-1.5">
          <span class="text-red-600">Dope</span>
          <span class="text-blue-600">TMD</span>
        </span>

        <!-- Navigation Tabs (Left Aligned next to Brand) -->
        <nav class="hidden md:flex items-center gap-2">
          <button
            v-for="tab in tabs"
            :key="tab.id"
            @click="selectTab(tab.id)"
            class="px-3.5 py-1.5 rounded-lg text-xs font-medium border transition-all duration-150 flex items-center gap-2 select-none cursor-pointer"
            :class="activeTab === tab.id 
              ? tab.activeColor 
              : 'bg-gray-50 text-gray-600 border-gray-200 hover:text-gray-900 hover:bg-gray-100'"
          >
            <component 
              :is="tab.icon" 
              class="w-4 h-4 shrink-0" 
              :class="activeTab === tab.id ? '' : tab.iconColor"
            />
            <span>{{ tab.label }}</span>
          </button>
        </nav>
      </div>

      <div class="flex items-center gap-3">
        <!-- Mobile Hamburger Button -->
        <button
          @click="mobileMenuOpen = !mobileMenuOpen"
          class="md:hidden p-2 rounded-lg text-gray-600 border border-gray-200 cursor-pointer"
        >
          <component :is="mobileMenuOpen ? X : Menu" class="w-5 h-5" />
        </button>
      </div>
    </div>

    <!-- Mobile Navigation section -->
    <div v-if="mobileMenuOpen" class="md:hidden border-t border-gray-200 px-4 py-3 space-y-2">
      <button 
        v-for="tab in tabs"
        :key="tab.id"
        @click="selectTab(tab.id)"
        class="w-full px-4 py-2.5 rounded-lg text-sm font-medium border text-left transition-colors flex items-center justify-between cursor-pointer"
        :class="activeTab === tab.id
          ? tab.activeColor
          : 'bg-white text-gray-700 border-gray-200 hover:bg-gray-100'"
      >
        <div class="flex items-center gap-2.5">
          <component 
            :is="tab.icon" 
            class="w-4 h-4 shrink-0" 
            :class="activeTab === tab.id ? '' : tab.iconColor"
          />
          <span>{{ tab.label }}</span>
        </div>
      </button>
    </div>
  </header>
</template>








