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

## Memorial de Cálculo Passo a Passo (Folhas 0 a 10)

> Versão integral e comentada do memorial [`Memorial_de_calculo_Estrutural_Desbastador_florestal.pdf`](./reports/Memorial_de_calculo_Estrutural_Desbastador_florestal.pdf), cujos números são gerados diretamente por [`projeto_estrutural_desbastador.ipynb`](./projeto_estrutural_desbastador.ipynb).

### Folha 0 — Dados de entrada (CAD V4 + Hidráulica + Catálogo SKF)

Todas as cotas provêm dos desenhos de produção CAD V4 (`[CAD]`), acopladas às cargas do Estudo 02 (`[hid.]`), propriedades do *Shigley* Tab. A-20 e datasheet SKF 32008 X (`[cat]`).

| Nome | Símbolo | Valor | Unidade | Origem |
|---|:---:|---:|:---:|:---:|
| Rotação nominal do tambor | $n_{\text{rolo}}$ | 2032,30 | rpm | `[hid.]` |
| Torque contínuo no tambor (175 bar) | $T_{\text{cont}}$ | 36,63 | N·m | `[hid.]` |
| Torque de pico no tambor (195 bar) | $T_{\text{pico}}$ | 41,03 | N·m | `[hid.]` |
| Carga radial da correia (contínuo) | $F_{\text{corr}}$ | 715,20 | N | `[hid.]` |
| Massa rotativa total do tambor | $m_{\text{r}}$ | 56,71 | kg | `[hid.]` |
| Momento de inércia polar do tambor | $J_{\text{r}}$ | 0,607 | kg·m² | `[hid.]` |
| Comprimento do tubo central | $L_{\text{tubo}}$ | 717,00 | mm | `[CAD]` |
| Diâmetro externo do tubo central (8'') | $D_{\text{t}}$ | 203,20 | mm | `[CAD]` |
| Espessura de parede do tubo central | $t_{\text{t}}$ | 3,000 | mm | `[CAD]` |
| Distância entre centros dos cubos | $L_{\text{m}}$ | 835,00 | mm | `[CAD]` |
| Balanço da polia ao cubo esquerdo | $a$ | 80,00 | mm | `[CAD]` |
| Diâmetro da ponta da polia (eixo E) | $d_{\text{p}}$ | 38,10 | mm | `[CAD]` |
| Diâmetro de assento dos rolamentos | $d_{\text{r}}$ | 40,00 | mm | `[CAD]` |
| Diâmetro do colar do eixo (flange) | $d_{\text{c}}$ | 53,98 | mm | `[CAD]` |
| Raio de concordância nos ressaltos | $r$ | 1,500 | mm | `[adotado]` |
| Largura do rasgo de chaveta | $b_{\text{ch}}$ | 7,930 | mm | `[CAD]` |
| Perna do filete de solda do coquinho | $h_{\text{s}}$ | 6,000 | mm | `[adotado]` |
| Limite de resistência AISI 1045 CD | $S_{\text{ut}}$ | 630,00 | MPa | `[cat]` |
| Limite de escoamento AISI 1045 CD | $S_{\text{y}}$ | 530,00 | MPa | `[cat]` |
| Limite de escoamento AISI 1020 HR | $S_{\text{y,20}}$ | 210,00 | MPa | `[cat]` |
| Capacidade dinâmica SKF 32008 X (cons.) | $C$ | 52,80 | kN | `[cat]` |
| Capacidade estática SKF 32008 X | $C_{\text{0}}$ | 71,00 | kN | `[cat]` |
| Grau de balanceamento ISO 21940-11 | $G$ | 16,00 | mm/s | `[req.]` |
| Tempo de parada brusca no impacto | $\Delta t_{\text{imp}}$ | 0,040 | s | `[adotado]` |
| Vida mínima recomendada nos mancais | $L_{\text{10h}}$ | 4000,00 | h | `[req.]` |

---

### Folha 1 — Casos de carga, impacto inercial e reações nos mancais

