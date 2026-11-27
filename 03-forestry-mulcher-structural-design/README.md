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

## Memorial de Cálculo Completo (Folhas 0 a 10)

> Versão em texto integral do documento [`Memorial_de_calculo_Estrutural_Desbastador_florestal.pdf`](./reports/Memorial_de_calculo_Estrutural_Desbastador_florestal.pdf) gerado automaticamente por [`projeto_estrutural_desbastador.ipynb`](./projeto_estrutural_desbastador.ipynb).

### Folha 0 — Dados de entrada (CAD V4 + Hidráulica + Catálogo SKF)

| Nome | Símbolo | Valor | Unidade | Origem |
|---|:---:|---:|:---:|:---:|
| Rotação nominal do tambor | $n_{\mathrm{rolo}}$ | 2032,30 | rpm | `[hid.]` |
| Torque contínuo no tambor (175 bar) | $T_{\mathrm{cont}}$ | 36,63 | N·m | `[hid.]` |
| Torque de pico no tambor (195 bar) | $T_{\mathrm{pico}}$ | 41,03 | N·m | `[hid.]` |
| Carga radial da correia (contínuo) | $F_{\mathrm{corr}}$ | 715,20 | N | `[hid.]` |
| Massa rotativa total do tambor | $m_{\mathrm{r}}$ | 56,71 | kg | `[hid.]` |
| Momento de inércia polar do tambor | $J_{\mathrm{r}}$ | 0,607 | kg·m² | `[hid.]` |
| Comprimento do tubo central | $L_{\mathrm{tubo}}$ | 717,00 | mm | `[CAD]` |
| Diâmetro externo do tubo central (8'') | $D_{\mathrm{t}}$ | 203,20 | mm | `[CAD]` |
| Espessura de parede do tubo central | $t_{\mathrm{t}}$ | 3,000 | mm | `[CAD]` |
| Distância entre centros dos cubos | $L_{\mathrm{m}}$ | 835,00 | mm | `[CAD]` |
| Balanço da polia ao cubo esquerdo | $a$ | 80,00 | mm | `[CAD]` |
| Diâmetro da ponta da polia (eixo E) | $d_{\mathrm{p}}$ | 38,10 | mm | `[CAD]` |
| Diâmetro de assento dos rolamentos | $d_{\mathrm{r}}$ | 40,00 | mm | `[CAD]` |
| Diâmetro do colar do eixo (flange) | $d_{\mathrm{c}}$ | 53,98 | mm | `[CAD]` |
| Raio de concordância nos ressaltos | $r$ | 1,500 | mm | `[adotado]` |
| Largura do rasgo de chaveta | $b_{\mathrm{ch}}$ | 7,930 | mm | `[CAD]` |
| Perna do filete de solda do coquinho | $h_{\mathrm{s}}$ | 6,000 | mm | `[adotado]` |
| Limite de resistência AISI 1045 CD | $S_{\mathrm{ut}}$ | 630,00 | MPa | `[cat]` |
| Limite de escoamento AISI 1045 CD | $S_{\mathrm{y}}$ | 530,00 | MPa | `[cat]` |
| Limite de escoamento AISI 1020 HR | $S_{\mathrm{y,20}}$ | 210,00 | MPa | `[cat]` |
| Capacidade dinâmica SKF 32008 X (cons.) | $C$ | 52,80 | kN | `[cat]` |
| Capacidade estática SKF 32008 X | $C_{\mathrm{0}}$ | 71,00 | kN | `[cat]` |
| Grau de balanceamento ISO 21940-11 | $G$ | 16,00 | mm/s | `[req.]` |
| Tempo de parada brusca no impacto | $\Delta t_{\mathrm{imp}}$ | 0,040 | s | `[adotado]` |
| Vida mínima recomendada nos mancais | $L_{\mathrm{10h}}$ | 4000,00 | h | `[req.]` |

### Folha 1 — Casos de carga, impacto inercial e reações nos mancais

$$U_{per} = \frac{9549\,G\,m_r}{n_{rolo}}, \qquad F_{desb} = U_{per}\cdot 10^{-6}\,\omega^2 \tag{1.1}$$

$$T_{imp} = \frac{J_r\,\omega}{\Delta t_{imp}}, \qquad F_{imp} = \frac{T_{imp}}{R_{corte}} \tag{1.2}$$

