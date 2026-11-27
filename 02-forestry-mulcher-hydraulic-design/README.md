# Case Study 02 — 70 cm Forestry Mulcher: Complete Mobile Hydraulic System Design

> **Tools:** Python (`Jupyter`, `matplotlib`, `python-docx` OMML, `openpyxl`) · Vector ISO 1219-1 Schematic Generator
> **Methods:** Mobile Hydraulics (*Vacca & Franzoni*, *Bosch Rexroth Vol. 3*, *Fialho*) · Darcy-Weisbach Pipe Sizing · Inertial Anti-Cavitation Protection · Steady-State Thermal Balance · ISO 4406 Contamination Control

---

## Executive Summary

Complete hydraulic design and component specification for a **70 cm horizontal-drum forestry mulcher** (`13` fixed teeth, `Ø390 mm` cutting diameter, rotating mass `56.7 kg`, polar inertia `J = 0.607 kg·m²`), sized around a **24.0 HP B&S** industrial power unit (`35.35 L/min @ 170 bar` continuous) and built as a fully reproducible single-source-of-truth study:

- **Critical Architecture Upgrade:** Replaced the legacy low-speed orbital motor (`OMS 80` with `2:1` step-up pulleys `Ø160 → Ø80 mm`, delivering only `808 rpm / 16.5 m/s` and violating V-belt minimum pulley diameter) with a **14 cm³/rev high-speed gear motor** (external case drain `L`) driving **reduction pulleys `Ø140 → Ø160 mm` (`i = 1.143`)**. This raises drum speed to **`1,935 rpm` (`39.5 m/s` tip speed)** — squarely in the `35–45 m/s` forestry cutting window — and increases rotational kinetic energy by **> 6× (`12.47 kJ`)**.
- **Inertial Protection Circuit:** Incorporates a proportional `4/3` motor-center directional valve (*Danfoss PVG 32*, 5.0 s soft-start ramp), a dedicated motor-mounted manifold with **anti-cavitation freewheel check (`B → A`, 0.07 bar (Sun CXFA-XBN))** and **cross-port shock relief (`A → B`, 215 bar)**, plus a dedicated **3/8" case drain line (`L`)** routed directly to tank (`0.18 bar` backpressure `≪ 2.0 bar` seal limit).
- **Hydraulics & Thermal Balance:** Hose velocities and Darcy-Weisbach pressure drops verified across all 4 lines (`ISO VG 46` at `55 °C`, `Δp_motor = 152.8 bar`). Under continuous heavy cutting (`4.74 kW` heat load), an air-oil cooler rated **≥ 5.45 kW (`0.218 kW/K (selected ASA0177AD01: 0.280 kW/K)` @ `ΔT = 25 K`, `1.25×` forestry dust margin)** maintains oil equilibrium at **`51.1 °C clean / 54.8 °C fouled`** in `35 °C` ambient air, paired with a **65 L useful tank** (`75 L` total) and **10 µm absolute return filtration (`β₁₀(c) ≥ 200`, ISO 4406 `≤ 18/16/13`)**.

### Key System Metrics

| Parameter | Specified Value | Engineering Target / Check |
|---|---:|---|
| **Power Unit** | `24.0 HP B&S` (`14.79 kW` cont.) · `11.3 cc` pump @ `3,400 rpm` | `35.35 L/min` (`18.4%` continuous engine reserve @ `170 bar`) |
| **Cutting Drum** | `1,935 rpm` · `v_tip = 39.5 m/s` · `E_k = 12.47 kJ` | Target `35–45 m/s` — **OK** |
| **Belt Drive & Motor Side Load** | `Ø140 → Ø160 mm` (`2× BX` / `3× 3VX`) · `F_r = 657 N (743 N peak)` | `Ø140 ≥ 125 mm` norm; outboard bearing specified |
| **Pressure Ladder** | `170 bar` cont. / `190 bar` relief / `215 bar` shock | Below `250 bar` motor peak — **OK** |
| **Thermal Management** | `Φ = 4.74 kW` · Cooler `≥ 0.218 kW/K (selected ASA0177AD01: 0.280 kW/K)` · Tank `65 L` | `T_eq = 51.1 °C clean / 54.8 °C fouled ≤ 60 °C` @ `T_amb = 35 °C` — **OK** |
| **Automated Verification (Sheet 10)** | **17/17** design + **9/9** physics + **11/11** JSON checks | Energy balance (`< 1e-4 kW`), Hagen-Poiseuille, work-energy — **37/37 OK** |

---

## ISO 1219-1 Hydraulic Schematic (A3 Vector Drawing)

![ISO 1219-1 Hydraulic Schematic](./images/Esquema_hidraulico_ISO1219_Desbastador_70cm.png)

### Deliverables & Reproducible Files

- 📄 [**Calculation Memorial (PDF, 30 pages — Calculation Sheets 0–10, OMML Equations & Annex A BOM)**](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf)
- 📝 [**Calculation Memorial (Word `.docx` with native Office Math)**](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.docx)
- 📐 [**ISO 1219-1 Schematic — A3 Vector PDF**](./reports/Esquema_hidraulico_Desbastador_florestal_70cm.pdf) · [**SVG**](./reports/Esquema_hidraulico_Desbastador_florestal_70cm.svg)
- 📊 [**Commercial Component List & Specifications (Excel `.xlsx`, 8 tabs)**](./reports/Lista_de_componentes_Projeto_hidraulico_Desbastador_florestal.xlsx)
- 📓 [**Executed Calculation Notebook (`.ipynb`)**](./projeto_hidraulico_desbastador.ipynb) · [**JSON Data Contract**](./projeto_hidraulico_desbastador_resultados.json)

---