**Objetivo:** montar o envelope de carregamento real do tambor e calcular as reações nos cubos esquerdo ($R_E$) e direito ($R_D$) e os momentos fletores críticos.

**Passo 1.1 — Força centrífuga de desbalanceamento residual (ISO 21940-11, classe G 16):**
Para um rotor florestal de $m_r = 56{,}71\text{ kg}$ girando a $n_{rolo} = 2.032\text{ rpm}$ ($\omega = 212{,}8\text{ rad/s}$):

$$
U_{per} = \frac{9549\,G\,m_r}{n_{rolo}} = \frac{9549 \times 16 \times 56.71}{2032.3} = 4263 \ \text{g}\cdot\text{mm} \qquad \text{(1.1)}
$$


$$
F_{desb} = U_{per}\times 10^{-6}\,\omega^2 = 4263 \times 10^{-6} \times 212.8^2 = 193 \ \text{N} \qquad \text{(1.2)}
$$


**Passo 1.2 — Impacto inercial em travamento súbito (Caso 3 — cenário governante):**
Enquanto o motor hidráulico entrega $36{,}6\text{ N}\cdot\text{m}$ contínuos ($F_{corte} = 188\text{ N}$), frear toda a energia cinética do tambor ($13{,}76\text{ kJ}$) em $\Delta t_{imp} = 0{,}040\text{ s}$ sobre um único dente ($R_{corte} = 0{,}195\text{ m}$) gera:

$$
T_{imp} = \frac{J_r\,\omega}{\Delta t_{imp}} = \frac{0.6075 \times 212.8}{0.040} = 3232 \ \text{N}\cdot\text{m} \qquad \text{(1.3)}
$$


$$
F_{imp} = \frac{T_{imp}}{R_{corte}} = \frac{3232}{0.195} = 16575 \ \text{N} \quad (16.58 \ \text{kN}) \qquad \text{(1.4)}
$$

*Nota física:* a correia em V patina muito antes de $3.232\text{ N}\cdot\text{m}$, agindo como fusível mecânico para o motor hidráulico; porém o coquinho, o tubo central e os mancais absorvem integralmente o choque.

**Passo 1.3 — Equilíbrio estático e reações nos cubos ($L_m = 835\text{ mm}$, balanço $a = 80\text{ mm}$):**

| Caso de carga | F_corr [N] | F_tambor [N] | R_E [N] | R_D [N] | M_eixo E [N·m] | M_centro [N·m] |
|---|---:|---:|---:|---:|---:|---:|
| Contínuo (175 bar + G 16) | 715 | 937 | 1252 | 537 | 57,2 | 224,2 |
| Pico alívio (195 bar × 1,5) | 801 | 1065 | 1410 | 609 | 64,1 | 254,3 |
| Impacto inercial em 1 dente | 801 | 17324 | 12139 | 6140 | 64,1 | 3332,6 |

![Diagramas de Momento Fletor](./images/02_diagramas_momento_fletor.png)

---

### Folhas 2 e 3 — Eixos esquerdo e direito: fadiga DE-Goodman e rigidez angular

**Objetivo:** verificar a vida infinita à fadiga do eixo esquerdo em aço AISI 1045 trefilado ($S_{ut} = 630\text{ MPa}$, $S_y = 530\text{ MPa}$) nas três seções críticas do desenho CAD e garantir que a inclinação nos rolamentos fique dentro da norma.

**Passo 2.1 — Limite de fadiga corrigido pelos fatores de Marin (Shigley Cap. 6, Tab. 6-2):**
Para eixo usinado/trefilado ($k_a = 4{,}51 \cdot 630^{-0{,}265} = 0{,}818$), tamanho em flexão ($k_b = 1{,}24 \cdot d^{-0{,}107} \approx 0{,}836$ para $d = 40\text{ mm}$), carga combinada ($k_c = 1$), temperatura ambiente ($k_d = 1$) e confiabilidade de $99\%$ ($k_e = 0{,}814$):