| Caso de carga | F_corr [N] | F_tambor [N] | R_E [N] | R_D [N] | M_eixo E [N·m] | M_centro [N·m] |
|---|---:|---:|---:|---:|---:|---:|
| Contínuo (175 bar + G 16) | 715 | 937 | 1252 | 537 | 57,2 | 224,2 |
| Pico alívio (195 bar × 1,5) | 801 | 1065 | 1410 | 609 | 64,1 | 254,3 |
| Impacto inercial em 1 dente | 801 | 17324 | 12139 | 6140 | 64,1 | 3332,6 |

![Diagramas de Momento Fletor](./images/02_diagramas_momento_fletor.png)

### Folhas 2 e 3 — Eixos esquerdo e direito (DE-Goodman, Marin e rigidez angular)

$$S_e = k_a\,k_b\,k_c\,k_d\,k_e\,(0{,}5\,S_{ut}), \qquad K_f = 1 + q(K_t - 1) \tag{2.1}$$

$$\frac{1}{n_f} = \frac{\sigma_a'}{S_e} + \frac{\sigma_m'}{S_{ut}}, \qquad \sigma_a' = K_f\frac{32\,M_a}{\pi\,d^3}, \qquad \sigma_m' = \sqrt{3}\,K_{fs}\frac{16\,T_m}{\pi\,d^3} \tag{2.2}$$

| Seção crítica (Eixo E — AISI 1045 CD) | d [mm] | M_a [N·m] | Kt / Kts | Kf / Kfs | Se [MPa] | σa' [MPa] | σm' [MPa] | n_f | n_y |
|---|---:|---:|:---:|:---:|---:|---:|---:|---:|---:|
| Seção A — Rasgo chaveta (Ø38,10) | 38,10 | 24,0 | 2,14 / 3,00 | 1,76 / 2,45 | 176 | 7,8 | 16,0 | 14,34 | 67,1 |
| Seção B — Rosca M40 / Ø38,10 | 38,10 | 44,1 | 2,70 / 2,20 | 2,22 / 1,92 | 176 | 18,0 | 12,6 | 8,18 | 50,8 |
| Seção C — Ressalto Ø53,98→Ø40,00 | 40,00 | 64,1 | 1,87 / 1,49 | 1,67 / 1,40 | 175 | 17,1 | 7,9 | 9,09 | 45,4 |

- **Impacto no eixo esquerdo (Caso 3, sem K_t em material dúctil):** `σ' = 87,1 MPa` → `n_y,imp = 6,08`.
- **Eixo direito (flexão pura):** `n_f = 24,01` · **Inclinação angular nos mancais SKF 32008 X:** `θ_E = 0,109 mrad` e `θ_D = 0,021 mrad` (`≪ 1,20 mrad`, Shigley Tab. 7-2).

### Folha 4 — Rolamentos cônicos SKF 32008 X (ISO 281 / ISO 76)

$$L_{10h} = \frac{10^6}{60\,n_{rolo}}\left(\frac{C}{P}\right)^{10/3}, \qquad s_0 = \frac{C_0}{P_0}, \qquad \Delta L = \alpha\,L_{tubo}\,\Delta T \tag{4.1–4.2}$$

- **Cubo esquerdo (2× SKF 32008 X em O, 65 % de R_E no rolamento crítico, f_d = 1,8):** `P = 1,47 kN` → `L_10h = 1.267.757 h` (`C = 52,8 kN` conservador) ou `2.496.150 h` (`C = 64,7 kN` SKF Explorer).
- **Segurança estática no impacto (Caso 3):** `P_0 = 7,89 kN` → `s_0 = 9,00 ≥ 2,0`.
- **Dilatação térmica diferencial do tubo (`717 mm`, `ΔT = 40 °C`):** `ΔL = 0,34 mm` → **cubo esquerdo fixo / cubo direito flutuante**.

### Folha 5 — Tambor tubular Ø203,2 × 3,0 mm (tensões e flambagem local)

$$\sigma' = \sqrt{\left(\frac{M}{W}\right)^2 + 3\left(\frac{T}{W_t}\right)^2}, \qquad \tau_{cr} = \frac{0{,}747\,E}{(1-\nu^2)^{3/4}(r_m/t)^{5/4}\sqrt{L/r_m}} \tag{5.1–5.2}$$