## Memorial de Cálculo Passo a Passo — Rev. 2 (Decisões Justificadas e Seleção Real de Catálogos)

> Versão integral comentada do memorial Rev. 2 ([`Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf`](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf)), desenvolvido pelo fluxo sistemático de engenharia mecânica (`PLANO.md` → `EXECUCAO.md` → `VERIFICACAO.md`) com as curvas e códigos reais dos catálogos **Danfoss PVG 32 (`520L0344`)**, **Danfoss PVE Series 4 (`BC152886484010`)**, **Hybel Motores Orbitais** e **Parker Catalog 4300 Seal-Lok**.

### Resumo das Principais Decisões de Projeto (Por que cada escolha foi feita)

1. Bomba fixa Gr. 2 (11,3 cm³) + comando Danfoss PVG 32 Open-Centre (Conceito B2): entrega 35,35 L/min com custo 3–4× menor que circuito fechado hidrostático e mantendo controle proporcional independente de carga (Vacca §16.2).
2. Pressão contínua 170 bar e alívio principal PVP em 190 bar (abertura plena 200 bar @ +10 bar de sobrepressão, Cat. PVG 32 p.36): garante 18,4 % de reserva contínua e impede stall do motor térmico B&S 24,0 HP mesmo na abertura plena (14,20 ≤ 14,79 kW (B&S 24,0 HP)).
3. Troca do motor orbital Hybel H-OMS 80 (80,5 cm³, Cat. Hybel p.32 → 16,5 m/s) por motor de engrenagens 14 cm³ (Casappa PLM20.14 / Rexroth AZMF-014 c/ outboard bearing) + polias Ø140→Ø160 mm: atinge 39,5 m/s mesmo descontando 1,7 L/min de óleo piloto do PVG 32.
4. Comando Danfoss PVG 32 completo selecionado pelos catálogos locais: PVP 157B5012 (open-centre + piloto + PVPX) + PVPX 157B4236 (12 VDC NO) (emergência fail-safe) + PVB 157B6238 (compensado amortecido + LSA/B) + Carretel D 157B7123 (reduz Δp B→T de 4,5 para 2,2 bar vs Carretel C) + PVEH 157B4092 (Deutsch IP67, erro ativo 500 ms, rampa 5,0 s — superior ao PVEO-R de 0,35 s) + 2× PVLP 157B2230 (230 bar backup).
5. Manifold externo no motor (Sun CXFA-XBN 0,07 bar + Sun RPEC 215 bar) mantido como obrigatório: o gráfico 157-203.10 (Cat. PVG 32 p.43) prova que o carretel aberto PVBS é estrangulado (~110 bar @ 35 L/min) e a PVLP interna perde ~3,5 bar a 4,5 m do motor.
6. Upgrade do trocador ar-óleo para 0,280 kW/K (ASA 0177 / ASA0177AD01 · 12 VDC) para absorver os 4,74 kW reais com o PVG 32 (T_eq = 51,1 °C limpo / 54,8 °C com 25 % de poeira) + filtro MP Filtri 10 µm absoluto β10(c) ≥ 200 (atende ISO 4406 18/16/13 exigido pelo PVE, Cat. p.32).
7. 100 % das conexões em Parker Seal-Lok ORFS / BSPP-ED (10F42EDMLO, 12-8F42EDMLO, 12F42EDMLO, 6-6F42EDMLO, 4-4F42EDMLO) + tomadas diagnóstico 10-4 LOHL6G5TP + EMA3 (Cat. Parker 4300 p.A15, L5), eliminando roscas cônicas NPT/BSPT sob vibração.

---

### Folha 0 — Dados de entrada (Rev. 2 com parâmetros reais do PVG 32 e partida a frio)

