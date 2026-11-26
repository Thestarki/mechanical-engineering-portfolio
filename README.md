# Mechanical Engineering Portfolio — CAD, FEA & Structural Optimization

A curated portfolio of mechanical design, finite-element analysis (FEA), analytical verification, and structural optimization case studies developed with **SolidWorks**, **Altair HyperMesh / OptiStruct / HyperView**, and **Python**.

Every study follows a complete engineering workflow: **numerical modeling → independent hand-calculation verification → critical FEA audit → mass & manufacturability (DFM) optimization**.

---

## Featured Case Studies

| # | Case Study | Tools & Methods | Key Outcome |
|---|---|---|---|
| **01** | [**Chassis Floor Panel — Static FEA & SIMP Topology Optimization**](./01-chassis-floor-structural-optimization/) | Altair HyperMesh · OptiStruct · HyperView · SolidWorks · Roark · Ashby | **-63.8% to -75.8% mass reduction** (75.7 kg → 45.5 kg → 27.4 kg / 18.4 kg) with **DI ≥ 0.90** binarization and analytical verification within 16% |

---

## Engineering Methodology

1. **Analytical Benchmarking:** Cross-checking FEA displacements and stresses against classical closed-form solutions (*Roark's Formulas*, *Shigley*, *Norton*).
2. **Critical FEA Auditing:** Explicitly inspecting element formulation (*shear locking* in 1st-order `CTETRA4` vs. 2D shell `CQUAD4`), boundary-condition realism, mesh quality (`CHECKEL`), and load-case completeness (`GRAV`, dynamic `2.5g–3g`, modal `EIGRL`).
3. **Design for Manufacturability (DFM):** Translating raw topology/topography density maps into practical sheet-metal / CNC laser-cut geometries using *Ashby* shape factors, *Bralla* DFM rules, and *OptiStruct* manufacturing constraints (`MINDIM`, symmetry, extrusion).

---

## Author

**Fabrício Martins** — Mechanical Engineer (UFLA) · MSc Candidate in Engineering (UNIFEI)
[GitHub](https://github.com/Thestarki) · [LinkedIn](https://www.linkedin.com/in/fabr%C3%ADcio-martins-6b043a220/) · [Published Paper (A1 Journal)](https://www.sciencedirect.com/science/article/abs/pii/S2352710226003190?via%3Dihub)