- **Propriedades (`D/t = 67,7`, `W = 91.615 mm³`):** contínuo `σ' = 2,5 MPa`; **impacto (Caso 3)** `σ = 36,4 MPa`, `τ = 17,6 MPa`, `σ' = 46,8 MPa` → **`n_y = 4,49`** (AISI 1020); flambagem local sob torção `τ_cr = 785 MPa` → **`n_flamb = 44,5`**; tensão centrífuga nos anéis `5,9 MPa`.

### Folha 6 — Soldas críticas: coquinho e eixo–flange (AWS D1.1 e IIW FAT 36)

$$a = 0{,}707\,h, \qquad \tau = \sqrt{\left(\frac{F}{a\,L_w}\right)^2 + \left(\frac{M\,(b/2)}{a\,I_u}\right)^2}, \qquad \Delta\tau_{adm} = \mathrm{FAT}\left(\frac{2\cdot 10^6}{N}\right)^{1/3} \tag{6.1–6.2}$$

- **Solda do coquinho (50 × 50 mm, filete contínuo `h = 6 mm`, ER70S-6):** `a = 4,24 mm`, `A_w = 849 mm²` → no impacto `τ = 84,3 MPa ≤ 145 MPa` (**`n_AWS = 1,71`**, elo mais solicitado no choque); em fadiga contínua `Δτ = 1,9 MPa ≤ 21,1 MPa` (**IIW FAT 36 @ 10⁷ ciclos**, `n_IIW = 11,0`).
- **Solda eixo–flange (`Ø53,98 mm`, filete `h = 6 mm`):** `τ_fl = 59,0 MPa ≤ 145 MPa` (**`n_AWS = 2,46`**).

### Folha 7 — Chaveta (DIN 6885), parafusos (ISO 898-1) e pino Ø30 mm

- **Chaveta `7,93 × 7,93 × 50 mm` (AISI 1045):** `τ = 5,4 MPa` (`n_cis = 56,3`) · `p_esm = 10,9 MPa` (`n_esm = 13,8`).
- **Flanges (`8× M12 cl. 8.8`, `T_aperto = 88 N·m`):** pré-carga `36,7 kN/paraf.` → torque por atrito `4.107 N·m` (`n_atrito = 100,1` no pico; `1,27` até no impacto!).
- **Cubos (`7× M16 cl. 8.8`, `T_aperto = 219 N·m`):** cisalhamento no impacto `11,0 MPa` (`n = 33,4`).
- **Pino de conexão `Ø30 mm` (AISI 1020, 3g):** cisalhamento duplo `1,87 MPa` (`n = 64,7`), pressão na bucha `2,94 MPa`.

### Folha 8 — Dinâmica rotacional: velocidade crítica e balanceamento ISO 21940-11

$$\omega_{Ray} = \sqrt{\frac{g}{\delta_{tot}}}, \qquad \frac{1}{\omega_{Dunk}^2} = \frac{1}{\omega_{tubo}^2} + \frac{1}{\omega_{pont}^2} + \frac{1}{\omega_{rol}^2} \tag{8.1}$$

- **Flecha estática equivalente:** `δ_tot = 0,0039 mm` (`0,0008` tubo + `0,0013` pontas + `0,0019` mancais) → **1ª velocidade crítica `n_cr = 15.048 rpm` (`7,4× n_rolo`)**, operando em regime subcrítico amplamente afastado de ressonância.
- **Balanceamento especificado:** **ISO 21940-11 G 16** (`U_per ≤ 4.263 g·mm` → `F_desb = 193 N`).

![Mapa de Frequências e 1ª Velocidade Crítica](./images/03_mapa_frequencias_critica.png)

### Folha 9 — Sensibilidade paramétrica (raio do eixo, balanceamento e severidade do choque)

![Sensibilidade do Eixo e da Solda do Coquinho](./images/04_sensibilidade_eixo_solda.png)

### Folha 10 — Verificações e conferência do modelo (31/31 OK)

