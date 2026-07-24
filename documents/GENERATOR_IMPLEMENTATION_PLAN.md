# Implementation Plan - Structure Generator Module

**Goal**: Build a complete, modular, interactive **Structure Generator** (Step 1) UI form and connect it with Pinia state and Python backend structure creation script (`Script_Gen.py`).

---

## 1. Requirements Overview

The Generator module must allow users to configure:
1. **Lattice Dimensions ($n \times n$)**: Select between $4 \times 4$ ($12.64Å \times 21.10Å$) or $7 \times 7$ ($22.07Å \times 25.00Å$) hexagonal supercells.
2. **Base Metal (Metal 1)**: Choice of transition metals (Molybdenum `Mo`, Tungsten `W`).
3. **Substitutional Metal / Dopant (Metal 2)**: Choice of dopant element (Niobium `Nb`, Rhenium `Re`, Tantalum `Ta`).
4. **Chalcogen**: Choice of chalcogen element (Sulfur `S`, Selenium `Se`, Tellurium `Te`).
5. **Doping Concentration Mode**:
   - **Single Structure Mode**: Specify a target dopant percentage ($0\%$ to $50\%$).
   - **Sweep Concentration Mode**: Specify a range (`start%`, `end%`, `step%`) to batch-generate a spectrum of `.py` calculation scripts.

---

## 2. Component Breakdown

To maintain modularity (as mandated in `AGENT_RULES.md`), `GeneratorView.vue` will be composed of:

```text
src/
├── components/
│   ├── common/
│   │   ├── ViewHeader.vue            # Reusable step header
│   │   ├── Card.vue                  # Styled card wrapper
│   │   ├── ConsoleLog.vue            # Terminal preview for generated .py script
│   │   └── ElementBadge.vue          # Color-coded elemental pill
│   └── generator/
│       ├── LatticeConfigCard.vue     # Lattice dimension & mode select
│       ├── ElementSelectorCard.vue   # Metal1, Metal2, Chalcogen selectors
│       └── ConcentrationSlider.vue   # Doping percentage / sweep controls
└── stores/
    └── useSimulationStore.ts          # Pinia store holding input state
```

---

## 3. Pinia Store Data Contract

```typescript
export interface GeneratorState {
  latticeSize: 4 | 7;
  baseMetal: 'Molybdenum' | 'Tungsten';
  dopantMetal: 'Niobium' | 'Rhenium' | 'Tantalum';
  chalcogen: 'Sulfur' | 'Selenium' | 'Tellurium';
  mode: 'single' | 'sweep';
  singleRatio: number;
  sweepConfig: { start: number; end: number; step: number };
  generatedFiles: string[];
}
```

---

## 4. Verification & Testing Plan

1. **Unit & Type Checks**: Run `npm run build` (`vue-tsc -b`) to verify strict prop interfaces.
2. **Form Interaction**: Test state synchronization across components via Pinia devtools.
3. **Backend Dry Run**: Verify parameters map correctly to `Script_Gen.py` function signatures (`create_random_structures`, `create_sweep_structures`).
