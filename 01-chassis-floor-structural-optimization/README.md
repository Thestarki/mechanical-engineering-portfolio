# Case Study 01 — Vehicle Chassis Floor Panel: Linear Static FEA & SIMP Topology Optimization

> **Tools:** SolidWorks · Altair HyperMesh / OptiStruct / HyperView 2025 · Python (`Jupyter`, `matplotlib`, `python-docx` OMML)
> **Methods:** Linear Static FEA · Closed-Form Plate Verification (*Roark*) · Material & Shape Indices (*Ashby*) · SIMP Topology Optimization (*OptiStruct*)

*(Note: All component identifiers and internal references have been anonymized to a generic **Chassis Floor Panel** designation.)*

---

## Executive Summary

This two-phase structural engineering case study evaluates and optimizes a steel vehicle **Chassis Floor Panel** (`900 × 1,400 mm`) using a fully reproducible calculation-sheet workflow:

- **Phase 1 — Baseline Linear Static Analysis (`t = 7.93 mm`, `75.72 kg`):** Identified severe over-engineering under static loading (`2,373.6 N`), with maximum FEA deflection of **`0.0313 mm`** (`L₂/12,046`) and analytical bending stress of **`8.15 MPa`** (`FS ≈ 30.7` for ASTM A36 steel). Validated against closed-form Kirchhoff-Love plate theory (*Roark's Formulas*, Cap. 11) and audited for element formulation and load completeness (*Logan*, *Norton*, *Ashby*).
- **Phase 2 — Thickness Reduction (`t = 4.76 mm / 3/16"`, `45.48 kg`) + SIMP Topology Optimization:** Separated **Design Space** (`PSOLID 1`, `297,176` elements) from **Non-Design Space** (`PSOLID 2`, fastener collars around all mounting holes) and solved two mass-fraction targets (`MASSFRAC ≤ 60%` and `MASSFRAC ≤ 40%`) minimizing global compliance.

### Key Results Across Design Iterations

| Design Stage | Thickness | Total Mass | Mass Savings vs. Baseline | Compliance / Deflection | Discreteness (0/1) |
|---|---|---:|---:|---:|---:|
| **Phase 1 — Baseline Solid Plate** | 7.93 mm (5/16") | 75.72 kg | — | `w = 0.0313 mm` (`C = 5.88 N·mm`) | — |
| **Phase 2 — Sheet Reduction (Full)** | 4.76 mm (3/16") | 45.48 kg | **−39.9%** (−30.2 kg) | `w ≈ 0.146 mm` *(est.)* | — |
| **Phase 2 — Topology Opt. (60% Mass)** | 4.76 mm (3/16") | **27.40 kg** | **−63.8%** (−48.3 kg) | **157.74 N·mm** (−63.4% vs. Iter. 0) | **0.90** (87.0% binary) |
| **Phase 2 — Topology Opt. (40% Mass)** | 4.76 mm (3/16") | **18.36 kg** | **−75.8%** (−57.4 kg) | **161.98 N·mm** (−83.1% vs. Iter. 0) | **0.92** (94.1% binary) |
| **DFM Target (3.0 mm + Ribs/Flanges)** | 3.00 mm + beads | **28.65 kg** | **−62.2%** (−47.1 kg) | `w ≈ 0.165 mm` (`FS 3g ≈ 2.7`) | — |

> **Pareto Efficiency Highlight:** Removing an additional **9.04 kg (−33.0%)** between the 60% and 40% topology runs increased compliance by only **+2.69%** (`157.74 → 161.98 N·mm`), proving that the primary load paths are tightly concentrated within the retained 40% material budget.

### Full Calculation Memorial & Reproducible Files

- 📄 [**Unified Calculation Memorial (PDF, 23 pages — Calculation Sheets 0–7, OMML Equations & Verification)**](./reports/Memorial_de_calculo_Assoalho_estrutural_de_chassi.pdf)
- 📝 [**Unified Calculation Memorial (Word `.docx` with native Office Math)**](./reports/Memorial_de_calculo_Assoalho_estrutural_de_chassi.docx)
- 📓 [**Executed Calculation Notebook (`.ipynb`)**](./estudo_estrutural_assoalho.ipynb) · [**JSON Data Contract**](./estudo_estrutural_assoalho_resultados.json)
- ✅ **Automated Verification (Sheet 7):** **10/10** structural/numerical criteria, **6/6** independent cross-checks (`ρ·V` mass, SIMP fractions, load balance, Roark Green/uniform ratio), and **9/9** `Memorial × JSON` matches passed.

---

## Visual Highlights

| HyperMesh Setup (Loads & Supports) | Tetrahedral Mesh Detail (`t = 7.93 mm`) |
|---|---|
| ![Static Loads and BCs](./images/01_static_loads_bcs.png) | ![Static Mesh Detail](./images/02_static_mesh_detail.png) |

| 2D Structural Map Reconstructed from `.fem` Deck | HyperView Displacement Contour (`Max = 0.0313 mm`) |
|---|---|
| ![2D Structural Map](./images/03_static_fem_map.png) | ![HyperView Displacement](./images/04_static_displacement.png) |

| Non-Design Fastener Collars (`t = 4.76 mm`) | Converged SIMP Density Field (`MASSFRAC ≤ 60%`) |
|---|---|
| ![Non-Design Collars](./images/07_topo_nondesign_mesh.png) | ![Topology Density Plot](./images/09_topo_density_iter6.png) |

---

## Technical References

- **Altair Engineering** — *Practical Aspects of Structural Optimization with Altair OptiStruct* (Ch. 8, 11, 13 & OSSmooth).
- **Young, W. C. & Budynas, R. G.** — *Roark's Formulas for Stress and Strain* (Ch. 11, Table 11.4).
- **Ashby, M. F.** — *Materials Selection in Mechanical Design*, 3rd ed. (Ch. 5, 11 & §12.6).
- **Budynas, R. G. & Nisbett, J. K.** — *Shigley's Mechanical Engineering Design*, 10th ed. (Ch. 3 & 5).
- **Logan, D. L.** — *A First Course in the Finite Element Method*, 5th ed.; **Norton, R. L.** — *Machine Design*, 4th ed.; **Bralla, J. G.** — *Design for Manufacturability Handbook*.
