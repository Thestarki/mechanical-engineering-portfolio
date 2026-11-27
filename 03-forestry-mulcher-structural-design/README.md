# Case Study 03 — 70 cm Forestry Mulcher: Structural & Machine Elements Design

> **Tools:** SolidWorks (Production CAD Geometry) · Python (`Jupyter`, `matplotlib`, `python-docx` OMML) · Vector A3 Mechanical Drawing Generator
> **Standards & Methods:** *Shigley* (DE-Goodman Fatigue, Marin Factors, Keyways, Fasteners) · *ISO 281 / ISO 76* (SKF 32008 X Tapered Roller Bearings) · *Roark* (Thin-Wall Shell Buckling) · *AWS D1.1 & IIW FAT 36* (Welds) · *Rao* (Rayleigh & Dunkerley Critical Speed) · *ISO 21940-11* (`G 16` Balancing)

---

## Executive Summary

Complete structural and machine-element verification of the **70 cm forestry mulcher** rotating assembly, directly coupled to the hydraulic operating envelope from [Case Study 02](../02-forestry-mulcher-hydraulic-design/) (`2,032 rpm`, `41.5 m/s`, `13.76 kJ`, `T_cont = 36.6 N·m`, `F_belt = 715 N`):

- **Governing Load Case — Inertial Stall Impact:** While continuous hydraulic cutting torque is modest (`36.6 N·m`), abrupt deceleration of the `13.76 kJ` drum on a stump or rock (`Δt = 0.04 s`) generates an impulsive load of **`T_imp = 3,232 N·m`** and **`F_imp = 16.58 kN`** on a single cutting tooth (with V-belt slip acting as a mechanical fuse protecting the hydraulic motor).
- **Drive & Idle Shafts (`AISI 1045` Cold-Drawn):** Verified across all three critical stepped sections (keyseat `Ø38.10`, `M40×1.5` locknut thread, and `Ø53.98 → Ø40.00` shoulder) using **DE-Goodman** at `99%` reliability (`n_f = 8.18`, `n_y,imp = 6.08`) and bearing angular slope (`0.109 mrad ≤ 1.20 mrad`). Flagged a critical CAD detailing action: specify minimum shoulder fillet radius `r ≥ 1.5 mm` on the shaft manufacturing drawings.
- **Bearing Arrangement (`4× SKF 32008 X` Tapered Rollers):** Back-to-back `"O"` pairs in left and right hubs achieve `L_10h > 1.2 × 10⁶ h` (even at conservative `C = 52.8 kN` and impact factor `f_d = 1.8`) and static safety `s_0 = 9.00` under impact. Identified axial thermal expansion of the `717 mm` central tube (`ΔL = 0.34 mm` at `ΔT = 40 °C`), specifying **left hub fixed / right hub floating**.
- **Central Tube, Welds, Joints & Rotordynamics:** `Ø203.2 × 3.0 mm` `AISI 1020` tube verified under impact von Mises (`n_y = 4.49`) and thin-wall torsional buckling (`n_flamb = 44.5`); `h = 6 mm` continuous `ER70S-6` tooth-holder fillet weld identified as the tightest structural link (`τ_imp = 84.3 MPa ≤ 145 MPa AWS`, `n = 1.71`; `IIW FAT 36` fatigue passed); keyway (`DIN 6885`), `8× M12 cl. 8.8` flange bolts, `7× M16 cl. 8.8` hub bolts, and `Ø30 mm` linkage pins verified; first bending critical speed **`15,048 rpm` (`7.4× n_op`)** confirmed by both Rayleigh and Dunkerley methods, paired with `ISO 21940-11 G 16` dynamic balancing (`U ≤ 4,263 g·mm`).

### Verification Summary (**31/31 Checks Passed**)

| Subsystem | Key Result | Criterion / Standard | Status |
|---|---|---|---|
| **Left Drive Shaft (`AISI 1045 CD`)** | `n_f = 8.18` · `n_y(imp) = 6.08` · `θ = 0.109 mrad` | `n_f ≥ 1.5` · `θ ≤ 1.2 mrad` (Shigley) | **OK** |
| **Bearings (`4× SKF 32008 X`)** | `L_10h = 1.27M h` (cons.) · `s_0 = 9.00` | `L_10h ≥ 4,000 h` · `s_0 ≥ 2.0` (ISO 281/76) | **OK** |
| **Central Tube (`Ø203.2 × 3.0 mm`)** | `n_y(imp) = 4.49` · `n_flamb = 44.5` | `n_y ≥ 1.5` · `n_flamb ≥ 2.5` (Roark Cap. 15) | **OK** |
| **Tooth-Holder Weld (`h = 6 mm`)** | `τ_imp = 84.3 MPa` (`n = 1.71`) · `Δτ = 1.9 MPa` | `≤ 145 MPa` (AWS D1.1) · `≤ 21.1 MPa` (IIW FAT 36) | **OK** |
| **Keyway, Bolts & Linkage Pin** | Key `n = 13.8` · Flange `n_slip = 100` · Hub `n = 33.4` · Pin `n = 64.7` | `n ≥ 2.0` (DIN 6885 / ISO 898-1) | **OK** |
| **Rotordynamics & Balancing** | `n_cr = 15,048 rpm` (`7.4× n_op`) · `G 16` | `n_cr ≥ 2.0× n_op` (Rayleigh / Dunkerley) | **OK** |

---

## Structural Arrangement & Free-Body Diagram (A3 Vector Drawing)

![Structural Cutaway and Free-Body Diagram](./images/Esquema_estrutural_Desbastador_70cm.png)

### Deliverables & Reproducible Files

- 📄 [**Calculation Memorial (PDF, 26 pages — Calculation Sheets 0–10, OMML Equations & Annex A)**](./reports/Memorial_de_calculo_Estrutural_Desbastador_florestal.pdf)
- 📝 [**Calculation Memorial (Word `.docx` with native Office Math)**](./reports/Memorial_de_calculo_Estrutural_Desbastador_florestal.docx)
- 📐 [**Structural Cutaway & FBD — A3 Vector PDF**](./reports/Esquema_estrutural_Desbastador_florestal_70cm.pdf) · [**SVG**](./reports/Esquema_estrutural_Desbastador_florestal_70cm.svg)
- 📓 [**Executed Calculation Notebook (`.ipynb`)**](./projeto_estrutural_desbastador.ipynb) · [**JSON Data Contract**](./projeto_estrutural_desbastador_resultados.json)

---

## Technical References

- **Budynas, R. G. & Nisbett, J. K.** — *Shigley's Mechanical Engineering Design*, 10th ed. (Ch. 5–11, Table A-20).
- **Norton, R. L.** — *Machine Design*, 4th ed.; **Young & Budynas** — *Roark's Formulas*, 7th ed. (Ch. 15); **Rao, S. S.** — *Mechanical Vibrations*, 4th ed.
- **Catalogs & Standards:** SKF *32008 X Datasheet*, ISO 281, ISO 76, ISO 898-1, ISO 21940-11, DIN 6885, AWS D1.1, IIW (Hobbacher).
