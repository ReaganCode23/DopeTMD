# 🔬 Quantum ATK Script Templates

This note documents how our Python tools package and generate inputs for Quantum ATK and Slurm.

---

## 1. Slurm Batch Script (`TEMPLATEBASH.sh`)
Slurm is the workload manager used on high-performance computing (HPC) clusters like LONI to run Quantum ATK.

### Key SBATCH Parameters:
*   `#SBATCH -p workq`: Submits the job to the standard work queue.
*   `#SBATCH -N 1 -n 48`: Allocates 1 node with 48 CPU cores.
*   `#SBATCH -t 72:00:00`: Sets a 72-hour wall-time limit.
*   `#SBATCH -A rmj_tmd_04`: Allocation account identifier.
*   `#SBATCH --output=FILENAME.txt`: Outputs cluster logs to a text file.

### Environment & Run Command:
The script purges standard modules, loads `intel-mpi/2019.5.281`, exports Intel MPI providers, and executes the simulation:
```bash
time srun -n $SLURM_NTASKS /path/to/atkpython FILENAME.py > FILENAME.out
```
*Note: The standard output of the run is redirected to `FILENAME.out`, which contains the printed bandgaps we harvest later.*

---

## 2. Quantum ATK Script (`TEMPLATEFILEPY1.py`)
This script uses `atkpython` classes to perform Density Functional Theory (DFT) calculations on our generated supercells.

When `Script_Gen.py` runs, it writes the **Lattice vectors**, **Elements**, and **Coordinates** at the very top of the file, then appends the following calculation modules:

### A. LCAOCalculator (LCAO DFT Engine)
Uses SGGA PBE exchange-correlations with a mesh cutoff of 45 Hartree.
*   **k-point sampling**: Density of $8.0\text{ \AA}$ along the in-plane axes, and $1.0\text{ \AA}$ out-of-plane.

### B. Optimize Geometry
Performs relaxation of the crystal structure to find the lowest energy coordinates:
*   **Method**: FIRE optimizer
*   **Force tolerance**: $0.05 \text{ eV/\AA}$
*   **Stress tolerance**: $0.1 \text{ GPa}$
*   Saves the step-by-step history to a `FILENAME_trajectory.hdf5` file.

### C. Analysis Modules
After relaxing the structure, the script calculates:
1.  **Total Energy**: Ground-state energy.
2.  **Bandstructure**: Calculates eigenvalues along the high-symmetry path $\Gamma \rightarrow \text{M} \rightarrow \text{K} \rightarrow \Gamma$.
    *   Prints Valence Band Maximum (VBM), Conduction Band Minimum (CBM), and both **Direct** and **Indirect** bandgaps to standard output.
3.  **Fat Bandstructure**: Projecting bands on elements to see orbital contributions.
4.  **Density of States (DOS) & PDOS**: Calculates electronic state densities.
5.  **Mulliken Population**: Charges and electron densities on individual atoms.

---

## 3. The `FILENAME` Replacement Engine
In both files, our script searches for the placeholder string `FILENAME` and replaces it with the run's unique ID:
`{size}_{BaseMetal}{DopantMetal}{subCount}{ChalcogenSymbol}_{MatrixIndices}`
*Example*: `7x7_MoTa2S_2-15,14`

---

## 🔗 Links
*   **Parent Hub**: [[DopeTMD_Hub|DopeTMD Project Hub]]
*   **Previous**: [[Inital_Understanding/02_Elements_and_Dopants|02. Element Definitions & Dopant Logic]]
*   **Next**: [[04_CSV_Analysis|04. Data Parsing & CSV Harvesting]]