| Nome | Símbolo | Valor | Unidade | Origem |
|---|:---:|---:|:---:|:---:|
| Massa específica do aço | $\rho$ | 7850,00 | kg/m³ | `[adotado]` |
| Largura útil do tambor | $L_{\text{t}}$ | 717,00 | mm | `[CAD]` |
| Diâmetro efetivo de corte | $D_{\text{corte}}$ | 390,00 | mm | `[CAD]` |
| Número de dentes fixos | $z$ | 13 | – | `[CAD]` |
| Potência bruta do motor térmico | $P_{\text{E,hp}}$ | 24,00 | hp | `[usuário]` |
| Fator de regime contínuo | $k_{\text{cont}}$ | 0,85 | – | `[adotado]` |
| Rotação nominal de trabalho | $n_{\text{E}}$ | 3400,00 | rpm | `[cat]` |
| Rendimento do acoplamento elástico | $\eta_{\text{ac}}$ | 0,98 | – | `[adotado]` |
| Deslocamento da bomba Gr. 2 | $V_{\text{D,P}}$ | 11,30 | cm³/rev | `[cat]` |
| Rendimento volumétrico da bomba | $\eta_{\text{v,P}}$ | 0,92 | – | `[cat]` |
| Rendimento hidromecânico da bomba | $\eta_{\text{hm,P}}$ | 0,92 | – | `[cat]` |
| Pressão nominal de corte contínuo | $p_{\text{P}}$ | 170,00 | bar | `[adotado]` |
| Ajuste do alívio principal (PVP 157B5012) | $p_{\text{aliv}}$ | 190,00 | bar | `[cat]` |
| Vazão piloto redutora PVP (Cat. p.14) | $Q_{\text{pil,PVP}}$ | 1,00 | L/min | `[cat]` |
| Vazão piloto atuador PVEH (Cat. PVE p.32) | $Q_{\text{pil,PVE}}$ | 0,70 | L/min | `[cat]` |
| Pressão neutro PVP @ 35 L/min (Cat. p.36) | $\Delta p_{\text{neut}}$ | 15,00 | bar | `[cat]` |
| Queda PVB compensado P→A (Cat. p.7/36) | $\Delta p_{\text{PA}}$ | 10,00 | bar | `[cat]` |
| Queda PVBS Carretel D B→T (Cat. p.43) | $\Delta p_{\text{BT}}$ | 2,20 | bar | `[cat]` |
| Deslocamento do motor de corte | $V_{\text{D,m}}$ | 14,00 | cm³/rev | `[cat]` |
| Rendimento volumétrico do motor | $\eta_{\text{v,m}}$ | 0,92 | – | `[cat]` |
| Rendimento hidromecânico do motor | $\eta_{\text{hm,m}}$ | 0,90 | – | `[cat]` |
| Pressão máxima de pico do motor | $p_{\text{pico}}$ | 250,00 | bar | `[cat]` |
| Contrapressão máxima no dreno L | $p_{\text{L,max}}$ | 2,00 | bar | `[cat]` |
| Diâmetro da polia motora | $D_{\text{1}}$ | 140,00 | mm | `[adotado]` |
| Diâmetro da polia movida | $D_{\text{2}}$ | 160,00 | mm | `[adotado]` |
| Rendimento da transmissão por correias | $\eta_{\text{corr}}$ | 0,96 | – | `[adotado]` |
| Razão de tração das correias em V | $k_{\text{T}}$ | 5,00 | – | `[adotado]` |
| Temperatura de referência do óleo | $T_{\text{ref}}$ | 55,00 | °C | `[adotado]` |
| Massa específica do óleo (55 °C) | $\rho_{\text{ol}}$ | 868,00 | kg/m³ | `[cat]` |
| Viscosidade cinemática (55 °C) | $\nu$ | 26,00 | cSt | `[cat]` |
| Viscosidade na partida a frio (10 °C) | $\nu_{\text{frio}}$ | 230,00 | cSt | `[cat]` |
| Perda PVG 32 (P→A) + manifold motor | $\Delta p_{\text{val,P}}$ | 11,00 | bar | `[cat]` |
| Perda PVG 32 (B→T) + trocador + filtro | $\Delta p_{\text{ret}}$ | 5,40 | bar | `[cat]` |
| Temperatura ambiente de projeto | $T_{\text{ar}}$ | 35,00 | °C | `[usuário]` |
| Temperatura máxima contínua do óleo | $T_{\text{oleo}}$ | 60,00 | °C | `[req.]` |
| Volume útil do reservatório | $V_{\text{tq}}$ | 65,00 | L | `[adotado]` |
| Fator de margem para poeira florestal | $f_{\text{suj}}$ | 1,25 | – | `[adotado]` |
| Dissipação específica trocador (ASA 0177 12V) | $P_{\text{01,cat}}$ | 0,28 | kW/K | `[cat]` |
| Vazão nominal do filtro de retorno | $Q_{\text{F}}$ | 80,00 | L/min | `[cat]` |

---

### Folha 1 — Caracterização física e inercial do tambor de corte (CAD V4)

**Objetivo:** calcular a massa rotativa ($56{,}71\text{ kg}$) e o momento de inércia polar $J_{tot} = 0{,}60748\text{ kg}\cdot\text{m}^2$ a partir das cotas reais do conjunto CAD V4, base para dimensionar a partida suave e a proteção anti-cavitação.

**Passo 1.1 — Peças axissimétricas e massas excêntricas (teorema dos eixos paralelos):**

$$
m = \rho\,\pi\,(r_e^2 - r_i^2)\,L, \qquad J = \frac{1}{2}\,m\,(r_e^2 + r_i^2) \qquad \text{(1.1)}
$$

$$
J_k = m_k\,r_{CG,k}^2, \qquad J_{tot} = \sum_{k} J_k = 0.60748 \ \text{kg}\cdot\text{m}^2 \qquad \text{(1.2)}
$$

| Subconjunto rotativo | Geometria principal | Qtd | Massa [kg] | Inércia J [kg·m²] |
|---|---|:---:|---:|---:|
| Tubo central estrutural | Ø203,2 × 3,0 mm × L=717 mm | 1 | 10,62 | 0,10644 |
| Anéis externos de reforço | Ø257,2 / Ø203,2 × 4,76 mm | 14 | 10,21 | 0,13719 |
| Chapas suporte internas | Ø193,7 / Ø19,05 × 4,76 mm | 5 | 5,45 | 0,02582 |
| Suportes de tubo + flanges | Ø193,7 / Ø100 e Ø190 / Ø54 mm | 4 | 3,56 | 0,01909 |
| Eixos SAE 1045 + tubo interno | Ø40–45 mm (mancais SKF 32008 X) | 3 | 6,50 | 0,00142 |
| Coquinhos (suportes soldados) | CG em r ≈ 125 mm sobre tubo 8 pol | 13 | 7,46 | 0,11660 |
| Dentes fixos de corte florestal | CG em r ≈ 162 mm · ponta Ø390 mm | 13 | 6,89 | 0,18078 |
| Polia movida (eixo esquerdo) | Ø160 mm ferro fundido (2BX / 3VX) | 1 | 6,01 | 0,02016 |
| **TOTAL DO CONJUNTO ROTATIVO** | L = 717 mm · Ø corte = 390 mm | 54 | **56,71** | **0,60748** |

---

### Folha 2 — Unidade de potência: motor térmico, bomba e vazão piloto real do PVG 32

