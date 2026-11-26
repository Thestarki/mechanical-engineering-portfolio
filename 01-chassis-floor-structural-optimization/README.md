# Case Study 01 — Vehicle Chassis Floor Panel: Linear Static FEA & SIMP Topology Optimization

> **Tools:** SolidWorks · Altair HyperMesh / OptiStruct / HyperView 2025 · Python (`matplotlib`)
> **Methods:** Linear Static FEA · Closed-Form Plate Verification (*Roark*) · Material & Shape Indices (*Ashby*) · SIMP Topology Optimization (*OptiStruct*)

*(Note: All component identifiers and internal references have been anonymized to a generic **Chassis Floor Panel** designation.)*

---

## Executive Summary

This two-phase structural engineering case study evaluates and optimizes a steel vehicle **Chassis Floor Panel** (`900 × 1,400 mm`):

- **Phase 1 — Baseline Linear Static Analysis (`t = 7.93 mm`, `75.72 kg`):** Identified severe over-engineering under static loading (`2,373.6 N`), with maximum FEA deflection of only **`0.0313 mm`** (`L/12,046`) and analytical bending stress of **`~8.15 MPa`** (`FS ≈ 30.7` for ASTM A36 steel). Validated FEA against closed-form Kirchhoff-Love plate theory (*Roark's Formulas*, Cap. 11) and audited modeling assumptions (*Logan*, *Norton*, *Ashby*).
- **Phase 2 — Thickness Reduction (`t = 4.76 mm / 3/16"`, `45.48 kg`) + SIMP Topology Optimization:** Separated **Design Space** (`PSOLID 1`, `297,176` elements) from **Non-Design Space** (`PSOLID 2`, fastener collars around all mounting holes) and solved two mass-fraction targets (`MASSFRAC ≤ 60%` and `MASSFRAC ≤ 40%`) minimizing global compliance.

### Key Results Across Design Iterations

| Design Stage | Thickness | Total Mass | Mass Savings vs. Baseline | Compliance (Final) | Discreteness (0/1) |
|---|---|---:|---:|---:|---:|
| **Phase 1 — Baseline Solid Plate** | 7.93 mm (5/16") | 75.72 kg | — | 5.88 N·mm *(static case 1)* | — |
| **Phase 2 — Sheet Reduction (Full)** | 4.76 mm (3/16") | 45.48 kg | **-39.9%** (-30.2 kg) | — | — |
| **Phase 2 — Topology Opt. (60% Mass)** | 4.76 mm (3/16") | **27.40 kg** | **-63.8%** (-48.3 kg) | **157.74 N·mm** (-63.4% vs. Iter. 0) | **0.90** (87.0% binary) |
| **Phase 2 — Topology Opt. (40% Mass)** | 4.76 mm (3/16") | **18.36 kg** | **-75.8%** (-57.4 kg) | **161.98 N·mm** (-83.1% vs. Iter. 0) | **0.92** (94.1% binary) |

> **Pareto Efficiency Highlight:** Removing an additional **9.04 kg (-33.0%)** between the 60% and 40% topology runs increased compliance by only **+2.69%** (`157.74 → 161.98 N·mm`), proving that the primary load paths are tightly concentrated within the retained 40% material budget.

### Full Technical Reports (PDF)

- 📄 [**Report 01 — Linear Static FEA, Analytical Verification & Mass Trade-off (PDF, 5 pages)**](./reports/01_Analise_Linear_Estatica_Assoalho_Chassi.pdf)
- 📄 [**Report 02 — SIMP Topology Optimization & Pareto Analysis (PDF, 4 pages)**](./reports/02_Otimizacao_Topologica_Assoalho_Chassi.pdf)

---

## Phase 1 — Baseline Linear Static FEA & Analytical Verification

- **Model:** `900 × 1,400 × 7.93 mm` steel plate (`E = 210 GPa`, `ν = 0.30`, `ρ = 7,850 kg/m³`), `601,999` `CTETRA4` elements, `154,617` nodes, `380,670` active DOFs, solved via MUMPS direct sparse solver (`Epsilon = 1.22 × 10⁻¹²`).
- **Boundary Conditions & Loads:** `27,727` constrained bottom-face nodes (`SPC = 1`, three transverse support strips forming two bending spans `L₁ = 308.9 mm` and critical span `L₂ = 376.7 mm`) and `28,762` loaded nodes totaling `Fz = -2,373.65 N` (`242.0 kgf`).
- **Analytical Cross-Check (*Roark's Formulas*, Table 11.4):** Clamped-clamped strip integration over the critical right edge of Span 2 (`L₂ = 376.7 mm`, `F = 437.2 N`) predicts **`w = 0.0372–0.0409 mm`** vs. **`0.0313 mm`** in OptiStruct (`Grid 2782`) — a `-16%` stiffer FEA response explained by lateral plate load-sharing and `CTETRA4` bending *shear locking* (*Logan* Ch. 11–12, *Norton* Ch. 8).

| HyperMesh Setup (Loads & Supports) | Tetrahedral Mesh Detail (t = 7.93 mm) |
|---|---|
| ![Static Loads and BCs](./images/01_static_loads_bcs.png) | ![Static Mesh Detail](./images/02_static_mesh_detail.png) |

| 2D Structural Map Reconstructed from `.fem` Deck | HyperView Displacement Contour (Max = 0.0313 mm) |
|---|---|
| ![2D Structural Map](./images/03_static_fem_map.png) | ![HyperView Displacement](./images/04_static_displacement.png) |

### Parametric Mass vs. Stiffness & Safety Factor Trade-off (*Roark + Ashby*)

![Ashby Trade-off Curves](./images/05_static_ashby_tradeoff.png)

---

## Phase 2 — SIMP Topology Optimization (`t = 4.76 mm / 3/16"`)

### Pre-Processing & Problem Formulation

- **Design vs. Non-Design Separation:**
  - `PSOLID 1 (design)`: `297,176` elements (`45.21 kg`, 99.4% volume) — free SIMP density field `ρ ∈ [0.01, 1.0]`.
  - `PSOLID 2 (nondesign)`: `7,695` elements (`0.275 kg`, 0.6% volume) — fixed collars preserving all bolted mounting interfaces.
- **Mesh Quality (`CHECKEL`):** `99.91%` of `304,871` elements within recommended thresholds.
- **Loads & Supports:** `7,885` `SPC` nodes across 4 bottom support pads (`Z = 0`) and `13` vertical point loads totaling `Fz = -1,950.0 N` (`198.8 kgf`).
- **Optimization Formulation (`OptiStruct 2025`):**
  - **Objective:** Minimize Total Compliance (`DESOBJ(MIN) = COMP`)
  - **Constraint:** `MASSFRAC(PSOLID 1) ≤ 0.60` (Run B, 6 iterations, 1m45s) and `≤ 0.40` (Run A, 12 iterations, 3m19s)
  - **Manufacturing Controls (`DTPL`):** `MEMBSIZ = 10.0 mm` (minimum member size), global-averaging checkerboard control, `PATRN 1-PLANE`.

| Top View (13 Load Points & Cutout) | Non-Design Fastener Collars & Mesh | Bottom View (4 SPC Support Pads) |
|---|---|---|
| ![Top Setup](./images/06_topo_setup_top.png) | ![Non-Design Collars](./images/07_topo_nondesign_mesh.png) | ![Bottom Supports](./images/08_topo_supports_bottom.png) |

### Converged Element Density Field (`MASSFRAC ≤ 60%`, Iteration 6)

![Topology Density Plot](./images/09_topo_density_iter6.png)

*Red (`ρ = 1.0`) highlights the essential load paths bridging the mounting collars, central cutout ring, and lower support pads; dark blue (`ρ = 0.01`) identifies structurally redundant material suitable for weight-relief cutouts.*

### Convergence, 0/1 Binarization & Pareto Efficiency (`60%` vs. `40%`)

![Convergence and Density Histogram](./images/10_topo_convergence_histogram.png)

![Mass Reduction Journey and Pareto Efficiency](./images/11_topo_mass_pareto.png)

---

## Critical Engineering Audit & Next Steps (CAD Reconstruction — V3)

To transition this topology concept into a production-ready sheet-metal part:

1. **Sheet-Metal Manufacturing Constraints (`EXTRUDE` + Lateral Symmetry):** Update `DTPL PATRN` from `(0, 0, 1)` to lateral symmetry at `X = 450 mm` (`normal = (1, 0, 0)`) and add **`EXTRUDE` along Z** so all weight-relief cutouts are 100% through-thickness for direct **CNC laser / plasma cutting**.
2. **Distributed Load Coupling (`RBE3` / `PLOAD4`) & Full Load Envelope:** Replace individual nodal point forces with `RBE3` spiders on the *Non-Design* bolt holes, include self-weight (`GRAV`), dynamic bump/braking/torsion subcases (`2.5g–3.0g`), and **normal modes (`EIGRL`)**.
3. **OSSmooth Geometry Extraction & Verification FEA:** Extract the `ρ ≥ 0.30` Laplacian-smoothed STL via **OSSmooth**, remodel parametrically in **SolidWorks** with generous cutout fillets (`R ≥ 15–20 mm` to control `Kt`), and verify final **von Mises stress**, deflection, and natural frequencies on a 2D shell (`CQUAD4`) or quadratic `CTETRA10` mesh.

---

## Technical References

- **Altair Engineering** — *Practical Aspects of Structural Optimization with Altair OptiStruct* (Ch. 8, 11, 13 & OSSmooth).
- **Young, W. C. & Budynas, R. G.** — *Roark's Formulas for Stress and Strain* (Ch. 11, Table 11.4).
- **Ashby, M. F.** — *Materials Selection in Mechanical Design*, 3rd ed. (Ch. 5, 11 & Section 12.6 — *Increasing the Stiffness of Steel Sheet*).
- **Budynas, R. G. & Nisbett, J. K.** — *Shigley's Mechanical Engineering Design*, 10th ed. (Ch. 3 & 5).
- **Logan, D. L.** — *A First Course in the Finite Element Method*, 5th ed. (Ch. 7, 11, 12); **Norton, R. L.** — *Machine Design*, 4th ed. (Ch. 5 & 8).
- **Bralla, J. G.** — *Design for Manufacturability Handbook*, 2nd ed.; **Slocum, A. H.** — *FUNdaMENTALS of Design* (Topic 8).