$$
S_e' = 0.5\,S_{ut} = 315 \ \text{MPa}, \qquad S_e = k_a\,k_b\,k_c\,k_d\,k_e\,S_e' = 175 \ \text{MPa} \qquad \text{(2.1)}
$$


**Passo 2.2 — Concentradores de tensão em fadiga ($K_f$) e critério DE-Goodman (Shigley Eq. 7-8):**
Em um eixo girante sob carga radial estacionária, a flexão é totalmente alternada ($M_a = M$) e a torção é constante ($T_m = T_{pico} = 41{,}0\text{ N}\cdot\text{m}$). Aplicando a sensibilidade ao entalhe de Neuber ($q$):

$$
K_f = 1 + q\,(K_t - 1), \qquad \sigma_a' = K_f\,\frac{32\,M_a}{\pi\,d^3}, \qquad \sigma_m' = \sqrt{3}\,K_{fs}\,\frac{16\,T_m}{\pi\,d^3} \qquad \text{(2.2)}
$$


$$
\frac{1}{n_f} = \frac{\sigma_a'}{S_e} + \frac{\sigma_m'}{S_{ut}} \qquad \text{(2.3)}
$$


| Seção crítica (Eixo E — AISI 1045 CD) | d [mm] | M_a [N·m] | Kt / Kts | Kf / Kfs | Se [MPa] | σa' [MPa] | σm' [MPa] | n_f | n_y |
|---|---:|---:|:---:|:---:|---:|---:|---:|---:|---:|
| Seção A — Rasgo chaveta (Ø38,10) | 38,10 | 24,0 | 2,14 / 3,00 | 1,76 / 2,45 | 176 | 7,8 | 16,0 | 14,34 | 67,1 |
| Seção B — Rosca M40 / Ø38,10 | 38,10 | 44,1 | 2,70 / 2,20 | 2,22 / 1,92 | 176 | 18,0 | 12,6 | 8,18 | 50,8 |
| Seção C — Ressalto Ø53,98→Ø40,00 | 40,00 | 64,1 | 1,87 / 1,49 | 1,67 / 1,40 | 175 | 17,1 | 7,9 | 9,09 | 45,4 |

**Passo 2.3 — Verificação estática no impacto (Caso 3) e inclinação angular nos mancais (Shigley Tab. 7-2):**
- **Impacto no eixo esquerdo (sem $K_t$ em material dúctil estático):** $M_{imp} = R_E \times 0{,}045 = 546\text{ N}\cdot\text{m}$ → $\sigma' = 87{,}1\text{ MPa}$ → $n_{y,imp} = 6{,}08 \ge 1{,}5$.
- **Eixo direito (flexão pura, sem torque da polia):** $n_{f,D} = 24{,}01$.
- **Inclinação nos rolamentos cônicos:** somando a rotação elástica do tubo central e do balanço da polia, obtém-se $\theta_E = 0{,}109\text{ mrad}$ e $\theta_D = 0{,}021\text{ mrad}$, ambos **11× abaixo do limite de $1{,}20\text{ mrad}$**.
- *Atenção de detalhamento:* cotar raio de concordância mínimo $r \ge 1{,}5\text{ mm}$ nos ressaltos $\varnothing 53{,}98 \to 40{,}00 \to 38{,}10\text{ mm}$ (ausente no desenho V4).

---

### Folha 4 — Rolamentos cônicos SKF 32008 X (ISO 281 / ISO 76)

**Objetivo:** calcular a vida nominal $L_{10h}$, a segurança estática sob impacto $s_0$ e a dilatação térmica diferencial entre os dois cubos.

**Passo 4.1 — Carga equivalente e vida $L_{10h}$ (rolos, expoente $p = 10/3$):**
Cada cubo possui 2 rolamentos SKF 32008 X em arranjo "O". Atribuindo conservadoramente $65\%$ de $R_E$ ao rolamento crítico ($F_{r,E} = 814\text{ N}$), empuxo axial de $20\%$ ($F_a/F_r = 0{,}20 < e = 0{,}37 \Rightarrow P = F_r$) e fator de impacto florestal $f_d = 1{,}8$:

