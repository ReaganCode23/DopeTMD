# Frontend Architecture Overview

- **Related Nodes**: [[DopeTMD_Hub]], [[AGENT_RULES]], [[MILESTONE_01_NAVBAR]], [[MILESTONE_02_VIEW_STUBS]]

---

## Technical Stack
- **Framework**: Vue 3 (Composition API `<script setup lang="ts">`)
- **Styling**: Tailwind CSS v4
- **State Management**: Pinia (`src/stores/`)
- **Iconography**: `lucide-vue-next`

---

## Directory Blueprint

```text
frontend/src/
├── api.ts                      # Central API client configuration
├── assets/                     # Static assets & styles
├── components/
│   ├── Navbar.vue              # Top navigation bar component
│   └── common/                 # Reusable UI primitives
├── composables/                # Shared logic & API hooks
├── stores/                     # Pinia stores
├── views/                      # Step view containers
│   ├── GeneratorView.vue
│   ├── ProcessorView.vue
│   ├── ExtractorView.vue
│   └── AnalyzerView.vue
├── App.vue                     # Main application layout
└── main.ts                     # Vue application entrypoint
```