**Decisão de projeto:** adotou-se **bomba fixa de engrenagens externas Gr. 2** ($11{,}3\text{ cm}^3/\text{rev}$ — `Casappa PLP20.11,2` / `Rexroth AZPF-1X-011`) em vez de circuito fechado hidrostático (custo 3–4× maior e superdimensionado para 24,0 HP B&S). Na Rev. 2, reduziu-se o trabalho contínuo para $170\text{ bar}$ e o alívio principal do `PVP` para $190\text{ bar}$ ($+11{,}8\%$) porque a curva real `157-83.10` (Cat. Danfoss PVG 32 p. 36) impõe $+10\text{ bar}$ de sobrepressão na abertura plena a $35\text{ L/min}$ ($200\text{ bar}$) — mantendo a demanda máxima abaixo da potência contínua sem apagar o motor térmico.

**Passo 2.1 — Potência contínua disponível e vazão real descontando o consumo piloto do PVG 32:**
Pelo catálogo **Danfoss PVG 32 p. 14** ($1{,}0\text{ L/min}$ na redutora piloto do `PVP`) e **Cat. PVE p. 32** ($0{,}7\text{ L/min}$ contínuos no `PVEH`), descontam-se $Q_{pil} = 1{,}70\text{ L/min}$ da vazão da bomba:

$$
P_{E,cont} = 0.85 \times 17.40 = 14.79 \ \text{kW} \qquad \text{(2.1)}
$$

$$
Q_P = \frac{11.3 \times 3400 \times 0.92}{1000} = 35.35 \ \text{L/min}, \qquad Q_{mot} = Q_P - Q_{pil} = 35.35 - 1.70 = 33.65 \ \text{L/min} \qquad \text{(2.2)}
$$

**Passo 2.2 — Demanda no motor térmico em corte contínuo ($170\text{ bar}$), alívio ($190\text{ bar}$) e abertura plena ($200\text{ bar}$):**

$$
P_{hid} = \frac{35.35 \times 170}{600} = 10.01 \ \text{kW}, \qquad P_{eixo} = \frac{10.01}{0.92 \times 0.92} = 11.83 \ \text{kW}, \qquad P_E = \frac{11.83}{0.98} = 12.07 \ \text{kW} \qquad \text{(2.3)}
$$

- **Reserva contínua a 170 bar:** $17{,}2\%$ ($12{,}07 \le 13{,}31\text{ kW} = 90\%$ de $14{,}79\text{ kW}$).
- **No alívio início (190 bar):** $P_E = 13{,}49\text{ kW}$ ($7{,}5\%$ de folga).
- **Na abertura plena do PVP (200 bar, Cat. p. 36):** $P_{E,plena} = 14{,}20\text{ kW} \le 14{,}79\text{ kW}$ ($2{,}6\%$ de folga — sem *stall* mesmo no pico máximo!).

---

### Folha 3 — Motor de corte e justificativa de arquitetura (vs. Hybel H-OMS 80)

**Decisão de projeto:** pelo catálogo real **Hybel Motores Orbitais (p. 32)**, o `H-OMS 80` ($80{,}5\text{ cm}^3/\text{rot}$, máx. $810\text{ rpm}$) entrega apenas $16{,}5\text{ m/s}$ na ponta do dente mesmo com polias multiplicadoras 2:1 (que ainda violam o diâmetro mínimo da correia perfil B). Adota-se o **motor de engrenagens Gr. 2 de $14{,}0\text{ cm}^3/\text{rev}$ (`Casappa PLM20.14` / `Rexroth AZMF-1X-014` com *outboard bearing* e dreno externo L)** acoplado a polias redutoras $\varnothing 140 \to \varnothing 160\text{ mm}$ ($i = 1{,}143$).

**Passo 3.1 — Rotação, velocidade de corte, torque e energia cinética (com $Q_{mot} = 33{,}65\text{ L/min}$ e $\Delta p_m = 152{,}78\text{ bar}$):**

$$
n_m = \frac{1000 \times 33.65 \times 0.92}{14.0} = 2211 \ \text{rpm}, \qquad n_{rolo} = \frac{2211}{1.143} = 1935 \ \text{rpm}, \qquad v_{ponta} = \frac{\pi \times 0.390 \times 1935}{60} = 39.5 \ \text{m/s} \qquad \text{(3.1)}
$$

$$
T_m = \frac{152.78 \times 14.0 \times 0.90}{20\pi} = 30.6 \ \text{N}\cdot\text{m}, \qquad T_{rolo} = 30.6 \times 1.143 \times 0.96 = 33.6 \ \text{N}\cdot\text{m}, \qquad E_k = \frac{0.6075 \times 202.6^2}{2000} = 12.47 \ \text{kJ} \qquad \text{(3.2)}
$$

| Parâmetro (@ 33,65 L/min úteis, 170 bar) | Hybel H-OMS 80 (CAD) | Engren. 14 cm³ (B2) | Pistões 14 cm³ (opt.) |
|---|---:|---:|---:|
| Deslocamento [cm³/rev] | 80,5 | 14,0 | 14,0 |
| Relação de polias (mov./mot.) | 0,500 | 1,143 | 1,143 |
| Rotação no motor [rpm] | 404 | 2211 | 2283 |
| Rotação no tambor [rpm] | 808 | 1935 | 1998 |
| Velocidade na ponta do dente [m/s] | 16,5 | 39,5 | 40,8 |
| Energia cinética do rotor [kJ] | 2,17 | 12,47 | 13,29 |
| Torque contínuo no tambor [N·m] | 82,9 | 33,6 | 34,7 |
| Potência útil no tambor [kW] | 7,01 | 6,81 | 7,27 |
| Rendimento global [%] | 59,2 | 57,6 | 61,4 |
| Calor rejeitado ao óleo [kW] | 4,53 | 4,74 | 4,26 |

![Comparação de Arquiteturas de Motor](./images/02_arquiteturas_motor.png)

---

