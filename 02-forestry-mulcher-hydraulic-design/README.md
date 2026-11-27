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

## Memorial de Cálculo Completo (Folhas 0 a 10)

> Versão em texto integral do documento [`Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf`](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf) gerado automaticamente por [`projeto_hidraulico_desbastador.ipynb`](./projeto_hidraulico_desbastador.ipynb).

### Folha 0 — Dados de entrada

| Nome | Símbolo | Valor | Unidade | Origem |
|---|:---:|---:|:---:|:---:|
| Massa específica do aço | $\rho$ | 7850,00 | kg/m³ | `[adotado]` |
| Largura útil do tambor | $L_{\mathrm{t}}$ | 717,00 | mm | `[CAD]` |
| Diâmetro efetivo de corte | $D_{\mathrm{corte}}$ | 390,00 | mm | `[CAD]` |
| Número de dentes fixos | $z$ | 13 | – | `[CAD]` |
| Potência bruta do motor térmico | $P_{\mathrm{E,hp}}$ | 23,00 | hp | `[usuário]` |
| Fator de regime contínuo | $k_{\mathrm{cont}}$ | 0,85 | – | `[adotado]` |
| Rotação nominal de trabalho | $n_{\mathrm{E}}$ | 3400,00 | rpm | `[cat]` |
| Rendimento do acoplamento elástico | $\eta_{\mathrm{ac}}$ | 0,98 | – | `[adotado]` |
| Deslocamento da bomba | $V_{\mathrm{D,P}}$ | 11,30 | cm³/rev | `[cat]` |
| Rendimento volumétrico da bomba | $\eta_{\mathrm{v,P}}$ | 0,92 | – | `[cat]` |
| Rendimento hidromecânico da bomba | $\eta_{\mathrm{hm,P}}$ | 0,92 | – | `[cat]` |
| Pressão nominal de corte contínuo | $p_{\mathrm{P}}$ | 175,00 | bar | `[usuário]` |
| Ajuste do alívio principal | $p_{\mathrm{aliv}}$ | 195,00 | bar | `[adotado]` |
| Deslocamento do motor de corte | $V_{\mathrm{D,m}}$ | 14,00 | cm³/rev | `[cat]` |
| Rendimento volumétrico do motor | $\eta_{\mathrm{v,m}}$ | 0,92 | – | `[cat]` |
| Rendimento hidromecânico do motor | $\eta_{\mathrm{hm,m}}$ | 0,90 | – | `[cat]` |
| Pressão máxima de pico do motor | $p_{\mathrm{pico}}$ | 250,00 | bar | `[cat]` |
| Contrapressão máxima no dreno L | $p_{\mathrm{L,max}}$ | 2,00 | bar | `[cat]` |
| Diâmetro da polia motora | $D_{\mathrm{1}}$ | 140,00 | mm | `[adotado]` |
| Diâmetro da polia movida | $D_{\mathrm{2}}$ | 160,00 | mm | `[adotado]` |
| Rendimento da transmissão por correias | $\eta_{\mathrm{corr}}$ | 0,96 | – | `[adotado]` |
| Razão de tração das correias em V | $k_{\mathrm{T}}$ | 5,00 | – | `[adotado]` |
| Temperatura de referência do óleo | $T_{\mathrm{ref}}$ | 55,00 | °C | `[adotado]` |
| Massa específica do óleo (55 °C) | $\rho_{\mathrm{ol}}$ | 868,00 | kg/m³ | `[cat]` |
| Viscosidade cinemática (55 °C) | $\nu$ | 26,00 | cSt | `[cat]` |
| Perda comando + manifold (lado P) | $\Delta p_{\mathrm{val}}$ | 4,50 | bar | `[adotado]` |
| Perda retorno (comando + trocador + filtro) | $\Delta p_{\mathrm{ret}}$ | 3,20 | bar | `[adotado]` |
| Temperatura ambiente de projeto | $T_{\mathrm{ar}}$ | 35,00 | °C | `[usuário]` |
| Temperatura máxima contínua do óleo | $T_{\mathrm{óleo}}$ | 60,00 | °C | `[req.]` |
| Volume útil do reservatório | $V_{\mathrm{tq}}$ | 65,00 | L | `[adotado]` |
| Fator de margem para poeira florestal | $f_{\mathrm{suj}}$ | 1,25 | – | `[adotado]` |
| Vazão nominal do filtro de retorno | $Q_{\mathrm{F}}$ | 80,00 | L/min | `[adotado]` |

