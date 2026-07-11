# 🔬 TMD Lattice & Coordinate Mapping

A guide to understanding how the semiconductor crystal structures are modeled and manipulated in this project.

## 1. The TMD "Sandwich" Structure
A Transition Metal Dichalcogenide (TMD) monolayer (like $MoS_2$) consists of a 3-layer sandwich:
*   **Top Layer**: Chalcogens (z-coordinate $\approx 0.20$)
*   **Middle Layer**: Transition Metals (z-coordinate $\approx 0.13$)
*   **Bottom Layer**: Chalcogens (z-coordinate $\approx 0.05$)

## 2. The 7x7 Supercell Math
For a $7 \times 7$ supercell:
*   **Metal Sites**: $7 \times 7 = 49$ sites (Indices: `0` to `48`)
*   **Bottom Chalcogens**: $49$ sites (Indices: `49` to `97`)
*   **Top Chalcogens**: $49$ sites (Indices: `98` to `146`)
*   **Total Atoms**: $147$ atoms.

## 3. How Doping / Substitutions Work in Code
To "dope" the lattice, the script doesn't move coordinates. Instead, it changes the **element type** at specific metal indices.
*   **Base Metal** (e.g., Molybdenum `Mo`): Stored in indices `0` to `48`.
*   **Doping**: If we want 2 substitutions, we choose two indices (e.g., `5` and `12`) and change the atom from `Mo` to `Ta` (Tantalum).

## 4. How Adatoms Work
Adatoms are placed on top of the sandwich. Instead of replacing an existing atom, they are added at new coordinates:
*   **'m' site**: Directly above a Metal atom.
*   **'h' site**: Above the hollow center of a hexagon.

---
## 🔗 Links
*   **Hub**: [[DopeTMD_Hub|DopeTMD Project Hub]]
*   **Next Step**: [[Inital_Understanding/02_Elements_and_Dopants|02. Element Definitions & Dopant Logic]]