### Folha 4 — Transmissão por correias e carga radial no eixo do motor (Shigley Cap. 17)

**Passo 4.1 — Velocidade da correia, força tangencial e carga radial resultante ($D_1 = 140\text{ mm} \ge 125\text{ mm}$, $k_T = 5$):**

$$
v_c = \frac{\pi \times 140 \times 2211}{60000} = 16.2 \ \text{m/s}, \qquad F_t = \frac{2000 \times 30.6}{140} = 437.7 \ \text{N}, \qquad F_r = 1.5\,F_t = 657 \ \text{N} \ (\text{alivio: } 743 \ \text{N}) \qquad \text{(4.1)}
$$

- **Decisão obrigatória:** especificar o motor `7.0` com **mancal frontal reforçado (*outboard bearing*, $F_{r,adm} \approx 2.500\text{ N}$)** ou mancal externo de apoio, isolando os $657\text{ a }743\text{ N}$ radiais das engrenagens internas.

---

### Folha 5 — Seleção completa do comando Danfoss PVG 32 + PVE, proteção inercial e segurança

**Justificativa de cada decisão no comando Danfoss PVG 32 (Cat. `520L0344` & `BC152886484010`):**
- **Por que `PVP 157B5012` + `PVPX 157B4236` (12 VDC NO):** bomba fixa exige módulo *open-centre* (Cat. p. 26); a válvula elétrica `PVPX` normalmente aberta (p. 13, 35) descarrega o sinal LS ao tanque em $< 0{,}3\text{ s}$ em parada de emergência ou alarme térmico `TT1`, derrubando a linha P para *standby* ($15\text{ bar}$) sem apagar o motor térmico.
- **Por que `PVB 157B6238` (compensado amortecido + $LS_{A/B}$) em vez de `157B6130`:** mantém a rampa proporcional de $4\text{ s}$ independente da carga, adiciona amortecimento contra oscilações de alta inércia, preserva modularidade para futuras seções no PVG 32 e oferece limitação individual $LS_{A/B}$ de baixo aquecimento ($\sim 2\text{ L/min}$ piloto, p. 7).
- **Por que Carretel D `157B7123` (65 L/min) em vez do C `157B7122` (40 L/min):** pelo gráfico `157-97.10` (Cat. p. 43), a $32{,}5\text{ L/min}$, o Carretel D reduz a perda de retorno $B \to T$ de $4{,}5$ para $2{,}2\text{ bar}$, economizando $0{,}13\text{ kW}$ contínuos no óleo.
- **Por que `PVEH 157B4092` (Deutsch IP 67, erro ativo) em vez de `PVEO-R`:** pelo Cat. PVE p. 16 e 34, o `PVEO-R` só oferece rampa hidráulica de $0{,}35\text{ s}$ (insuficiente frente aos $3{,}91\text{ s}$ mínimos físicos do tambor!) e **não tem monitoramento de falhas**; o `PVEH 157B4092` opera em $11\text{ a }32\text{ VDC}$, tem proteção **IP 67** (p. 33), desliga solenoides em $500\text{ ms}$ em caso de falha e executa rampa eletrônica real de $4{,}0\text{ s}$.
- **Por que o manifold local no motor (`Sun CXFA` + `Sun RPEC`) continua obrigatório:** o gráfico `157-203.10` (Cat. PVG 32 p. 43) prova que o centro aberto do carretel `PVBS` é **estrangulado ($\Delta p \approx 110\text{ bar}$ @ $35\text{ L/min}$)**, e a `PVLP` interna (p. 44) perde $\approx 3{,}5\text{ bar}$ além de ficar a $4{,}5\text{ m}$ do motor. Assim, `Sun CXFA-XBN` ($0{,}5\text{ bar}$) garante $p_{suc,mot} = 1{,}86\text{ bar abs}$ na parada livre e `2× PVLP 157B2230` ($230\text{ bar}$) atua apenas como redundância secundária no bloco.

| Pos. | Módulo Danfoss PVG 32 / PVE | Código | Portas / Interface | Qtd | Catálogo | Justificativa técnica |
|:---:|---|:---:|---|:---:|---|---|
| 5.1 | PVP — Entrada open-centre c/ piloto PVE e porta PVPX | `157B5012` | P=G1/2, T=G3/4, LS/M=G1/4 | 1 | Danfoss 520L0344 p.26 | Obrigatório para bomba fixa (11,3 cm³); inclui alívio principal (190 bar), redutora piloto PVE (13,5 bar) e cavidade PVPX. |
| 5.2 | PVPX — Válvula elétrica de descarga LS (NO — fail-safe) | `157B4236 (12 VDC)` | Montada no PVP | 1 | Danfoss 520L0344 p.13, 35 | Normalmente aberta: corte elétrico/emergência/TT1 alivia LS ao tanque em < 0,3 s e derruba a linha P para standby. |
| 5.3 | PVB — Módulo básico compensado amortecido + LSA/B + aloj. PVLP | `157B6238` | A/B = G1/2 | 1 | Danfoss 520L0344 p.7, 30 | Compensador amortecido para alta inércia; rampa proporcional independente de carga, modular p/ futuras seções e LSA/B de baixo calor. |
| 5.4 | PVBS — Carretel FC padrão, tam. D (65 L/min), centro aberto estrang. | `157B7123` | Interno PVB c/ shuttle | 1 | Danfoss 520L0344 p.43, 67 | Tam. D reduz Δp (B→T) de 4,5 para 2,2 bar @ 32,5 L/min vs tam. C (157B7122), economizando 0,13 kW contínuos no óleo. |
| 5.5 | PVLP — Válvulas de choque e sucção backup (portas A e B — 230 bar) | `157B2230` | Cavidades A e B do PVB | 2 | Danfoss 520L0344 p.33, 44 | Redundância secundária no bloco acima do cross-port do motor (215 bar) e abaixo do pico do motor (250 bar). |
| 5.6 | PVEH — Atuador proporcional eletro-hidráulico, erro ativo, Deutsch IP67 | `157B4092` | Deutsch 4 pinos · 11–32 VDC | 1 | Danfoss PVE p.16, 33, 47 | Monitoramento ativo (desliga ponte em 500 ms), IP67 florestal, 11–32 VDC; permite rampa de 5,0 s (PVEO-R só dá 0,35 s). |
| 5.7 | Cabo elétrico Deutsch 4 pinos (4 m, resistente a óleo) | `11007498` | DT06-4S (4 m) | 1 | Danfoss PVE p.49 | Chicote original selado IP67 resistente a óleo mineral e vibração. |
| 5.8 | PVM — Acionamento mecânico c/ parafusos limitadores individuais A/B | `157B3171` | Alavanca 22,5° | 1 | Danfoss 520L0344 p.31 | Obrigatório no lado oposto ao PVE; permite ajuste fino mecânico da vazão máxima e testes em bancada. |
| 5.9 | PVS — Placa final sem conexões (até 300 bar contínuos) | `157B2000` | Sem portas | 1 | Danfoss 520L0344 p.34 | Suporta 300 bar contínuos (folga de 100 bar sobre abertura plena do PVP em 200 bar). |
| 5.10 | PVAS — Kit de montagem (tirantes + vedações para 1 PVB) | `157B8001` | 1 seção PVB | 1 | Danfoss 520L0344 p.34 | Fechamento estrutural do bloco PVP + 1× PVB + PVS (0,15 kg). |