### Folha 1 — Caracterização física e inercial do tambor (CAD V4)

$$m = \rho\,\pi\,(r_e^2 - r_i^2)\,L, \qquad J = \frac{1}{2}\,m\,(r_e^2 + r_i^2), \qquad J_k = m_k\,r_{CG,k}^2, \qquad J_{tot} = \sum_k J_k \tag{1.1–1.2}$$

| Subconjunto rotativo | Geometria principal | Qtd | Massa [kg] | Inércia J [kg·m²] |
|---|---|:---:|---:|---:|
| Tubo central estrutural | Ø203,2 × 3,0 mm × L=717 mm | 1 | 10,62 | 0,10644 |
| Anéis externos de reforço | Ø257,2 / Ø203,2 × 4,76 mm | 14 | 10,21 | 0,13719 |
| Chapas suporte internas | Ø193,7 / Ø19,05 × 4,76 mm | 5 | 5,45 | 0,02582 |
| Suportes de tubo + flanges | Ø193,7 / Ø100 e Ø190 / Ø54 mm | 4 | 3,56 | 0,01909 |
| Eixos SAE 1045 + tubo interno | Ø40–45 mm (mancais SKF 32008 X) | 3 | 6,50 | 0,00142 |
| Coquinhos (suportes soldados) | CG em r ≈ 125 mm sobre tubo 8 pol | 13 | 7,46 | 0,11660 |
| Dentes fixos de corte florestal | CG em r ≈ 162 mm · ponta Ø390 mm | 13 | 6,89 | 0,18078 |
| Polia movida (eixo esquerdo) | Ø160 mm ferro fundido (2B / 3VX) | 1 | 6,01 | 0,02016 |
| **TOTAL DO CONJUNTO ROTATIVO** | L = 717 mm · Ø corte = 390 mm | 54 | **56,71** | **0,60748** |

### Folha 2 — Unidade de potência: motor térmico e bomba

$$P_{E,cont} = k_{cont}\,P_{E,bruta}, \qquad Q_P = \frac{V_{D,P}\,n_P\,\eta_{v,P}}{1000} \tag{2.1–2.2}$$

$$P_{hid} = \frac{Q_P\,p_P}{600}, \qquad P_{eixo} = \frac{P_{hid}}{\eta_{v,P}\,\eta_{hm,P}}, \qquad P_E = \frac{P_{eixo}}{\eta_{ac}} \tag{2.3}$$

- **Motor térmico (23 hp @ 3.400 rpm):** `P_E,bruta = 17,15 kW` → `P_E,cont = 14,58 kW` (`k_cont = 0,85`).
- **Bomba Gr. 2 (11,3 cm³/rev):** `Q_P = 35,35 L/min` · `P_hid(175 bar) = 10,31 kW` · `P_eixo = 12,18 kW` · `P_E = 12,43 kW` (**14,7 % de reserva contínua**; no alívio a 195 bar: `13,85 kW ≤ 14,58 kW`).

### Folha 3 — Motor de corte e comparação de arquiteturas

$$n_m = \frac{1000\,Q_P\,\eta_{v,m}}{V_{D,m}}, \qquad n_{rolo} = \frac{n_m}{i}, \qquad v_{ponta} = \frac{\pi\,D_{corte}\,n_{rolo}}{60} \tag{3.1}$$

