# Case Study 02 — 70 cm Forestry Mulcher: Complete Mobile Hydraulic System Design

> **Tools:** Python (`Jupyter`, `matplotlib`, `python-docx` OMML, `openpyxl`) · Vector ISO 1219-1 Schematic Generator
> **Methods:** Mobile Hydraulics (*Vacca & Franzoni*, *Bosch Rexroth Vol. 3*, *Fialho*) · Darcy-Weisbach Pipe Sizing · Inertial Anti-Cavitation Protection · Steady-State Thermal Balance · ISO 4406 Contamination Control

---

## Executive Summary

Complete hydraulic design and component specification for a **70 cm horizontal-drum forestry mulcher** (`13` fixed teeth, `Ø390 mm` cutting diameter, rotating mass `56.7 kg`, polar inertia `J = 0.607 kg·m²`), sized around a **23 HP** industrial power unit (`35.35 L/min @ 175 bar` continuous) and built as a fully reproducible single-source-of-truth study:

- **Critical Architecture Upgrade:** Replaced the legacy low-speed orbital motor (`OMS 80` with `2:1` step-up pulleys `Ø160 → Ø80 mm`, delivering only `808 rpm / 16.5 m/s` and violating V-belt minimum pulley diameter) with a **14 cm³/rev high-speed gear motor** (external case drain `L`) driving **reduction pulleys `Ø140 → Ø160 mm` (`i = 1.143`)**. This raises drum speed to **`2,032 rpm` (`41.5 m/s` tip speed)** — squarely in the `35–45 m/s` forestry cutting window — and increases rotational kinetic energy by **> 6× (`13.76 kJ`)**.
- **Inertial Protection Circuit:** Incorporates a proportional `4/3` motor-center directional valve (*Danfoss PVG 32*, 4 s soft-start ramp), a dedicated motor-mounted manifold with **anti-cavitation freewheel check (`B → A`, 0.5 bar)** and **cross-port shock relief (`A → B`, 205 bar)**, plus a dedicated **3/8" case drain line (`L`)** routed directly to tank (`0.19 bar` backpressure `≪ 2.0 bar` seal limit).
- **Hydraulics & Thermal Balance:** Hose velocities and Darcy-Weisbach pressure drops verified across all 4 lines (`ISO VG 46` at `55 °C`, `Δp_motor = 166.5 bar`). Under continuous heavy cutting (`4.06 kW` heat load), an air-oil cooler rated **≥ 4.60 kW (`0.184 kW/K` @ `ΔT = 25 K`, `1.25×` forestry dust margin)** maintains oil equilibrium at **`54.3 °C`** in `35 °C` ambient air, paired with a **65 L useful tank** (`75 L` total) and **10 µm absolute return filtration (`β₁₀(c) ≥ 200`, ISO 4406 `≤ 18/16/13`)**.

### Key System Metrics

| Parameter | Specified Value | Engineering Target / Check |
|---|---:|---|
| **Power Unit** | `23 HP` (`14.58 kW` cont.) · `11.3 cc` pump @ `3,400 rpm` | `35.35 L/min` (`14.7%` continuous engine reserve @ `175 bar`) |
| **Cutting Drum** | `2,032 rpm` · `v_tip = 41.5 m/s` · `E_k = 13.76 kJ` | Target `35–45 m/s` — **OK** |
| **Belt Drive & Motor Side Load** | `Ø140 → Ø160 mm` (`2× BX` / `3× 3VX`) · `F_r = 715 N` | `Ø140 ≥ 125 mm` norm; outboard bearing specified |
| **Pressure Ladder** | `175 bar` cont. / `195 bar` relief / `205 bar` shock | Below `250 bar` motor peak — **OK** |
| **Thermal Management** | `Φ = 4.06 kW` · Cooler `≥ 0.184 kW/K` · Tank `65 L` | `T_eq = 54.3 °C ≤ 60 °C` @ `T_amb = 35 °C` — **OK** |
| **Automated Verification (Sheet 10)** | **13/13** design + **7/7** physics + **11/11** JSON checks | Energy balance (`< 1e-4 kW`), Hagen-Poiseuille, work-energy — **31/31 OK** |

---

## ISO 1219-1 Hydraulic Schematic (A3 Vector Drawing)

![ISO 1219-1 Hydraulic Schematic](./images/Esquema_hidraulico_ISO1219_Desbastador_70cm.png)

### Deliverables & Reproducible Files

- 📄 [**Calculation Memorial (PDF, 30 pages — Calculation Sheets 0–10, OMML Equations & Annex A BOM)**](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf)
- 📝 [**Calculation Memorial (Word `.docx` with native Office Math)**](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.docx)
- 📐 [**ISO 1219-1 Schematic — A3 Vector PDF**](./reports/Esquema_hidraulico_Desbastador_florestal_70cm.pdf) · [**SVG**](./reports/Esquema_hidraulico_Desbastador_florestal_70cm.svg)
- 📊 [**Commercial Component List & Specifications (Excel `.xlsx`, 6 tabs)**](./reports/Lista_de_componentes_Projeto_hidraulico_Desbastador_florestal.xlsx)
- 📓 [**Executed Calculation Notebook (`.ipynb`)**](./projeto_hidraulico_desbastador.ipynb) · [**JSON Data Contract**](./projeto_hidraulico_desbastador_resultados.json)

---

## Technical References

- **Vacca, A. & Franzoni, G.** — *Hydraulic Fluid Power: Fundamentals, Applications, and Circuit Design* (Wiley, 2021).
- **Bosch Rexroth** — *The Hydraulic Trainer, Vol. 3: Planning and Design of Hydraulic Power Systems*.
- **Fialho, A. B.** — *Automação Hidráulica*, 6ª ed.; **Fox, McDonald & Pritchard** — *Fluid Mechanics*, 8th ed.; **Shigley** — *Mechanical Engineering Design*, 10th ed. (Ch. 17).
- **Standards:** ISO 1219-1 (Fluid power symbols), ISO 4406 (Fluid cleanliness), DIN 51524-3 (HVLP hydraulic oils).
