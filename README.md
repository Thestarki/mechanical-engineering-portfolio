# Mechanical Engineering Portfolio — Structural FEA, Machine Design & Mobile Hydraulics

A curated engineering portfolio of structural analysis, finite-element optimization, machine-element design, and mobile hydraulic systems developed with **SolidWorks**, **Altair HyperMesh / OptiStruct / HyperView**, and **Python** (reproducible Jupyter calculation notebooks, vector ISO 1219-1 schematics, automated Excel BOMs, and Word/PDF calculation reports with native Office Math equations).

Every case study follows a **single-source-of-truth engineering methodology**:
**Centralized inputs (with source tags) → Executed Jupyter Notebook → JSON data contract → Automated vector drawings, BOMs & Calculation Reports → Independent cross-checks (`Memorial × JSON`)**.

---

## Featured Case Studies

| # | Case Study | Tools & Standards | Key Engineering Outcome |
|---|---|---|---|
| **01** | [**Chassis Floor Panel — Static FEA & SIMP Topology Optimization**](./01-chassis-floor-structural-optimization/) | Altair HyperMesh · OptiStruct · HyperView · SolidWorks · Roark · Ashby | **−63.8% to −75.8% mass reduction** (`75.7 kg → 45.5 kg → 27.4 kg / 18.4 kg`), `DI ≥ 0.90` binarization, Roark analytical cross-check & **25/25** verification checks |
| **02** | [**70 cm Forestry Mulcher — Complete Hydraulic System Design**](./02-forestry-mulcher-hydraulic-design/) | Vacca & Franzoni · Rexroth Vol. 3 · ISO 1219-1 · ISO 4406 · Darcy-Weisbach | **23 HP / 35.4 L/min @ 175 bar** unit; high-speed 14 cc motor (`41.5 m/s`, `13.76 kJ`), anti-cavitation/shock manifold, thermal balance (`≥ 4.6 kW`) & **31/31** checks |
| **03** | [**70 cm Forestry Mulcher — Structural & Machine Elements Design**](./03-forestry-mulcher-structural-design/) | Shigley · Norton · Roark · Rao · ISO 281 · AWS D1.1 · IIW · ISO 21940-11 | Full verification under **16.6 kN / 3,232 N·m** stall impact: AISI 1045 shafts (DE-Goodman), 4× SKF 32008 X (`L10h`, `s0 = 9.0`), tube buckling, welds (FAT 36), bolted joints, critical speed (`7.4× n_op`) & **31/31** checks |

---

## Engineering Methodology

1. **Single-Source-of-Truth Notebooks:** All inputs are tagged by origin (`[CAD]`, `[FEA]`, `[cat]`, `[adotado]`, `[req.]`), executed end-to-end in Jupyter, and exported to a structured JSON contract consumed by the schematic, BOM, and report generators.
2. **Independent Analytical Verification:** Every study pairs numerical or design calculations with independent cross-checks (Kirchhoff-Love plate theory vs. OptiStruct FEA, energy balance across operating regimes, Hagen-Poiseuille vs. Darcy-Weisbach, work-energy in inertial start/impact, and Dunkerley vs. Rayleigh critical speed).
3. **Design for Manufacturability & Field Reliability:** Honest engineering audits covering element formulation (*shear locking* in `CTETRA4` vs. `CQUAD4`), sheet-metal DFM (`EXTRUDE`, fillets), bearing fixed/floating thermal expansion (`ΔL = 0.34 mm`), notch fillet radii on turned shafts, and dynamic balancing (`ISO 21940-11 G 16`).

---

## Author

**Fabrício Martins** — Mechanical Engineer (UFLA) · MSc Candidate in Engineering (UNIFEI)
[GitHub](https://github.com/Thestarki) · [LinkedIn](https://www.linkedin.com/in/fabr%C3%ADcio-martins-6b043a220/) · [Published Paper (A1 Journal)](https://www.sciencedirect.com/science/article/abs/pii/S2352710226003190?via%3Dihub)