| Verificação estrutural (CHK_DET) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Eixo esquerdo — fadiga DE-Goodman (mín. A/B/C) | 8,18 | ≥ 1,5 | – | **OK** |
| Eixo esquerdo — escoamento sob impacto (Caso 3) | 6,08 | ≥ 1,5 | – | **OK** |
| Eixo direito — fadiga DE-Goodman | 24,01 | ≥ 1,5 | – | **OK** |
| Inclinação angular no mancal esquerdo (SKF 32008 X) | 0,109 | ≤ 1,20 | mrad | **OK** |
| Vida L_10h rolamentos cubo E (C = 52,8 kN cons.) | 1267757,0 | ≥ 4000 | h | **OK** |
| Segurança estática rolamento no impacto (s_0) | 9,0 | ≥ 2,0 | – | **OK** |
| Rotação operacional vs. referência SKF 32008 X | 2032,0 | ≤ 7500 | rpm | **OK** |
| Tubo central Ø203,2×3 — escoamento no impacto | 4,49 | ≥ 1,5 | – | **OK** |
| Tubo central — flambagem local sob torção (impacto) | 44,5 | ≥ 2,5 | – | **OK** |
| Solda coquinho (h = 6 mm) — estática no impacto (AWS) | 84,3 | ≤ 145 | MPa | **OK** |
| Solda coquinho — fadiga IIW (FAT 36, 10^7 ciclos) | 1,9 | ≤ 21,1 | MPa | **OK** |
| Solda eixo–flange Ø53,98 — estática no impacto (AWS) | 60,9 | ≤ 145 | MPa | **OK** |
| Chaveta 7,93×7,93×50 — cisalhamento e esmagamento | 13,8 | ≥ 2,0 | – | **OK** |
| Flanges 8× M12 cl. 8.8 — atrito sem escorregar (pico) | 100,1 | ≥ 2,0 | – | **OK** |
| Cubos 7× M16 cl. 8.8 — cisalhamento no impacto | 33,4 | ≥ 2,0 | – | **OK** |
| Pino conexão Ø30 mm — cisalhamento duplo (3g) | 64,7 | ≥ 2,0 | – | **OK** |
| Velocidade crítica (Dunkerley) ≥ 2× n_rolo | 7,4 | ≥ 2,0 | × | **OK** |

| Conferência independente (CONF) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Equilíbrio estático ΣF = 0 (continuo) | 0,0 | < 1e-4 | N | **OK** |
| Equilíbrio estático ΣF = 0 (pico) | 0,0 | < 1e-4 | N | **OK** |
| Equilíbrio estático ΣF = 0 (impacto) | 0,0 | < 1e-4 | N | **OK** |
| Energia no impacto (T_imp·Δθ × E_k) | 0,0026 | < 0,05 | kJ | **OK** |
| Teorema de Dunkerley (n_cr,Dunk ≤ n_cr,Ray) | 1,0 | ≤ 1,000 | – | **OK** |
| Simetria axial do tubo (J_p = 2·I) | 0,0 | < 1e-9 | – | **OK** |

### Pendências e ações recomendadas

- Atualizar os desenhos de torneamento dos eixos esquerdo e direito incluindo raio de concordância r = 1,5 a 2,0 mm (compatível com o chanfro do SKF 32008 X) e tolerância k6 no assento Ø40 mm.
- Revisar a tampa/calço do cubo direito para permitir deslocamento axial livre (lado flutuante) de pelo menos ±1,0 mm, evitando pré-carga térmica excessiva nos 4 rolamentos cônicos.
- Emitir especificação de soldagem (WPS) para filete contínuo h = 6 mm (ER70S-6, sem mordedura no pé da solda) nos 13 coquinhos e na ligação eixo–flange Ø53,98 mm.
- Executar balanceamento dinâmico do tambor montado com dentes na classe ISO 21940-11 G 16 (desbalanceamento residual ≤ 4.260 g·mm) antes do comissionamento a 2.032 rpm.
- Confirmar torque de aperto controlado (torquímetro + trava química) nos 8× M12 cl. 8.8 dos flanges (85 N·m) e 7× M16 cl. 8.8 dos cubos (210 N·m).

---

## Technical References

- **Budynas, R. G. & Nisbett, J. K.** — *Shigley's Mechanical Engineering Design*, 10th ed. (Ch. 5–11, Table A-20).
- **Norton, R. L.** — *Machine Design*, 4th ed.; **Young & Budynas** — *Roark's Formulas*, 7th ed. (Ch. 15); **Rao, S. S.** — *Mechanical Vibrations*, 4th ed.
- **Catalogs & Standards:** SKF *32008 X Datasheet*, ISO 281, ISO 76, ISO 898-1, ISO 21940-11, DIN 6885, AWS D1.1, IIW (Hobbacher).