$$T_m = \frac{\Delta p_m\,V_{D,m}\,\eta_{hm,m}}{20\pi}, \qquad T_{rolo} = T_m\,i\,\eta_{corr}, \qquad P_{rolo} = \frac{T_{rolo}\,\omega_{rolo}}{1000}, \qquad E_k = \frac{J_{tot}\,\omega_{rolo}^2}{2000} \tag{3.2}$$

| Parâmetro (@ 35,35 L/min, 175 bar) | OMS 80 (CAD antigo) | Engren. 14 cm³ (adot.) | Pistões 14 cm³ (opt.) |
|---|---:|---:|---:|
| Deslocamento [cm³/rev] | 80,5 | 14,0 | 14,0 |
| Relação de polias (mov./mot.) | 0,500 | 1,143 | 1,143 |
| Rotação no motor [rpm] | 404 | 2323 | 2399 |
| Rotação no tambor [rpm] | 808 | 2032 | 2099 |
| Velocidade na ponta do dente [m/s] | 16,5 | 41,5 | 42,9 |
| Energia cinética do rotor [kJ] | 2,17 | 13,76 | 14,67 |
| Torque contínuo no tambor [N·m] | 87,0 | 36,6 | 37,9 |
| Potência útil no tambor [kW] | 7,36 | 7,80 | 8,32 |
| Rendimento global [%] | 60,4 | 64,0 | 68,3 |
| Calor rejeitado ao óleo [kW] | 4,51 | 4,06 | 3,52 |

![Comparação de Arquiteturas de Motor](./images/02_arquiteturas_motor.png)

### Folha 4 — Transmissão por correias e carga radial no eixo do motor

$$v_c = \frac{\pi\,D_1\,n_m}{60000}, \qquad F_t = \frac{2000\,T_m}{D_1}, \qquad F_r = F_t\,\frac{k_T + 1}{k_T - 1} \tag{4.1–4.2}$$

- **Polias Ø140 → Ø160 mm (`i = 1,143`, `2× BX` / `3× 3VX`):** `v_c = 17,0 m/s` · `F_t = 476,8 N` (cont.) / `534,1 N` (pico) · **Carga radial no eixo do motor:** `F_r = 715 N` (cont.) / `801 N` (pico) → especificar **rolamento frontal reforçado (outboard bearing)** no motor `7.0`.

### Folha 5 — Proteção inercial, partida, parada e escada de pressões

$$t_{part} = \frac{J_{tot}\,\omega_{rolo}}{T_{rolo,pico}}, \qquad t_{roda} = \frac{J_{tot}\,\omega_{rolo}}{T_{res}} \tag{5.1–5.2}$$

- **Dinâmica inercial (`E_k = 13,76 kJ`):** tempo mínimo físico de partida `3,15 s` (rampa eletrônica `Y1 = 4,0 s`); parada em roda-livre pela retenção `6.1` (`0,5 bar`) em `~19,9 s` sem cavitação.
- **Escada de pressões:** Anti-cavitação `0,5 bar` < By-pass filtro `1,7 bar` < Limite dreno L `2,0 bar` < By-pass trocador `3,0 bar` < Trabalho `175 bar` < Alívio principal `195 bar` < Choque cross-port `205 bar` < Limite pico motor `250 bar`.

![Escada de Pressões do Circuito](./images/03_escada_pressoes.png)

### Folha 6 — Linhas hidráulicas e perdas de carga (Darcy-Weisbach)

$$v = \frac{4\,Q}{60000\,\pi\,d^2}, \qquad Re = \frac{v\,d}{\nu}, \qquad \Delta p = \left(f\frac{L}{d} + \sum K\right)\frac{\rho\,v^2}{2\cdot 10^5} \tag{6.1–6.2}$$