**Passo 5.1 — Dinâmica de partida, parada livre e caso extremo em vazio ($3.600\text{ rpm}$):**

$$
t_{part,min} = \frac{0.6075 \times 202.6}{31.51} = 3.91 \ \text{s} \implies t_{rampa} = 5.0 \ \text{s} \ (p_{part} = 158.7 \ \text{bar} \le 190 \ \text{bar}) \qquad \text{(5.1)}
$$

$$
t_{roda} = \frac{0.6075 \times 202.6}{6.5} = 18.9 \ \text{s}, \qquad n_{m,vazio}(3600\text{ rpm}) = 2348 \ \text{rpm} \le 3500 \ \text{rpm} \qquad \text{(5.2)}
$$

- **Escada coordenada de pressões (Rev. 2):** Anti-cavitação `Sun CXFA-XBN 0,07 bar` < By-pass filtro `1,7 bar` < Limite dreno L `2,0 bar` < By-pass trocador `3,0 bar` < Trabalho contínuo `170 bar` < Alívio PVP início `190 bar` < Abertura plena PVP `200 bar` < Choque cross-port `Sun RPEC 215 bar` < Backup `PVLP 230 bar` < Pico motor `250 bar` < Limite `PVG 32 (PVS) 300 bar`.

![Escada de Pressões do Circuito](./images/03_escada_pressoes.png)

---

### Folha 6 — Linhas hidráulicas (quente 55 °C e partida a frio 10 °C) e conexões Parker Seal-Lok

**Passo 6.1 — Darcy-Weisbach a quente ($55\ ^\circ\text{C}$, $26\text{ cSt}$, $\lambda = 64/Re$) e partida a frio ($10\ ^\circ\text{C}$, $230\text{ cSt}$, $\lambda = 75/Re$):**

$$
v = \frac{4\,Q}{60000\,\pi\,d^2}, \qquad \Delta p = \left(f\,\frac{L}{d} + \sum K\right)\frac{\rho\,v^2}{2 \times 10^5} \quad [\text{bar}] \qquad \text{(6.1)}
$$

| Linha | Q [L/min] | L [m] | Mangueira | d [mm] | v [m/s] | v lim | Re (55°C) | Δp 55°C [bar] | Δp 10°C [bar] |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Sucção (tanque → bomba) | 35,35 | 1,2 | SAE 100R4 (-20) | 31,8 | 0,74 | 1,2 | 907 | 0,010 | 0,071 |
| Pressão (bomba → PVG → motor) | 35,35 | 4,5 | EN 853 2SN (-10) | 15,9 | 2,97 | 5,0 | 1814 | 0,534 | 4,187 |
| Retorno (motor → PVG → tanque) | 32,65 | 5,5 | EN 853 2SN (-12) | 19,0 | 1,92 | 2,5 | 1403 | 0,283 | 2,306 |
| Dreno carcaça (porta L → tanque) | 2,69 | 3,5 | EN 853 1SN (-6) | 9,5 | 0,63 | 1,0 | 231 | 0,182 | 1,878 |

- **Balanço de perdas real com PVG 32 Conceito B2:** $\Delta p_P = 0{,}534 + 10{,}0\ \text{(PVG } P \to A\text{)} + 1{,}0\text{ (manifold)} = 11{,}53\text{ bar}$; $\Delta p_T = 2{,}20\ \text{(PVG } B \to T\text{, Carretel D)} + 0{,}283 + 3{,}20\text{ (trocador + filtro)} = 5{,}69\text{ bar}$ → $\Delta p_{tot} = 17{,}22\text{ bar}$ → $\Delta p_m = 152{,}78\text{ bar}$.
- **Partida a frio ($10\ ^\circ\text{C}$, $230\text{ cSt}$):** pressão absoluta na sucção da bomba $p_{in,frio} = 1{,}013 - 0{,}071 - 0{,}060 = 0{,}882\text{ bar abs} \ge 0{,}80\text{ bar abs}$ (sem cavitação) e dreno L $p_{L,frio} = 1{,}878\text{ bar} \le 2{,}0\text{ bar}$ (retentor protegido).
- **Decisão de conexões (ISO 8434-3 / Cat. Parker 4300 p. A15, L5):** 100 % em **Parker Seal-Lok ORFS / BSPP-ED** (vedação elastomérica dupla contra vibração florestal, zero rosca cônica NPT/BSPT):

