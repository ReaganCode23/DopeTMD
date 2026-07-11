# 🔬 Element Definitions & Dopant Logic

This note outlines how different chemical elements are classified and mapped into the TMD supercell simulation scripts.

## 1. Allowed Elements (from `elements.py`)
Our physical simulations support specific Transition Metals and Chalcogens, categorized by their electrical doping characteristics:

### A. Transition Metals
We categorize metals by their column in the periodic table, which determines their valence electron count and the type of doping they produce when replacing the base metal:

*   **Group 6 (Base Metals)**: 
    *   Molybdenum (`Mo`)
    *   Tungsten (`W`)
*   **Group 5 (p-type Dopants)**: 
    *   Tantalum (`Ta`)
    *   Vanadium (`V`)
    *   Niobium (`Nb`)
*   **Group 7 & 8 (n-type Dopants)**: 
    *   Rhenium (`Re`)
    *   Manganese (`Mn`)
    *   Iron (`Fe`)

### B. Chalcogens (Group 16)
These form the top and bottom layers of the TMD sandwich:
*   Sulfur (`S`)
*   Selenium (`Se`)
*   Tellurium (`Te`)

---

## 2. Doping Configurations in the Codebase

### A. Substitution Doping (`Script_Gen.py`)
In substitution doping, transition metal atoms in the middle layer are replaced. 
*   **Math**: The total number of elements remains $3 \times N^2$. 
*   **Array construction**:
    ```python
    elements = [BaseMetal] * (N**2 - substitutions) + [DopantMetal] * substitutions + [Chalcogen] * (2 * N**2)
    ```

### B. Adatom Doping (`Adatoms.py`)
In adatom doping, metals are added *on top* of the monolayer rather than replacing existing atoms.
*   **Math**: The total number of elements increases to $3 \times N^2 + \text{adatoms}$.
*   **Array construction**:
    ```python
    elements = [BaseMetal] * (N**2) + [Chalcogen] * (2 * N**2) + [AdatomMetal] * adatoms
    ```

---

## 🔗 Links
*   **Parent Hub**: [[DopeTMD_Hub|DopeTMD Project Hub]]
*   **Previous**: [[01_Lattice_and_Coordinates|01. Lattice & Coordinate Mapping]]
*   **Next**: [[03_Script_Generation|03. Quantum ATK Script Templates]]