| Linha | Q [L/min] | L [m] | Mangueira | d [mm] | v [m/s] | v lim [m/s] | Re | Δp [bar] |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Sucção (tanque → bomba) | 35,35 | 1,2 | SAE 100R4 (-20) | 31,8 | 0,74 | 1,2 | 907 | 0,010 |
| Pressão (bomba → motor) | 35,35 | 4,5 | EN 853 2SN (-10) | 15,9 | 2,97 | 5,0 | 1814 | 0,534 |
| Retorno (motor → tanque) | 32,52 | 5,5 | EN 853 2SN (-12) | 19,0 | 1,91 | 2,5 | 1397 | 0,282 |
| Dreno carcaça (porta L → tanque) | 2,83 | 3,5 | EN 853 1SN (-6) | 9,5 | 0,67 | 1,0 | 243 | 0,191 |

- **Balanço de perdas:** `Δp_P = 5,09 bar` (0,59 mangueira + 4,50 comando/manifold) · `p_B = 3,43 bar` (0,23 mangueira + 3,20 retorno/trocador/filtro) · **Queda útil no motor:** `Δp_m = 166,48 bar` · **Dreno L:** `0,190 bar ≪ 2,0 bar`.

### Folha 7 — Casos de operação, balanço de potência e geração de calor

$$P_{m,eixo} = \frac{T_m\,\omega_m}{1000}, \qquad \Phi = P_{eixo} - P_{m,eixo} = \Phi_{bomba} + \Phi_{lin} + \Phi_{val} + \Phi_{mot} + \Phi_{ret} \tag{7.1–7.2}$$

| Caso | p_P [bar] | Δp_m [bar] | Q [L/min] | n_rolo [rpm] | T_rolo [N·m] | P_eixo [kW] | P_E [kW] | P_rolo [kW] | Φ [kW] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Em vazio | 28 | 19,5 | 35,35 | 2032 | 4,3 | 1,95 | 1,99 | 0,91 | 1,00 |
| Corte médio | 120 | 111,5 | 35,35 | 2032 | 24,5 | 8,35 | 8,52 | 5,22 | 2,91 |
| Corte contínuo | 175 | 166,5 | 35,35 | 2032 | 36,6 | 12,18 | 12,43 | 7,80 | 4,06 |
| Pico alívio | 195 | 186,5 | 35,35 | 2032 | 41,0 | 13,57 | 13,85 | 8,73 | 4,48 |
| Partida | 195 | 186,5 | 35,35 | 1016 | 41,0 | 13,57 | 13,85 | 4,37 | 9,02 |

![Decomposição do Calor por Componente](./images/04_calor_por_componente.png)

### Folha 8 — Balanço térmico, trocador ar-óleo, reservatório e filtragem

$$\Phi_{tq} = k\,A_{tq}\,\Delta T, \qquad P_{01} = \frac{f_{suj}\,(\Phi - \Phi_{tq})}{\Delta T}, \qquad T_{eq} = T_{ar} + \frac{\Phi}{P_{01,cat} + k\,A_{tq}}, \qquad \tau = \frac{V_{tq}}{Q_P} \tag{8.1–8.2}$$

- **Térmica (`Φ = 4,06 kW`, `ΔT = 25 K`):** dissipação natural do tanque `0,38 kW` → trocador mínimo `4,60 kW` (`P_01 ≥ 0,184 kW/K`, margem poeira `1,25×`); com trocador de `0,195 kW/K`, `T_eq = 54,3 °C ≤ 60 °C`.
- **Reservatório e filtragem:** `65 L úteis` (`75 L totais`, `τ = 1,84 min`); filtro de retorno `80 L/min`, `10 µm absoluto (β₁₀ ≥ 200)`, by-pass `1,7 bar`, limpeza alvo **ISO 4406 ≤ 18/16/13**.

![Velocidades nas Mangueiras e Equilíbrio Térmico](./images/05_mangueiras_equilibrio_termico.png)

### Folha 9 — Sensibilidade paramétrica (motor e pressão)