| Aplicação | Código Parker | Tipo (ORFS / BSPP-ED) | p din. [bar] | Qtd | Catálogo |
|---|:---:|---|---:|:---:|---|
| PVG 32 porta P (G1/2) → Mangueira -10 | `10F42EDMLO` | ORFS 5/8" × BSPP-ED G1/2 | 414 | 1 | Parker Cat. 4300 p.A15 |
| PVG 32 porta A (G1/2) → Mangueira pressão -10 | `10F42EDMLO` | ORFS 5/8" × BSPP-ED G1/2 | 414 | 1 | Parker Cat. 4300 p.A15 |
| PVG 32 porta B (G1/2) → Mangueira retorno -12 | `12-8F42EDMLO` | ORFS 3/4" × BSPP-ED G1/2 | 414 | 1 | Parker Cat. 4300 p.A15 |
| PVG 32 porta T (G3/4) → Mangueira retorno -12 | `12F42EDMLO` | ORFS 3/4" × BSPP-ED G3/4 | 414 | 1 | Parker Cat. 4300 p.A15 |
| Motor porta L / Tanque (G3/8) → Dreno -6 | `6-6F42EDMLO` | ORFS 3/8" × BSPP-ED G3/8 | 634 | 2 | Parker Cat. 4300 p.A15 |
| Tomada M/LS no módulo PVP (G1/4) | `4-4F42EDMLO` | ORFS 1/4" × BSPP-ED G1/4 | 634 | 1 | Parker Cat. 4300 p.A15 |
| Tomadas de diagnóstico M1 (bomba) e M2 (motor) | `10-4 LOHL6G5TP + EMA3` | Tê ORFS -10 c/ porta SAE-4 + bico EMA3 | 414 | 2 | Parker Cat. 4300 p.L5 |

---

### Folha 7 — Casos de operação (7 regimes incluindo Standby PVG 32 e Stall Travado)


$$
\Phi = P_{eixo} - P_{m,eixo} = \Phi_{bomba} + \Phi_{lin} + \Phi_{val} + \Phi_{mot} + \Phi_{ret} \qquad \text{(7.1)}
$$

| Caso | p_P [bar] | Δp_m [bar] | Q [L/min] | n_rolo [rpm] | T_rolo [N·m] | P_eixo [kW] | P_E [kW] | P_rolo [kW] | Φ [kW] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Standby PVG | 19,0 | 0,0 | 35,35 | 0 | 0,0 | 1,32 | 1,35 | 0,00 | 1,32 |
| Em vazio | 38,0 | 20,8 | 35,35 | 1935 | 4,6 | 2,64 | 2,70 | 0,93 | 1,68 |
| Corte médio | 120,0 | 102,8 | 35,35 | 1935 | 22,6 | 8,35 | 8,52 | 4,58 | 3,58 |
| Corte contínuo | 170,0 | 152,8 | 35,35 | 1935 | 33,6 | 11,83 | 12,07 | 6,81 | 4,74 |
| Alívio 190 | 190,0 | 172,8 | 35,35 | 1935 | 38,0 | 13,22 | 13,49 | 7,70 | 5,20 |
| Partida | 190,0 | 172,8 | 35,35 | 967 | 38,0 | 13,22 | 13,49 | 3,85 | 9,21 |
| Stall 190 | 190,0 | 0,0 | 35,35 | 0 | 0,0 | 13,22 | 13,49 | 0,00 | 13,22 |

![Decomposição do Calor por Componente](./images/04_calor_por_componente.png)

---

### Folha 8 — Balanço térmico, upgrade do trocador ar-óleo, *stall* e filtragem PVE