$$
P = f_d\,F_{r,E} = 1.8 \times 0.814 = 1.47 \ \text{kN} \qquad \text{(4.1)}
$$


$$
L_{10h} = \frac{10^6}{60\,n_{rolo}}\left(\frac{C}{P}\right)^{10/3} = \frac{10^6}{60 \times 2032.3}\left(\frac{52.8}{1.47}\right)^{10/3} = 1.27 \times 10^6 \ \text{h} \qquad \text{(4.2)}
$$

Com a classificação atual *SKF Explorer* ($C = 64{,}7\text{ kN}$), a vida nominal sobe para $2{,}50 \times 10^6\text{ h}$ (e a rotação de $2.032\text{ rpm}$ fica bem abaixo da rotação de referência de $7.500\text{ rpm}$).

**Passo 4.2 — Segurança estática no impacto ($s_0$) e dilatação térmica axial ($\Delta L$):**

$$
s_0 = \frac{C_0}{P_0} = \frac{71.0}{7.89} = 9.00 \ge 2.0 \qquad \text{(4.3)}
$$


$$
\Delta L = \alpha\,L_{tubo}\,\Delta T = 11.7 \times 10^{-6} \times 717 \times 40 = 0.34 \ \text{mm} \qquad \text{(4.4)}
$$

**Alerta construtivo:** com 4 rolamentos cônicos ao todo, travar axialmente os dois cubos cria um sistema hiperestático que gera pré-carga parasita sob aquecimento. **O cubo esquerdo deve ser fixo e o cubo direito flutuante** (folga axial $\ge \pm 1{,}0\text{ mm}$).

---

### Folha 5 — Tambor tubular Ø203,2 × 3,0 mm: tensões e flambagem local

**Objetivo:** verificar o tubo estrutural central em aço AISI 1020 ($S_y = 210\text{ MPa}$, $D/t = 67{,}7$), desprezando conservadoramente o reforço dos 14 anéis externos.

**Passo 5.1 — Flexo-torção sob impacto (Caso 3: $M = 3.333\text{ N}\cdot\text{m}$, $T = 3.232\text{ N}\cdot\text{m}$, $W = 91.615\text{ mm}^3$, $W_t = 183.231\text{ mm}^3$):**

$$
\sigma = \frac{M}{W} = 36.4 \ \text{MPa}, \qquad \tau = \frac{T}{W_t} = 17.6 \ \text{MPa} \qquad \text{(5.1)}
$$


$$
\sigma' = \sqrt{\sigma^2 + 3\,\tau^2} = \sqrt{36.4^2 + 3 \times 17.6^2} = 46.8 \ \text{MPa} \implies n_y = \frac{210}{46.8} = 4.49 \qquad \text{(5.2)}
$$


**Passo 5.2 — Flambagem local de casca cilíndrica sob torção (Roark Cap. 15, Tab. 15.2):**
Com raio médio $r_m = 100{,}1\text{ mm}$, parede $t = 3{,}0\text{ mm}$ e comprimento $L = 717\text{ mm}$:

$$
\tau_{cr} = \frac{0.747\,E}{(1 - \nu^2)^{3/4}\,(r_m/t)^{5/4}\,\sqrt{L/r_m}} = 785 \ \text{MPa} \implies n_{flamb} = \frac{785}{17.6} = 44.5 \qquad \text{(5.3)}
$$

A tensão centrífuga circunferencial na borda dos anéis ($\varnothing 257{,}2\text{ mm}$) é de apenas $\sigma_\theta = \rho v^2 = 5{,}9\text{ MPa}$.

---

### Folha 6 — Soldas críticas: coquinho/dente e eixo–flange (AWS D1.1 e IIW)

**Objetivo:** verificar o ponto estrutural mais solicitado no impacto — o cordão perimetral que fixa cada coquinho ($50 \times 50\text{ mm}$) sobre o tubo — e a solda circular do eixo ($\varnothing 53{,}98\text{ mm}$) no flange.