![Sensibilidade ao Motor e à Pressão](./images/06_sensibilidade_motor_pressao.png)

### Folha 10 — Verificações e conferência do modelo (31/31 OK)

| Verificação de projeto (CHK_DET) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Vazão na faixa da classe (25–40 L/min) | 35,35 | 25 a 40 | L/min | **OK** |
| Potência no motor térmico contínuo (175 bar) | 12,43 | ≤ 14,58 | kW | **OK** |
| Potência no motor térmico no alívio (195 bar) | 13,85 | ≤ 14,58 | kW | **OK** |
| Velocidade na ponta do dente (35–45 m/s) | 41,5 | 35 a 45 | m/s | **OK** |
| Rotação do motor 7.0 dentro do catálogo | 2323,0 | ≤ 3500 | rpm | **OK** |
| Polia motora ≥ diâmetro mínimo perfil B | 140,0 | ≥ 125 | mm | **OK** |
| Alívio de choque ≤ pressão de pico do motor | 205,0 | ≤ 250 | bar | **OK** |
| Velocidade na sucção ≤ 1,2 m/s | 0,742 | ≤ 1,20 | m/s | **OK** |
| Velocidade na pressão ≤ 5,0 m/s | 2,967 | ≤ 5,00 | m/s | **OK** |
| Velocidade no retorno ≤ 2,5 m/s | 1,912 | ≤ 2,50 | m/s | **OK** |
| Contrapressão no dreno L ≤ 2,0 bar | 0,19 | ≤ 2,0 | bar | **OK** |
| Temperatura de equilíbrio ≤ 60 °C (@ 35 °C) | 54,3 | ≤ 60 | °C | **OK** |
| Filtro de retorno ≥ 2 × vazão da bomba | 80,0 | ≥ 70,7 | L/min | **OK** |

| Conferência independente (CONF) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Balanço de energia (vazio): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (corte medio): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (corte continuo): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (pico alivio): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (partida inercial): ΣΦ − Φ | 0,0 | < 1e-4 | kW | **OK** |
| Hagen-Poiseuille × Darcy-Weisbach (pressão) | 0,0 | < 0,005 | bar | **OK** |
| Trabalho-energia na partida (T·θ × E_k) | 0,0 | < 1e-4 | kJ | **OK** |

### Pendências e valores a confirmar

- Confirmar a curva de potência líquida contínua do motor a combustão de 23 hp a 3.400 rpm (catálogo do fornecedor escolhido).
- Confirmar mancal frontal reforçado (outboard bearing) no motor de engrenagens 14 cm³ para F_r = 715 N contínuos, ou prever mancal de apoio no eixo extensor.
- Confirmar no catálogo do trocador ar-óleo 12/24 V escolhido a dissipação específica real P_01 ≥ 0,185 kW/K e a corrente elétrica do ventilador.
- Conferir massa e inércia polar exatas do tambor diretamente nas propriedades de massa da montagem CAD final (J = 0,607 kg·m² estimado pelas cotas V4).
- Medir em bancada: pressão de giro em vazio, tempo real de parada em roda-livre, contrapressão no dreno L (< 1,5 bar) e temperatura de equilíbrio após 30 min.

---

## Technical References

- **Vacca, A. & Franzoni, G.** — *Hydraulic Fluid Power: Fundamentals, Applications, and Circuit Design* (Wiley, 2021).
- **Bosch Rexroth** — *The Hydraulic Trainer, Vol. 3: Planning and Design of Hydraulic Power Systems*.
- **Fialho, A. B.** — *Automação Hidráulica*, 6ª ed.; **Fox, McDonald & Pritchard** — *Fluid Mechanics*, 8th ed.; **Shigley** — *Mechanical Engineering Design*, 10th ed. (Ch. 17).
- **Standards:** ISO 1219-1 (Fluid power symbols), ISO 4406 (Fluid cleanliness), DIN 51524-3 (HVLP hydraulic oils).
