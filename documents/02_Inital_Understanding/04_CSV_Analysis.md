# 🔬 Data Parsing & CSV Harvesting

This note documents how our Python post-processing tools parse Quantum ATK simulation output logs (`.out` files) and compile them into structured CSV databases.

---

## 1. Information Extracted from Filenames (`extractNameInfo`)
The file name contains metadata about the simulation setup. The function parses the name (e.g. `7x7_WTa2Se_2-11,12,13_op.out`) to extract:
*   **Lattice Size (`latSize`)**: E.g., `7` (representing $7 \times 7$).
*   **Base & Dopant Metal (`atomContentInfo`)**: E.g., `WTa2Se_2` (Tungsten base, Tantalum dopant, 2 substitutions, Selenium chalcogen).
*   **Geometry Optimization (`is_optimized`)**: Appends `_op` if the run was relaxed.
*   **Substituted Positions (`subs`)**: E.g., `[11, 12, 13]`.

---

## 2. Text Parsing Engine (`getValues`)
The script reads the plain-text `.out` output logs line-by-line to harvest the computed physical properties:

### A. Fermi Level
Scans for: `FermiLevelOfBands`
*   Extracts the Fermi energy level of the band structure (in eV).

### B. Energy Bands & Bandgaps
Scans for: `Direct band gap` and `Indirect band gap`
*   Extracts values for the band gaps.
*   In spin-polarized calculations, it tracks spin-up, spin-down, and spin-mix bandgaps along with their transition types (e.g., Direct, Indirect, Metallic).

### C. Ground-State Energy
Scans for: `Total free energy`
*   Extracts the final converged free energy (in eV).

---

## 3. CSV Database Layouts

The parsed data is appended to CSV files inside the output folder (typically `DataFile2CSV/`):

### Standard Doping Dataset Layout
For each substitution configuration, a row is appended with the following columns:

| Column | Type | Description |
| :--- | :--- | :--- |
| `Position1`, `Position2`, ... | Integer | The 1D matrix indices of the doped metal sites. |
| `FermiLvl` | Float | Fermi energy level (eV). |
| `UpBGVal` / `UpBGType` | Float / String | Spin-up bandgap value and its transition type. |
| `DownBGVal` / `DownBGType` | Float / String | Spin-down bandgap value and its transition type. |
| `MixBGVal` / `MixBGType` | Float / String | Spin-mix bandgap value and its transition type. |
| `TotalEnergy` | Float | Total converged free energy (eV). |

---

## 🔗 Links
*   **Parent Hub**: [[DopeTMD_Hub|DopeTMD Project Hub]]
*   **Previous**: [[03_Script_Generation|03. Quantum ATK Script Templates]]
*   **Next**: [[Inital_Understanding/05_Vue_App_Architecture|05. Vue 3 Client Architecture]]
