# AGENTS.md - DopeTMD Studio Guidelines & Rules

## Core Architecture Principles
1. **Component Reuse & Modular Structure**:
   - Never create monolithic views. Extract reusable UI patterns (cards, headers, buttons, alerts, logs) into `src/components/common/`.
   - Keep views focused on layout and delegating logic to subcomponents.

2. **State Management via Pinia**:
   - Mandatory use of Pinia stores (`src/stores/`) for cross-view state and simulation pipeline data.
   - Do NOT pass deep props down multiple view hierarchies when data belongs in global state.

3. **Logic Abstraction via Composables**:
   - Extract API calls, notifications, and complex data transformations into composables in `src/composables/` (e.g., `useApi.ts`, `useElementData.ts`).

4. **Design System & Aesthetics**:
   - **Light Mode Primary**: Default theme is clean light mode (`bg-gray-50`, `bg-white`, `border-gray-200`).
   - **LaTeX Red & Blue Palette**: Primary brand colors are red (`#dc2626`) and blue (`#2563eb`).
   - **Tab Specific Accents**:
     - Generator: Red (`bg-red-50 text-red-600 border-red-200`)
     - Processor: Blue (`bg-blue-50 text-blue-600 border-blue-200`)
     - Extractor: Emerald (`bg-emerald-50 text-emerald-700 border-emerald-200`)
     - Analyzer: Amber (`bg-amber-50 text-amber-700 border-amber-200`)
   - **Lucide Icons**: Use `lucide-vue-next` for all iconography.

---

## Strict Agent Bans & Restrictions
- ❌ **NO Modification of Python Backend Code**: The underlying Python scripts in `Semiconductor_Python_Program/` are authoritative research code and must NOT be altered unless explicitly directed by the user.
- ❌ **NO Inline Dark-Mode Overrides**: Do not mix ad-hoc dark mode classes into light mode components without a theme toggle state.
- ❌ **NO Hardcoded API Endpoints**: Use environment variables or central API configuration in `src/api.ts` / `useApi.ts`.
- ❌ **NO Unchecked Type Casts**: Enforce strict TypeScript interfaces for all simulation payloads and component props.
