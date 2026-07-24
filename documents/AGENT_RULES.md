# Agent Rules & Coding Standards

This document establishes the official coding standards and behavioral rules for all AI agents and developers working on **DopeTMD Studio**.

---

## 1. Architectural Standards

### A. Modular Component Extraction
- **Rule**: Views must focus solely on view layout and orchestration.
- **Action**: Any card, form group, header, modal, log viewer, or element badge must be extracted into reusable components inside `frontend/src/components/common/`.

### B. Centralized State Management (Pinia)
- **Rule**: All simulation input state (metal choices, dopant ratios, lattice sizes, job IDs, logs) must reside in a Pinia store (`src/stores/simulation.ts`).
- **Reason**: The 4 main views (Generator → Processor → Extractor → Analyzer) form a continuous pipeline and must share state seamlessly.

### C. Logic Abstraction via Composables
- **Rule**: Component files must NOT contain raw `fetch` calls, complex math parsing, or toast notification dispatching inline.
- **Action**: Abstract API calls into `src/composables/useApi.ts` and notification dispatching into `src/composables/useNotification.ts`.

---

## 2. Design System Guidelines

- **Primary Mode**: **Light Mode** (`bg-gray-50`, `bg-white`, `border-gray-200`, `text-gray-900`).
- **Brand Colors**: LaTeX-inspired Red (`#dc2626`) and Blue (`#2563eb`).
- **Tab Color Accent Mapping**:
  - **Generator**: Red theme (`bg-red-50 text-red-600 border-red-200`)
  - **Processor**: Blue theme (`bg-blue-50 text-blue-600 border-blue-200`)
  - **Extractor**: Emerald theme (`bg-emerald-50 text-emerald-700 border-emerald-200`)
  - **Analyzer**: Amber theme (`bg-amber-50 text-amber-700 border-amber-200`)
- **Iconography**: Exclusively use `lucide-vue-next` icons.

---

## 3. Strict Agent Bans (Enforced Restrictions)

| # | Ban Description | Rationale |
| :--- | :--- | :--- |
| **1** | **NO Modification of Python Backend Code** | `Semiconductor_Python_Program/*.py` contains verified scientific research logic. The frontend wraps it; it must not break it. |
| **2** | **NO Monolithic Views** | Writing 300+ line Vue view files without modular components is strictly prohibited. |
| **3** | **NO Direct DOM Mutations** | Do not mutate third-party DOM or window objects directly; rely on Vue reactivity. |
| **4** | **NO Hardcoded Endpoints** | All API URLs must reference `src/api.ts` or environment variables. |