**Decisão de projeto (Rev. 2):** com as perdas reais do Danfoss PVG 32, o calor contínuo sobe de $4{,}06$ para $4{,}74\text{ kW}$ (reprovando o trocador de $0{,}195\text{ kW/K}$ da Rev. 1 sob fator de poeira $1{,}25\times$). Seleciona-se o trocador **`ASA Hydraulik ASA 0177` (`ASA0177AD01`, 12 VDC, 18,6 A` ($P_{01} = 0{,}280\text{ kW/K}$)**:

$$
\Phi_{troc} = 1.25 \times (4.74 - 0.38) = 5.45 \ \text{kW} \implies P_{01,req} = \frac{5.45}{25} = 0.218 \ \text{kW/K} \qquad \text{(8.1)}
$$

$$
T_{eq,limpo} = 35 + \frac{4.74}{0.280 + 0.0151} = 51.1 \ ^\circ\text{C}, \qquad T_{eq,sujo} = 35 + \frac{4.74}{0.224 + 0.0151} = 54.8 \ ^\circ\text{C} \le 60 \ ^\circ\text{C} \qquad \text{(8.2)}
$$

- **Caso extremo *stall* travado ($190\text{ bar}$, $13{,}22\text{ kW}$ no alívio):** o óleo aquece de $55$ a $65\ ^\circ\text{C}$ em $169\text{ s}$ ($2{,}8\text{ min}$), ponto em que o sensor **`TT1` (`Hydac ETS 386`)** desenergiza a `PVPX` e protege o sistema.
- **Filtragem obrigatória pelo atuador PVE (Cat. PVE p. 32 — ISO 4406 $\le 18/16/13$):** filtro de retorno **`MP Filtri MPF 100 2 A G2 A10 H B P01`** ($80\text{ L/min} \ge 2 Q_P$, $10\ \mu\text{m}$ absoluto $\beta_{10(c)} \ge 200$, by-pass $1{,}7\text{ bar}$, indicador $1{,}2\text{ bar}$) + tela sucção `90 µm` (`MP Filtri STR 100 3 S G1 M90`) + respiro `3–10 µm`.

![Velocidades nas Mangueiras e Equilíbrio Térmico](./images/05_mangueiras_equilibrio_termico.png)

---

### Folha 9 — Sensibilidade paramétrica (motor e pressão)

![Sensibilidade ao Motor e à Pressão](./images/06_sensibilidade_motor_pressao.png)

---

### Folha 10 — Verificações (CA-01 a CA-14) e conferência do modelo (**37/37 OK**)

| Verificação de projeto (CHK_DET — CA-01 a CA-13) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| CA-01 · Velocidade na ponta do dente (35–45 m/s) | 39,51 | 35 a 45 | m/s | **OK** |
| CA-02 · Vazão real da bomba na classe (25–40 L/min) | 35,35 | 25 a 40 | L/min | **OK** |
| CA-03a · Potência motor térmico contínuo (170 bar ≤ 90%) | 12,07 | ≤ 13,31 | kW | **OK** |
| CA-03b · Potência motor térmico abertura plena PVP (200 bar) | 14,2 | ≤ 14,79 | kW | **OK** |
| CA-04 · PVG 32 + PVE: porta T ≤ 25 bar e piloto 10–15 bar | 3,48 | ≤ 25,0 | bar | **OK** |
| CA-05 · Rampa de partida ≥ 1,2× t_part,mín e p ≤ alívio | 5,0 | ≥ 4,69 | s | **OK** |
| CA-06 · Anti-cavitação parada ≥ 0,80 bar abs e escada coerente | 0,89 | ≥ 0,80 | bar abs | **OK** |
| CA-07 · Temperatura de equilíbrio c/ poeira 1,25× ≤ 60 °C | 54,8 | ≤ 60 | °C | **OK** |
| CA-08a · Velocidade na sucção ≤ 1,20 m/s | 0,742 | ≤ 1,20 | m/s | **OK** |
| CA-08b · Velocidade na pressão ≤ 5,00 m/s | 2,967 | ≤ 5,00 | m/s | **OK** |
| CA-08c · Velocidade no retorno ≤ 2,50 m/s | 1,92 | ≤ 2,50 | m/s | **OK** |
| CA-08d · Velocidade no dreno L ≤ 1,00 m/s | 0,633 | ≤ 1,00 | m/s | **OK** |
| CA-09 · Sucção bomba partida a frio (10 °C, 230 cSt) ≥ 0,80 | 0,882 | ≥ 0,800 | bar abs | **OK** |
| CA-10 · Contrapressão dreno L (quente e frio 10 °C) ≤ 2,0 bar | 1,878 | ≤ 2,0 | bar | **OK** |
| CA-11 · Filtro retorno ≥ 2×Q_P (ISO 4406 18/16/13 p/ PVE) | 80,0 | ≥ 70,7 | L/min | **OK** |
| CA-12 · Rotação motor em vazio (3.600 rpm) ≤ limite catálogo | 2348,0 | ≤ 3500 | rpm | **OK** |
| CA-13 · Polia motora ≥ 125 mm e F_r pico ≤ mancal outboard | 742,0 | ≤ 2500 | N | **OK** |

| Conferência independente (CONF) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Balanço de energia (standby neutro): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (vazio): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (corte medio): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (corte continuo): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (pico alivio): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (partida inercial): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (stall continuo): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Hagen-Poiseuille × Darcy-Weisbach (pressão) | 0,0 | < 0,005 | bar | **OK** |
| Trabalho-energia na partida (T·θ × E_k) | 0,0 | < 1e-4 | kJ | **OK** |

### Pendências e valores a confirmar

- Tensão de bordo confirmada em 12 VDC (PVPX 157B4236 e ventilador ASA0177AD01 18,6 A): confirmar capacidade do estator/alternador do motor B&S 24,0 HP frente aos 18,6 A contínuos do trocador.
- Curva Briggs & Stratton 24,0 HP confirmada (17,40 kW brutos @ 3.400 rpm → 14,79 kW contínuos); confirmar curva líquida SAE J1349 após instalação de filtro de ar e escapamento.
- Confirmar datasheet final do motor de engrenagens 14 cm³ (Casappa PLM20.14 / Rexroth AZMF-1X-014) com mancal frontal reforçado (outboard bearing) para F_r = 657 N contínuos / 743 N pico.
- Confirmar curva exata P_01(Q) do trocador ASA0177AD01 (12 VDC) em 35 L/min com o representante ASA Hydraulik.
- Validar em bancada: pressão de giro em vazio, pressão piloto no PVP (10–15 bar), tempo real de roda-livre, contrapressão do dreno L (< 1,5 bar) e temperatura de equilíbrio após 30 min.

---

## Technical References

- **Vacca, A. & Franzoni, G.** — *Hydraulic Fluid Power: Fundamentals, Applications, and Circuit Design* (Wiley, 2021).
- **Bosch Rexroth** — *The Hydraulic Trainer, Vol. 3: Planning and Design of Hydraulic Power Systems*.
- **Fialho, A. B.** — *Automação Hidráulica*, 6ª ed.; **Fox, McDonald & Pritchard** — *Fluid Mechanics*, 8th ed.; **Shigley** — *Mechanical Engineering Design*, 10th ed. (Ch. 17).
- **Standards:** ISO 1219-1 (Fluid power symbols), ISO 4406 (Fluid cleanliness), DIN 51524-3 (HVLP hydraulic oils).