**Passo 6.1 — Solda do coquinho no impacto ($h = 6\text{ mm}$ contínuo, ER70S-6, $\tau_{adm} = 0{,}30\,F_{EXX} = 145\text{ MPa}$):**
Garganta $a = 0{,}707 \times 6 = 4{,}24\text{ mm}$, comprimento $L_w = 4 \times 50 = 200\text{ mm}$, área $A_w = 849\text{ mm}^2$ e momento de inércia da garganta $I_w = a \cdot (2b^3/3) = 353.550\text{ mm}^4$ (*Shigley* Tab. 9-2). Com $F_{imp} = 16{,}58\text{ kN}$ atuando com braço de $70\text{ mm}$ ($M = 1.160\text{ N}\cdot\text{m}$):

$$
\tau_{dir} = \frac{F_{imp}}{A_w} = 19.5 \ \text{MPa}, \qquad \tau_{flex} = \frac{M\,(b/2)}{I_w} = 82.0 \ \text{MPa} \qquad \text{(6.1)}
$$


$$
\tau = \sqrt{\tau_{dir}^2 + \tau_{flex}^2} = \sqrt{19.5^2 + 82.0^2} = 84.3 \ \text{MPa} \le 145 \ \text{MPa} \implies n_{AWS} = 1.71 \qquad \text{(6.2)}
$$


**Passo 6.2 — Fadiga da solda do coquinho (IIW classe FAT 36 na raiz a $10^7$ ciclos):**

$$
\Delta\tau_{adm} = \text{FAT}_{36}\left(\frac{2 \times 10^6}{10^7}\right)^{1/3} = 21.1 \ \text{MPa} \qquad \text{(6.3)}
$$

Sob o corte cíclico contínuo ($2\times F_{corte} = 376\text{ N}$), a variação nominal é $\Delta\tau = 1{,}91\text{ MPa} \ll 21{,}1\text{ MPa}$ ($n_{IIW} = 11{,}0$).

**Passo 6.3 — Solda circular eixo–flange ($\varnothing 53{,}98\text{ mm}$, filete $h = 6\text{ mm}$, 1 lado conservador):**
Recebe o momento de impacto $M_{imp} = 546\text{ N}\cdot\text{m}$, o cortante $R_E = 12{,}14\text{ kN}$ e o torque máximo antes do escorregamento da correia ($3\,T_{pico} = 123\text{ N}\cdot\text{m}$), resultando em $\tau_{fl} = 59{,}0\text{ MPa} \le 145\text{ MPa}$ ($n_{AWS} = 2{,}46$).

---

### Folha 7 — Chaveta, uniões parafusadas e pino de conexão Ø30 mm

**Objetivo:** verificar todos os elementos de fixação desmontáveis e especificação de torque de aperto controlado.

**Passo 7.1 — Chaveta da polia movida ($7{,}93 \times 7{,}93 \times 50\text{ mm}$, AISI 1045, DIN 6885):**
Força tangencial no pico hidráulico: $F_{ch} = 2000 \times 41{,}03 / 38{,}10 = 2.154\text{ N}$:

$$
\tau = \frac{F_{ch}}{b\,L} = 5.43 \ \text{MPa} \ (n_{cis} = 56.3), \qquad p_{esm} = \frac{2\,F_{ch}}{h\,L} = 10.87 \ \text{MPa} \ (n_{esm} = 13.8) \qquad \text{(7.1)}
$$


**Passo 7.2 — Parafusos dos flanges ($8\times\text{M12}$ cl. 8.8) e dos cubos ($7\times\text{M16}$ cl. 8.8, ISO 898-1):**

$$
F_i = 0.75\,A_t\,S_p, \qquad T_{aperto} = K\,F_i\,d, \qquad T_{atrito} = n_p\,\mu\,F_i\,R_{pcf} \qquad \text{(7.2)}
$$

- **Flanges ($8\times\text{M12}$ cl. 8.8, $A_t = 84{,}3\text{ mm}^2$, $S_p = 580\text{ MPa}$):** $F_i = 36{,}7\text{ kN}$, torque de aperto $88\text{ N}\cdot\text{m}$, capacidade por atrito $T_{atrito} = 4.107\text{ N}\cdot\text{m}$ ($n = 100{,}1$ no pico e $1{,}27$ sem escorregar nem no impacto!).
- **Cubos ($7\times\text{M16}$ cl. 8.8, $A_t = 157\text{ mm}^2$):** $F_i = 68{,}3\text{ kN}$, torque de aperto $219\text{ N}\cdot\text{m}$, cisalhamento no impacto $11{,}0\text{ MPa}$ ($n = 33{,}4$).
- **Pino de conexão $\varnothing 30\text{ mm}$ (AISI 1020, impacto $3g$ do cabeçote de $180\text{ kg}$):** cisalhamento duplo $\tau = 1{,}87\text{ MPa}$ ($n = 64{,}7$), pressão na bucha $2{,}94\text{ MPa}$.

---

### Folha 8 — Dinâmica rotacional: 1ª velocidade crítica e balanceamento (Rao / Shigley §7-6)

**Objetivo:** garantir operação subcrítica livre de ressonância ($n_{cr} \ge 2\,n_{rolo}$) considerando em série as flexibilidades do tubo central, das pontas de eixo $\varnothing 40\text{ mm}$ e dos mancais SKF 32008 X.

**Passo 8.1 — Flecha estática equivalente total sob peso próprio ($W_r = 556\text{ N}$):**
- Tubo central ($L = 717\text{ mm}$): $\delta_{tubo} = 5 W_r L^3 / (384 E I_{tubo}) = 0{,}0008\text{ mm}$.
- Pontas de eixo $\varnothing 40\text{ mm}$ ($L_p = 59\text{ mm}$): $\delta_{pont} = (W_r/2) L_p^3 / (3 E I_{40}) = 0{,}0013\text{ mm}$.
- Rigidez radial dos mancais ($k_{rol} \approx 1{,}5 \times 10^5\text{ N/mm}$): $\delta_{rol} = (W_r/2) / k_{rol} = 0{,}0019\text{ mm}$.
- **Total:** $\delta_{tot} = 0{,}0039\text{ mm}$.

**Passo 8.2 — 1ª velocidade crítica (Rayleigh e limite inferior de Dunkerley):**

$$
\omega_{Ray} = \sqrt{\frac{g}{\delta_{tot}}} = \sqrt{\frac{9806.65}{0.0039}} = 1576 \ \text{rad/s} \implies n_{cr} = 15048 \ \text{rpm} \qquad \text{(8.1)}
$$


$$
\frac{1}{\omega_{Dunk}^2} = \frac{1}{\omega_{tubo}^2} + \frac{1}{\omega_{pont}^2} + \frac{1}{\omega_{rol}^2} \implies n_{cr,Dunk} = 15048 \ \text{rpm} \quad (7.4 \times n_{rolo}) \qquad \text{(8.2)}
$$

Com $f_{cr} = 250{,}8\text{ Hz}$, o rotor opera em regime fortemente subcrítico, muito acima de $1\times$ ($33{,}9\text{ Hz}$), $2\times$ ($67{,}7\text{ Hz}$) e do motor térmico ($56{,}7\text{ Hz}$).

![Mapa de Frequências e 1ª Velocidade Crítica](./images/03_mapa_frequencias_critica.png)

---

### Folha 9 — Sensibilidade paramétrica (raio do ressalto, balanceamento e choque)

Mostra o ganho direto em fadiga ao especificar $r \ge 1{,}5\text{ mm}$ nos ressaltos do eixo e o limite de severidade de impacto ($\Delta t \ge 25\text{ ms}$) para a solda do coquinho de $h = 6\text{ mm}$:

![Sensibilidade do Eixo e da Solda do Coquinho](./images/04_sensibilidade_eixo_solda.png)

---

### Folha 10 — Verificações e conferência do modelo (**31/31 OK**)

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
