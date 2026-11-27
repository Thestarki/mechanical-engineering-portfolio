# Case Study 02 — 70 cm Forestry Mulcher: Complete Mobile Hydraulic System Design

> **Tools:** Python (`Jupyter`, `matplotlib`, `python-docx` OMML, `openpyxl`) · Vector ISO 1219-1 Schematic Generator
> **Methods:** Load-Driven Mobile Hydraulics (*Vacca & Franzoni*, *Bosch Rexroth Vol. 3*, *Fialho*) · Cutting Power & Inertial Sizing · Darcy-Weisbach Pipe Sizing · Inertial Anti-Cavitation Protection · Steady-State & Stall Thermal Balance · ISO 4406 Contamination Control

---

## Executive Summary

Complete hydraulic design and component specification for a **70 cm horizontal-drum forestry mulcher** (`13` fixed teeth, `Ø390 mm` cutting diameter, rotating mass `56.7 kg`, polar inertia `J = 0.607 kg·m²`), developed **from the cutting load back to the prime mover** (cutting power → belt drive → hydraulic motor → directional/proportional control & inertial manifold → gear pump → 24.0 HP B&S prime mover → hoses/ORFS fittings → thermal balance, filtration & reservoir):

- **Load-Driven Architecture Upgrade:** Starting from the forestry cutting demand (`6.81 kW` continuous at `1,935 rpm / 39.5 m/s` tip speed, `T_drum = 33.61 N·m`), the legacy low-speed orbital motor (`Hybel H-OMS 80` with `2:1` step-up pulleys `Ø160 → Ø80 mm`, delivering only `808 rpm / 16.5 m/s` and violating V-belt minimum pulley diameter) was replaced by a **14.0 cm³/rev high-speed gear motor** (`Casappa PLM20.14` / `Rexroth AZMF-1X-014` with outboard bearing and external case drain `L`) driving **reduction pulleys `Ø140 → Ø160 mm` (`i = 1.143`)**. This places cutting speed squarely inside the `35–45 m/s` forestry window and raises rotational kinetic energy by **> 6× (`12.47 kJ`)**.
- **Inertial Protection & Danfoss PVG 32 Control:** Incorporates a full 10-code **Danfoss PVG 32 + PVE Series 4** proportional block (`PVP 157B5012`, `PVPX 157B4236` 12 VDC NO fail-safe, `PVB 157B6238`, Spool D `157B7123`, `PVEH 157B4092` IP67 with 5.0 s soft-start ramp, `2× PVLP 157B2230` 230 bar backup), plus a dedicated motor-mounted manifold with **anti-cavitation freewheel check (`Sun CXFA-XBN`, 0.07 bar)** and **cross-port shock relief (`Sun RPEC-LAN`, 215 bar)**, and a dedicated **3/8" case drain line (`L`)** routed directly to tank (`0.18 bar` hot / `1.88 bar` cold `≤ 2.0 bar` seal limit).
- **Hydraulics, Thermal Balance & Contamination Control:** Hose diameters derived directly from velocity limits and checked via Darcy-Weisbach at both `55 °C` (`26 cSt`) and cold start `10 °C` (`230 cSt`), using 100% **Parker Seal-Lok ORFS / BSPP-ED** fittings. Under continuous heavy cutting (`4.74 kW` heat load), an air-oil cooler **`ASA Hydraulik ASA 0177` (`ASA0177AD01`, 12 VDC, `0.280 kW/K ≥ 0.218 kW/K` required with `1.25×` forestry dust margin)** holds oil equilibrium at **`51.1 °C clean / 54.8 °C fouled`** in `35 °C` ambient air, paired with a **65 L useful tank** (`75 L` total), `TT1` thermal trip (`60/65 °C`), and **10 µm absolute return filtration (`MP Filtri MPF 100`, `β₁₀(c) ≥ 200`, ISO 4406 `≤ 18/16/13`)**.

### Key System Metrics

| Parameter | Calculated / Specified Value | Engineering Target / Check |
|---|---:|---|
| **Cutting Drum Demand** | `6.81 kW` cont. (`7.70 kW` peak) · `1,935 rpm` · `v_tip = 39.5 m/s` · `E_k = 12.47 kJ` | Target `35–45 m/s` — **OK** |
| **Belt Drive & Motor Side Load** | `Ø140 → Ø160 mm` (`2× BX` / `3× 3VX`) · `F_r = 657 N` (`743 N` peak) | `Ø140 ≥ 125 mm` norm; outboard bearing `2,500 N` — **OK** |
| **Hydraulic Motor & Pump** | Motor `14.0 cc` (`33.65 L/min`) · Pump `11.3 cc` (`35.35 L/min` incl. `1.70 L/min` pilot) | `Q_P` in `25–40 L/min`, `n_vazio = 2,348 ≤ 3,500 rpm` — **OK** |
| **Prime Mover** | `24.0 HP B&S` (`17.40 kW` gross / `14.79 kW` cont. @ `3,400 rpm`) | `12.07 kW` cont. (`18.4%` reserve) · `14.20 kW` @ `200 bar` full relief (`4.0%` margin) — **OK** |
| **Pressure Ladder** | `170 bar` cont. / `190 bar` relief (`200 bar` full) / `215 bar` shock / `230 bar` PVLP | Below `250 bar` motor peak & `300 bar` PVG 32 — **OK** |
| **Thermal Management** | `Φ = 4.74 kW` · `ASA0177AD01` (`0.280 ≥ 0.218 kW/K`) · Tank `65 L` (`τ = 1.84 min`) | `T_eq = 51.1 °C` clean / `54.8 °C` fouled `≤ 60 °C` @ `T_amb = 35 °C` — **OK** |
| **Automated Verification (Sheet 10)** | **17/17** design + **9/9** physics + **11/11** JSON checks | Energy balance (`< 1e-4 kW`), Hagen-Poiseuille, work-energy — **37/37 OK** |

---

## ISO 1219-1 Hydraulic Schematic (A3 Vector Drawing)

![ISO 1219-1 Hydraulic Schematic](./images/Esquema_hidraulico_ISO1219_Desbastador_70cm.png)

### Deliverables & Reproducible Files

- 📄 [**Calculation Memorial (PDF, 30 pages — Calculation Sheets 0–10, OMML Equations & Annex A BOM)**](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf)
- 📝 [**Calculation Memorial (Word `.docx` with native Office Math)**](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.docx)
- 📐 [**ISO 1219-1 Schematic — A3 Vector PDF**](./reports/Esquema_hidraulico_Desbastador_florestal_70cm.pdf) · [**SVG**](./reports/Esquema_hidraulico_Desbastador_florestal_70cm.svg)
- 📊 [**Commercial Component List & Specifications (Excel `.xlsx`, 7 tabs)**](./reports/Lista_de_componentes_Projeto_hidraulico_Desbastador_florestal.xlsx)
- 📓 [**Executed Calculation Notebook (`.ipynb`)**](./projeto_hidraulico_desbastador.ipynb) · [**JSON Data Contract**](./projeto_hidraulico_desbastador_resultados.json)

---

## Memorial de Cálculo Passo a Passo (Da Potência de Corte à Seleção Justificada de Todos os Componentes)

> Todo o dimensionamento abaixo segue a ordem física de engenharia (**da carga para a fonte**): parte-se exclusivamente dos **requisitos do implemento, do processo de desbaste florestal e do ambiente de operação** (sem assumir nenhum componente pronto na entrada) e calcula-se, passo a passo, cada grandeza que origina e justifica a seleção comercial de todos os componentes do circuito (`1.0` a `FL`).

---

### Folha 0 — Requisitos de Entrada do Problema (Implemento, Processo e Ambiente)

Somente entram nesta folha os dados físicos do tambor (CAD V4), os requisitos operacionais do desbaste florestal, as condições climáticas/elétricas do equipamento e as propriedades físicas do óleo hidráulico escolhido para a janela térmica tropical. **Nenhum componente comercial (bomba, motor, comando, trocador, filtro ou mangueira) é pré-assumido aqui — todos são calculados e justificados nas folhas seguintes.**

| Grupo | Parâmetro | Símbolo | Valor | Unidade | Origem |
|---|---|---:|---:|:---:|---|
| **Tambor (CAD V4)** | Largura útil de corte / tubo central | $L_{\text{útil}}$ / $L_t$ | 700 / 717 | mm | Geometria CAD V4 |
| **Tambor (CAD V4)** | Diâmetro efetivo na ponta dos dentes | $D_{\text{corte}}$ | 390,0 | mm | Geometria CAD V4 |
| **Tambor (CAD V4)** | Número de dentes fixos de corte | $z$ | 13 | un | Geometria CAD V4 |
| **Tambor (CAD V4)** | Massa específica do aço estrutural | $\rho_{\text{aço}}$ | 7850 | kg/m³ | Propriedade do material |
| **Processo florestal** | Janela de velocidade tangencial de corte | $v_{\text{ponta,req}}$ | 35 a 45 (alvo ~40) | m/s | Literatura de trituração florestal |
| **Processo florestal** | Energia específica de picagem (biomassa verde) | $e_c$ | 22,0 | MJ/m³ | Biomassa/galhos Ø30–60 mm (ASABE/Renius) |
| **Processo florestal** | Taxa contínua alvo de remoção de biomassa | $\dot{V}_{\text{corte}}$ | $2{,}67 \times 10^{-4}$ (0,96) | m³/s (m³/h) | Classe compacta ~9,7 kW/m |
| **Processo florestal** | Torque de arrasto em vazio (mancais + ventilação) | $T_{\text{vazio}}$ | 4,57 | N·m | Mancais SKF 32008 X + arrasto aerodinâmico |
| **Processo florestal** | Torque resistente conservador (partida / roda-livre) | $T_{\text{res}}$ | 6,50 | N·m | Envelope de partida e desaceleração |
| **Ambiente e instalação** | Temperatura ambiente máxima de operação | $T_{\text{ar}}$ | 35,0 | °C | Condição de campo (Brasil) |
| **Ambiente e instalação** | Temperatura máxima contínua admissível do óleo | $T_{\text{óleo,máx}}$ | 60,0 | °C | Vida útil de vedações e oxidação do óleo |
| **Ambiente e instalação** | Temperatura de partida a frio (manhã / inverno) | $T_{\text{frio}}$ | 10,0 | °C | Verificação de cavitação e dreno a frio |
| **Ambiente e instalação** | Fator de margem para obstrução por poeira florestal | $f_{\text{suj}}$ | 1,25 | – | Operação em sub-bosque / serragem |
| **Ambiente e instalação** | Tensão elétrica de bordo da máquina | $V_{\text{el}}$ | 12 | VDC | Bateria / alternador da unidade motriz |
| **Ambiente e instalação** | Comprimentos de trajeto (sucção / P / T / dreno) | $L_{\text{linhas}}$ | 1,2 / 4,5 / 5,5 / 3,5 | m | Layout chassi–braço–implemento |
| **Ambiente e instalação** | Altura mínima do nível do tanque acima do motor | $\Delta z$ | $\ge +0{,}30$ | m | Requisito de instalação anti-cavitação |
| **Fluido (`FL`)** | Óleo mineral HVLP `ISO VG 46` (DIN 51524-3, $IV \ge 140$) | $\rho_{\text{ol}}$ / $\nu_{55}$ / $\nu_{10}$ | 868 / 26,0 / 230,0 | kg/m³ · cSt | Escolhido p/ 15–35 cSt @ 55 °C e < 460 cSt @ 10 °C |

> **Por que `HVLP ISO VG 46` (`FL` — `Shell Tellus S2 VX 46` / `Mobil DTE 10`)?** Para operar entre $10\ ^\circ\text{C}$ (partida a frio) e $55\text{–}60\ ^\circ\text{C}$ (regime contínuo em clima de $35\ ^\circ\text{C}$), um óleo `ISO VG 32` cairia abaixo da faixa ideal de lubrificação em alta temperatura ($\sim 18\text{ cSt}$ a $60\ ^\circ\text{C}$), enquanto um `ISO VG 68` elevaria a viscosidade a frio acima de $400\text{ cSt}$ e sobrecarregaria o dreno $L$ e o atuador PVE. O **`HVLP ISO VG 46`** ($IV \ge 140$) mantém $26\text{ cSt}$ a $55\ ^\circ\text{C}$ (no centro da faixa ótima $15\text{–}35\text{ cSt}$) e apenas $230\text{ cSt}$ a $10\ ^\circ\text{C}$ (metade do limite de $460\text{ cSt}$ do atuador eletro-hidráulico).

---

### Folha 1 — Potência de Corte Requerida, Cinemática e Inércia do Tambor (CAD V4)

#### Passo 1.1 — Rotação requerida no tambor pela janela de velocidade de corte

Para cisalhar e triturar vegetação fibrosa e galhos lenhosos sem embuchar o rotor, desbastadores florestais de dentes fixos exigem velocidade tangencial na ponta do dente entre $35$ e $45\text{ m/s}$ (alvo de projeto próximo a $40\text{ m/s}$). Com $D_{\text{corte}} = 0{,}390\text{ m}$:

$$
n_{\text{rolo,req}} = \frac{60\,v_{\text{ponta}}}{\pi\,D_{\text{corte}}} \implies n_{\text{mín}} = \frac{60 \times 35}{\pi \times 0.390} = 1714 \ \text{rpm}, \qquad n_{\text{máx}} = \frac{60 \times 45}{\pi \times 0.390} = 2204 \ \text{rpm} \qquad \text{(1.1)}
$$

Adotando a rotação operacional de regime $n_{\text{rolo}} = 1935\text{ rpm}$ ($\omega_{\text{rolo}} = \frac{2\pi \times 1935}{60} = 202{,}60\text{ rad/s}$), a velocidade na ponta do dente fica em $39{,}51\text{ m/s}$ — centrada na janela ideal de corte.

#### Passo 1.2 — Cálculo da potência de corte e torque requerido no tambor

A potência mecânica exigida no eixo do tambor é a soma da **potência parasita em vazio** (atrito nos mancais de rolos cônicos `SKF 32008 X` + ventilação aerodinâmica dos 13 dentes a $39{,}5\text{ m/s}$) com a **potência útil de trituração da biomassa** (produto da energia específica de picagem $e_c = 22\text{ MJ/m}^3$ pela taxa volumétrica contínua de remoção $\dot{V}_{\text{corte}} = 2{,}67 \times 10^{-4}\text{ m}^3/\text{s} \approx 0{,}96\text{ m}^3/\text{h}$):

$$
P_{\text{vazio}} = \frac{T_{\text{vazio}}\,\omega_{\text{rolo}}}{1000} = \frac{4.57 \times 202.60}{1000} = 0.93 \ \text{kW} \qquad \text{(1.2)}
$$

$$
P_{\text{corte,útil}} = e_c\,\dot{V}_{\text{corte}} = (22.0 \times 10^3) \times (2.67 \times 10^{-4}) = 5.88 \ \text{kW} \qquad \text{(1.3)}
$$

$$
P_{\text{rolo,req}} = P_{\text{corte,útil}} + P_{\text{vazio}} = 5.88 + 0.93 = 6.81 \ \text{kW} \quad \left(\frac{6.81}{0.70} = 9.73 \ \text{kW/m de largura útil}\right) \qquad \text{(1.4)}
$$

Dessa potência de corte derivam diretamente o **torque contínuo requerido no eixo do tambor** e a **força tangencial média na ponta do dente** ($R_{\text{corte}} = 0{,}195\text{ m}$):

$$
T_{\text{rolo,req}} = \frac{1000\,P_{\text{rolo,req}}}{\omega_{\text{rolo}}} = \frac{6810}{202.60} = 33.61 \ \text{N}\cdot\text{m}, \qquad F_{t,\text{dente}} = \frac{T_{\text{rolo,req}}}{R_{\text{corte}}} = \frac{33.61}{0.195} = 172.4 \ \text{N} \qquad \text{(1.5)}
$$

Em **pico de corte** (entrada em galhos mais densos até o limite do alívio hidráulico, $+13{,}1\%$ sobre o contínuo), o tambor entrega $P_{\text{rolo,pico}} = 7{,}70\text{ kW}$, $T_{\text{rolo,pico}} = 38{,}01\text{ N}\cdot\text{m}$ e $F_{t,\text{pico}} = 194{,}9\text{ N}$.

#### Passo 1.3 — Massa rotativa, momento de inércia polar e energia cinética de volante

A partir das 54 peças do conjunto rotativo CAD V4 (`7.2`), calcula-se a massa rotativa ($56{,}71\text{ kg}$) e o momento de inércia polar $J_{\text{tot}} = 0{,}60748\text{ kg}\cdot\text{m}^2$ pelo modelo de cilindros ocos e teorema dos eixos paralelos:

$$
m = \rho\,\pi\,(r_e^2 - r_i^2)\,L, \qquad J_{\text{cil}} = \frac{1}{2}\,m\,(r_e^2 + r_i^2), \qquad J_{\text{exc}} = m_k\,r_{CG,k}^2 \qquad \text{(1.6)}
$$

$$
J_{\text{tot}} = \sum_{k} J_k = 0.60748 \ \text{kg}\cdot\text{m}^2 \implies E_k = \frac{1}{2}\,J_{\text{tot}}\,\omega_{\text{rolo}}^2 = \frac{0.60748 \times 202.60^2}{2000} = 12.47 \ \text{kJ} \qquad \text{(1.7)}
$$

> **Efeito volante no impacto:** ao encontrar um galho espesso, uma queda transitória de apenas $15\%$ na rotação do tambor libera $\Delta E_k = 12{,}47 \times (1 - 0{,}85^2) = 3{,}46\text{ kJ}$. Se absorvida em $0{,}1\text{ s}$, isso equivale a um pico instantâneo de $34{,}6\text{ kW}$ disponíveis diretamente na ponta do dente sem estolar o circuito hidráulico — razão pela qual manter alta rotação ($39{,}5\text{ m/s}$) é decisivo.

| Subconjunto rotativo (`Item 7.2`) | Geometria principal | Qtd | Massa [kg] | Inércia J [kg·m²] |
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

### Folha 2 — Transmissão por Correias e Dimensionamento do Motor Hidráulico (Itens `7.1` e `7.0`)

#### Passo 2.1 — Dimensionamento da relação de transmissão e retropropagação para o eixo do motor (`Item 7.1`)

O acionamento por correias em V é obrigatório para isolar choques mecânicos do tambor e absorver impactos por escorregamento controlado em travamentos severos. Como o diâmetro mínimo normativo de polia para correia perfil B/BX é $D_{1,\text{mín}} = 125\text{ mm}$ (catálogo Gates / Shigley Cap. 17) e o rotor CAD V4 já incorpora a polia movida de $D_2 = 160\text{ mm}$, adota-se a polia motora $D_1 = 140\text{ mm}$ (redução $i = D_2/D_1 = 160/140 = 1{,}143$, rendimento $\eta_{\text{corr}} = 0{,}96$).

Retropropagando a potência e o torque de corte (Folha 1) para o eixo do motor hidráulico:

$$
P_{m,\text{eixo}} = \frac{P_{\text{rolo,req}}}{\eta_{\text{corr}}} = \frac{6.81}{0.96} = 7.09 \ \text{kW}, \qquad n_{m,\text{req}} = n_{\text{rolo}}\,i = 1934.7 \times 1.143 = 2211 \ \text{rpm} \qquad \text{(2.1)}
$$

$$
T_{m,\text{req}} = \frac{T_{\text{rolo,req}}}{i\,\eta_{\text{corr}}} = \frac{33.61}{1.143 \times 0.96} = 30.64 \ \text{N}\cdot\text{m} \qquad \left(T_{m,\text{pico}} = \frac{38.01}{1.143 \times 0.96} = 34.65 \ \text{N}\cdot\text{m}\right) \qquad \text{(2.2)}
$$

#### Passo 2.2 — Cálculo do deslocamento e vazão requeridos do motor hidráulico (`Item 7.0`)

Para sistemas móveis industriais de porte compacto com componentes de engrenagens Grupo 2 (limite contínuo comercial de $210\text{ bar}$), define-se a pressão de corte contínuo em $p_P = 170\text{ bar}$ — preservando margem para o início do alívio ($190\text{ bar}$) e abertura plena ($200\text{ bar}$, Folha 4) abaixo de $210\text{ bar}$. Descontando a perda total do circuito de pressão, comando proporcional, manifold e retorno ($\Delta p_{\text{circ}} = 17{,}22\text{ bar}$, calculada em detalhes nas Folhas 4 e 5), o diferencial útil disponível no motor é $\Delta p_m = 170{,}00 - 17{,}22 = 152{,}78\text{ bar}$.

Com eficiências típicas de motor de engrenagens externas de alta rotação ($\eta_{v,m} = 0{,}92$, $\eta_{hm,m} = 0{,}90$), calcula-se o **deslocamento volumétrico necessário** e a **vazão útil requerida no motor**:

$$
V_{D,m,\text{calc}} = \frac{20\pi\,T_{m,\text{req}}}{\Delta p_m\,\eta_{hm,m}} = \frac{20\pi \times 30.64}{152.78 \times 0.90} = 14.00 \ \text{cm}^3/\text{rev} \qquad \text{(2.3)}
$$

$$
Q_{m,\text{req}} = \frac{V_{D,m}\,n_{m,\text{req}}}{1000\,\eta_{v,m}} = \frac{14.0 \times 2211}{1000 \times 0.92} = 33.65 \ \text{L/min} \qquad \text{(2.4)}
$$

#### Passo 2.3 — Justificativa da seleção do motor (`7.0`) e verificação mecânica das correias e carga radial (`7.1`)

- **Por que NÃO manter o motor orbital `Hybel H-OMS 80` do CAD anterior?** Pelo catálogo real **Hybel Motores Orbitais (p. 32)**, o `H-OMS 80` tem $V_D = 80{,}5\text{ cm}^3/\text{rev}$ e limite de $810\text{ rpm}$. Com a vazão disponível, gira a apenas $404\text{ rpm}$ ($808\text{ rpm}$ no tambor mesmo usando multiplicação 2:1 `Ø160 → Ø80 mm` que viola o $D_{\text{mín}} = 125\text{ mm}$ da correia B), entregando apenas $16{,}5\text{ m/s}$ e $2{,}17\text{ kJ}$ — reprovando o requisito de corte florestal ($35\text{–}45\text{ m/s}$).
- **Por que motor de engrenagens `14,0 cm³` (`Casappa PLM20.14` / `Rexroth AZMF-1X-014`) em vez de pistões axiais `14 cm³`?** O motor de pistões axiais custa $3\text{–}4\times$ mais e ganha apenas $+1{,}3\text{ m/s}$ ($40{,}8$ vs $39{,}5\text{ m/s}$). O motor de engrenagens externas Gr. 2 de $14{,}0\text{ cm}^3/\text{rev}$ atinge exatamente a rotação/torque calculados, suporta $n_{\text{máx}} = 3.500\text{ rpm}$ e $p_{\text{pico}} = 250\text{ bar}$, e aceita operação em vazio do governador ($3.600\text{ rpm}$ no motor térmico) com ampla folga:

$$
n_{m,\text{vazio}}(3600\text{ rpm}) = \frac{1000 \times (37.43 - 1.70) \times 0.92}{14.0} = 2348 \ \text{rpm} \le 3500 \ \text{rpm} \qquad \text{(2.5)}
$$

- **Verificação da correia em V (`2× BX` / `3× 3VX`) e obrigatoriedade do *outboard bearing* (Shigley Cap. 17):** com $D_1 = 140\text{ mm}$ e razão de tração conservadora $k_T = F_1/F_2 = 5{,}0$:

$$
v_c = \frac{\pi \times 140 \times 2211}{60000} = 16.21 \ \text{m/s}, \qquad F_t = \frac{2000 \times 30.64}{140} = 437.7 \ \text{N} \qquad \text{(2.6)}
$$

$$
F_{r,\text{cont}} = F_t\,\frac{k_T + 1}{k_T - 1} = 1.5 \times 437.7 = 656.5 \ \text{N}, \qquad F_{r,\text{pico}} = 1.5 \times \frac{2000 \times 34.65}{140} = 742.5 \ \text{N} \qquad \text{(2.7)}
$$

A $16{,}2\text{ m/s}$ em polia $\varnothing 140\text{ mm}$, duas correias dentadas **`2× BX`** transmitem $\sim 8{,}6\text{ kW}$ ($FS = 1{,}21 \ge 1{,}0$ sobre $7{,}09\text{ kW}$). Como a carga radial de $657\text{ a }743\text{ N}$ desgastaria rapidamente as buchas hidrodinâmicas internas de um motor de engrenagens comum, é **obrigatório especificar o motor `7.0` com mancal frontal reforçado (*outboard bearing*, $F_{r,\text{adm}} \approx 2.500\text{ N}$)** e **dreno externo de carcaça `L`** ($p_{L,\text{máx}} \le 2{,}0\text{ bar}$) para proteger o retentor do eixo.

| Parâmetro (@ 33,65 L/min úteis, 170 bar) | Hybel H-OMS 80 (CAD) | Engren. 14 cm³ (Adotado) | Pistões 14 cm³ (Opt.) |
|---|---:|---:|---:|
| Deslocamento [cm³/rev] | 80,5 | 14,0 | 14,0 |
| Relação de polias (mov./mot.) | 0,500 | 1,143 | 1,143 |
| Rotação no motor [rpm] | 404 | 2211 | 2283 |
| Rotação no tambor [rpm] | 808 | 1935 | 1998 |
| Velocidade na ponta do dente [m/s] | 16,5 *(reprova)* | **39,5** | 40,8 |
| Energia cinética do rotor [kJ] | 2,17 | **12,47** | 13,29 |
| Torque contínuo no tambor [N·m] | 82,9 | **33,6** | 34,7 |
| Potência útil no tambor [kW] | 7,01 | **6,81** | 7,27 |
| Rendimento global [%] | 59,2 | **57,6** | 61,4 |
| Calor rejeitado ao óleo [kW] | 4,53 | **4,74** | 4,26 |

![Comparação de Arquiteturas de Motor](./images/02_arquiteturas_motor.png)

---

### Folha 3 — Dimensionamento da Bomba, Acoplamento e Motor a Combustão (Itens `3.0`, `2.1` e `2.0`)

#### Passo 3.1 — Vazão total requerida e deslocamento calculado da bomba (`Item 3.0`)

O comando proporcional eletro-hidráulico Danfoss PVG 32 com atuador PVEH (selecionado na Folha 4) consome vazão piloto contínua de $Q_{\text{pil,PVP}} = 1{,}00\text{ L/min}$ na redutora piloto do módulo PVP (Cat. PVG 32 p. 14) mais $Q_{\text{pil,PVEH}} = 0{,}70\text{ L/min}$ no atuador PVEH (Cat. PVE p. 32), totalizando $Q_{\text{pil}} = 1{,}70\text{ L/min}$. Somando à vazão útil exigida pelo motor ($33{,}65\text{ L/min}$), obtém-se a vazão real obrigatória da bomba e, para rotação nominal industrial de $n_E = 3.400\text{ rpm}$ (ponto de trabalho na curva SAE J1940 abaixo dos $3.600\text{ rpm}$ em vazio) e $\eta_{v,P} = 0{,}92$, o **deslocamento calculado da bomba**:

$$
Q_{P,\text{req}} = Q_{m,\text{req}} + Q_{\text{pil}} = 33.65 + 1.70 = 35.35 \ \text{L/min} \qquad \text{(3.1)}
$$

$$
V_{D,P,\text{calc}} = \frac{1000\,Q_{P,\text{req}}}{n_E\,\eta_{v,P}} = \frac{1000 \times 35.35}{3400 \times 0.92} = 11.30 \ \text{cm}^3/\text{rev} \qquad \text{(3.2)}
$$

- **Justificativa da seleção da bomba (`3.0` — `Casappa PLP20.11,2` / `Rexroth AZPF-1X-011`, $11{,}3\text{ cm}^3/\text{rev}$, flange SAE-A 2 furos, $p_{\text{cont}} \ge 210\text{ bar}$):** como o tambor florestal trabalha em rotação contínua constante durante todo o corte, uma **bomba fixa de engrenagens externas Gr. 2** associada ao comando *open-centre* PVG 32 entrega exatamente $35{,}35\text{ L/min}$ com **custo $3\text{–}4\times$ menor**, maior tolerância a choque e manutenção mais simples que uma bomba de pistões variáveis LS ou uma transmissão hidrostática em circuito fechado (Vacca & Franzoni §16.2).

#### Passo 3.2 — Potência hidráulica, no eixo e dimensionamento do motor a combustão (`Item 2.0`)

Com $\eta_{v,P} = 0{,}92$, $\eta_{hm,P} = 0{,}92$ ($\eta_{t,P} = 0{,}8464$) e acoplamento elástico $\eta_{\text{ac}} = 0{,}98$, calcula-se a demanda no eixo do motor térmico nos três patamares de pressão — **corte contínuo ($170\text{ bar}$)**, **início do alívio PVP ($190\text{ bar}$)** e **abertura plena do alívio PVP ($200\text{ bar}$, somando a sobrepressão real de $+10\text{ bar}$ da curva `157-83.10`, Cat. PVG 32 p. 36)**:

$$
P_{\text{hid}}(170) = \frac{35.35 \times 170}{600} = 10.01 \ \text{kW}, \qquad P_{\text{eixo}}(170) = \frac{10.01}{0.92 \times 0.92} = 11.83 \ \text{kW}, \qquad P_E(170) = \frac{11.83}{0.98} = 12.07 \ \text{kW} \qquad \text{(3.3)}
$$

$$
P_E(190\text{ bar}) = 13.49 \ \text{kW}, \qquad P_{E,\text{plena}}(200\text{ bar}) = \frac{35.35 \times 200}{600 \times 0.8464 \times 0.98} = 14.20 \ \text{kW} \qquad \text{(3.4)}
$$

Aplicando o fator de serviço contínuo de motores a gasolina industriais refrigerados a ar ($k_{\text{cont}} = 0{,}85$, SAE J1940), a potência bruta mínima necessária para impedir *stall* mesmo na abertura plena do alívio ($200\text{ bar}$) é:

$$
P_{E,\text{bruta,mín}} = \frac{P_{E,\text{plena}}}{k_{\text{cont}}} = \frac{14.20}{0.85} = 16.71 \ \text{kW} \ (22.4 \ \text{hp}) \qquad \text{(3.5)}
$$

- **Justificativa da seleção do motor térmico (`2.0` — `Briggs & Stratton 24,0 HP`, curva bruta SAE J1940):** entrega $17{,}40\text{ kW}$ brutos a $3.400\text{ rpm}$ ($P_{E,\text{cont}} = 0{,}85 \times 17{,}40 = 14{,}79\text{ kW}$ contínuos), sendo a primeira classe comercial que supera os $16{,}71\text{ kW}$ brutos requeridos. Resulta em **$18{,}4\%$ de reserva contínua** a $170\text{ bar}$ ($12{,}07 \le 13{,}31\text{ kW}$), $8{,}8\%$ no início do alívio ($190\text{ bar}$) e **$4{,}0\%$ de folga sem *stall*** mesmo na abertura plena ($200\text{ bar}$).

#### Passo 3.3 — Dimensionamento e justificativa do acoplamento elástico (`Item 2.1`)

O torque transmitido no eixo da bomba e o torque equivalente de seleção (fator de serviço $K_S = 1{,}5$ para motor bicilíndrico a combustão) valem:

$$
T_{\text{eixo,cont}} = \frac{11.83 \times 9549}{3400} = 33.2 \ \text{N}\cdot\text{m}, \qquad T_{\text{eixo,plena}} = \frac{13.92 \times 9549}{3400} = 39.1 \ \text{N}\cdot\text{m} \implies T_{\text{eq}} = 1.5 \times 39.1 = 58.6 \ \text{N}\cdot\text{m} \qquad \text{(3.6)}
$$

- **Justificativa (`2.1` — `KTR Rotex 24/28` elastômero `98 ShA` + campana `SAE-A`):** o `Rotex 24 98 ShA` possui torque nominal $T_{KN} = 60\text{ N}\cdot\text{m} \ge 58{,}6\text{ N}\cdot\text{m}$ e pico $T_{K\max} = 120\text{ N}\cdot\text{m}$, absorvendo vibrações torcionais do motor V-twin e garantindo alinhamento coaxial rígido com a bomba via campana SAE-A 2 furos.

---

### Folha 4 — Dinâmica Inercial, Comando Danfoss PVG 32 + PVE (Itens `4.0` e `5.1`–`5.10`) e Manifold do Motor (Itens `6.0`–`6.2`)

#### Passo 4.1 — Tempo mínimo físico de partida e justificativa do atuador `PVEH 157B4092`

Para acelerar o tambor ($J = 0{,}60748\text{ kg}\cdot\text{m}^2$) de $0$ a $1.935\text{ rpm}$ ($\omega = 202{,}60\text{ rad/s}$) vencendo o torque resistente conservador $T_{\text{res}} = 6{,}50\text{ N}\cdot\text{m}$ sem exceder o torque de alívio ($T_{\text{rolo,pico}} = 38{,}01\text{ N}\cdot\text{m} \implies T_{\text{liq,pico}} = 31{,}51\text{ N}\cdot\text{m}$):

$$
t_{\text{part,mín}} = \frac{J_{\text{tot}}\,\omega_{\text{rolo}}}{T_{\text{rolo,pico}} - T_{\text{res}}} = \frac{0.60748 \times 202.60}{38.01 - 6.50} = 3.91 \ \text{s} \qquad \text{(4.1)}
$$

Aplicando o critério de rampa suave $t_{\text{rampa}} \ge 1{,}2 \times t_{\text{part,mín}} = 4{,}69\text{ s}$, especifica-se $t_{\text{rampa}} = 5{,}0\text{ s}$, reduzindo a pressão média de aceleração abaixo do alívio:

$$
T_{\text{rolo,rampa}} = \frac{0.60748 \times 202.60}{5.0} + 6.50 = 31.12 \ \text{N}\cdot\text{m} \implies p_{\text{part}} = 158.6 \ \text{bar} \le 190 \ \text{bar} \qquad \text{(4.2)}
$$

- **Por que `PVEH 157B4092` (Deutsch IP67, erro ativo) em vez de `PVEO-R`?** Pelo **Cat. Danfoss PVE Series 4 (p. 16 e 34)**, o `PVEO-R` só possui rampa hidráulica fixa de $0{,}35\text{ s}$ (mais de $11\times$ mais rápida que o limite físico de $3{,}91\text{ s}$, forçando a bomba a despejar em alívio por quase $4\text{ s}$) e **não possui monitoramento de falhas**. O **`PVEH 157B4092`** opera em $11\text{–}32\text{ VDC}$ (compatível com $12\text{ VDC}$), tem proteção **IP 67** florestal (p. 33), desliga a ponte de solenoides em $500\text{ ms}$ sob falha e executa a rampa eletrônica programável de $5{,}0\text{ s}$ (acompanhado do chicote original **`11007498`** DT06-4S 4 m resistente a óleo, p. 49).

#### Passo 4.2 — Parada em roda-livre, anti-cavitação no pior caso ($Q_P = 0$) e justificativa do Manifold no motor (`6.0`–`6.2`)

Ao cortar o comando, o tambor desacelera livremente pelos $6{,}5\text{ N}\cdot\text{m}$ de arrasto durante:

$$
t_{\text{roda}} = \frac{J_{\text{tot}}\,\omega_{\text{rolo}}}{T_{\text{res}}} = \frac{0.60748 \times 202.60}{6.50} = 18.9 \ \text{s} \qquad \text{(4.3)}
$$

Durante esses $18{,}9\text{ s}$, o motor `7.0` atua como bomba puxando $33{,}65\text{ L/min}$ na porta $A$. Pelo gráfico **`157-203.10` (Cat. Danfoss PVG 32 p. 43)**, o centro aberto do carretel `PVBS` é **estrangulado** ($\Delta p \approx 110\text{ bar}$ a $35\text{ L/min}$), e as válvulas `PVLP` internas no bloco perdem $\approx 3{,}5\text{ bar}$ além de ficarem a $4{,}5\text{ m}$ do motor — o que causaria cavitação destrutiva instantânea.

Por isso, monta-se o **bloco manifold dedicado (`6.0`) diretamente nas portas do motor**, com a **retenção anti-cavitação de ultrabaixa abertura `Sun Hydraulics CXFA-XBN` (`6.1`, $0{,}07\text{ bar}$, $\ge 60\text{ L/min}$)**. Mesmo no pior cenário possível — **motor térmico desligado abruptamente ($Q_P = 0$)** — com o nível mínimo do reservatório instalado $\Delta z = +0{,}30\text{ m}$ acima do motor ($\Delta p_{\text{hidrost}} = \rho g \Delta z = 0{,}026\text{ bar}$), a pressão absoluta na sucção do motor permanece acima do limite anti-cavitação de $0{,}80\text{ bar abs}$:

$$
p_{\text{suc,mot}}(Q_P = 0) = p_{\text{atm}} + \rho g \Delta z - \Delta p_{\text{CXFA}} - \Delta p_{\text{malha}} = 1.013 + 0.026 - 0.070 - 0.080 = 0.889 \ \text{bar abs} \ge 0.80 \ \text{bar abs} \qquad \text{(4.4)}
$$

Em parada normal com motor térmico ligado (*standby* a $15\text{ bar}$ no PVP), o retorno pressurizado eleva essa margem para $2{,}36\text{ bar abs}$. Para picos de travamento instantâneo no dente, a **válvula de choque cross-port `Sun RPEC-LAN` (`6.2`, ajustada em $215\text{ bar}$)** fecha a **escada coordenada de pressões** sem conflito entre nenhuma válvula:

- `Sun CXFA-XBN 0,07 bar` < By-pass filtro `1,75 bar` < Limite dreno L `2,0 bar` < By-pass trocador `3,0 bar` < **Trabalho contínuo `170 bar`** < **Alívio PVP início `190 bar`** < **Abertura plena PVP `200 bar`** < **Choque cross-port `Sun RPEC 215 bar`** < **Backup `2× PVLP 230 bar`** < **Pico motor `250 bar`** < **Limite `PVG 32 (PVS) 300 bar`**.

#### Passo 4.3 — Justificativa do Carretel D (`157B7123`) vs Carretel C (`157B7122`) e tabela dos 10 códigos PVG 32

Pelo gráfico **`157-97.10` (Cat. Danfoss PVG 32 p. 43)**, na vazão de retorno de $32{,}65\text{ L/min}$, o Carretel tamanho C (`157B7122`, $40\text{ L/min}$) impõe $\Delta p_{B\to T} = 4{,}5\text{ bar}$, enquanto o **Carretel tamanho D (`157B7123`, $65\text{ L/min}$)** reduz essa perda para $2{,}2\text{ bar}$, economizando potência contínua transformada diretamente em calor:

$$
\Delta \Phi_{B\to T} = \frac{Q_{\text{ret}}\,(4.5 - 2.2)}{600} = \frac{32.65 \times 2.3}{600} = 0.125 \ \text{kW economizados continuamente no óleo} \qquad \text{(4.5)}
$$

| Pos. | Módulo Danfoss PVG 32 / PVE | Código | Portas / Interface | Qtd | Catálogo | Justificativa técnica |
|:---:|---|:---:|---|:---:|---|---|
| 5.1 | PVP — Entrada open-centre c/ piloto PVE e porta PVPX | `157B5012` | P=G1/2, T=G3/4, LS/M=G1/4 | 1 | Danfoss 520L0344 p.26 | Obrigatório para bomba fixa ($11{,}3\text{ cm}^3$); integra alívio principal ($190\text{ bar}$), redutora piloto PVE ($13{,}5\text{ bar}$) e cavidade PVPX. |
| 5.2 | PVPX — Válvula elétrica de descarga LS (NO — fail-safe) | `157B4236 (12 VDC)` | Montada no PVP | 1 | Danfoss 520L0344 p.13, 35 | Normalmente aberta (12 VDC): botão de emergência, corte elétrico ou alarme `TT1` alivia LS em $< 0{,}3\text{ s}$ e derruba P para *standby* ($15\text{ bar}$). |
| 5.3 | PVB — Módulo básico compensado amortecido + LSA/B + aloj. PVLP | `157B6238` | A/B = G1/2 | 1 | Danfoss 520L0344 p.7, 30 | Compensador amortecido para alta inércia; rampa proporcional independente de carga, modular p/ futuras seções e limitação $LS_{A/B}$ de baixo calor. |
| 5.4 | PVBS — Carretel FC padrão, tam. D (65 L/min), centro aberto estrang. | `157B7123` | Interno PVB c/ shuttle | 1 | Danfoss 520L0344 p.43, 67 | Tam. D reduz $\Delta p_{B\to T}$ de $4{,}5$ para $2{,}2\text{ bar}$ vs tam. C (`157B7122`), economizando $0{,}125\text{ kW}$ contínuos. |
| 5.5 | PVLP — Válvulas de choque e sucção backup (portas A e B — 230 bar) | `157B2230` | Cavidades A e B do PVB | 2 | Danfoss 520L0344 p.33, 44 | Redundância secundária no bloco acima do cross-port do motor ($215\text{ bar}$) e abaixo do pico do motor ($250\text{ bar}$). |
| 5.6 | PVEH — Atuador proporcional eletro-hidráulico, erro ativo, Deutsch IP67 | `157B4092` | Deutsch 4 pinos · 11–32 VDC | 1 | Danfoss PVE p.16, 33, 47 | Monitoramento ativo (desliga ponte em $500\text{ ms}$), IP67 florestal, $11\text{–}32\text{ VDC}$; executa rampa de $5{,}0\text{ s}$ (`PVEO-R` só dá $0{,}35\text{ s}$). |
| 5.7 | Cabo elétrico Deutsch 4 pinos (4 m, resistente a óleo) | `11007498` | DT06-4S (4 m) | 1 | Danfoss PVE p.49 | Chicote original selado IP67 resistente a óleo mineral e vibração florestal. |
| 5.8 | PVM — Acionamento mecânico c/ parafusos limitadores individuais A/B | `157B3171` | Alavanca 22,5° | 1 | Danfoss 520L0344 p.31 | Obrigatório no lado oposto ao PVE; permite ajuste fino mecânico da vazão máxima e testes manuais em bancada. |
| 5.9 | PVS — Placa final sem conexões (até 300 bar contínuos) | `157B2000` | Sem portas | 1 | Danfoss 520L0344 p.34 | Suporta $300\text{ bar}$ contínuos (folga de $100\text{ bar}$ sobre abertura plena do PVP em $200\text{ bar}$). |
| 5.10 | PVAS — Kit de montagem (tirantes + vedações para 1 PVB) | `157B8001` | 1 seção PVB | 1 | Danfoss 520L0344 p.34 | Fechamento estrutural calibrado do bloco `PVP + 1× PVB + PVS`. |

![Escada de Pressões do Circuito](./images/03_escada_pressoes.png)

---

### Folha 5 — Dimensionamento das 4 Linhas Hidráulicas (Diâmetro Mínimo, Quente e Frio) e Conexões Parker Seal-Lok

#### Passo 5.1 — Cálculo do diâmetro interno mínimo e seleção normativa de cada mangueira

Com as vazões definidas pelo balanço de massa ($Q_P = 35{,}35\text{ L/min}$, vazão de fuga interna do motor $Q_{\text{dreno}} = Q_m (1 - \eta_{v,m}) = 33{,}65 \times 0{,}08 = 2{,}69\text{ L/min}$ e retorno principal $Q_{\text{ret}} = Q_P - Q_{\text{dreno}} = 32{,}65\text{ L/min}$), calcula-se primeiro o **diâmetro interno mínimo** exigido pela velocidade limite normativa (Fialho Tab. 4.2 / Bosch Rexroth Vol. 3):

$$
d_{\text{mín}} = \sqrt{\frac{4\,Q}{60000\,\pi\,v_{\text{lim}}}} \times 1000 \quad [\text{mm}] \qquad \text{(5.1)}
$$

- **Sucção ($v_{\text{lim}} = 1{,}2\text{ m/s}$):** $d_{\text{mín}} = 25{,}0\text{ mm}$ → seleciona-se **`-20` ($d = 31{,}8\text{ mm}$, `SAE 100R4` espiralada anti-vácuo)** para garantir sucção livre de cavitação mesmo na partida a frio a $10\ ^\circ\text{C}$.
- **Pressão ($v_{\text{lim}} = 5{,}0\text{ m/s}$):** $d_{\text{mín}} = 12{,}2\text{ mm}$ → seleciona-se **`-10` ($d = 15{,}9\text{ mm}$, `EN 853 2SN`)**, cuja pressão de trabalho é $250\text{ bar}$ e pressão de ruptura é $1.000\text{ bar}$ ($FS_{\text{rupt}} = 1000 / 200 = 5{,}0:1 \ge 4:1$ sobre abertura plena do alívio).
- **Retorno ($v_{\text{lim}} = 2{,}5\text{ m/s}$):** $d_{\text{mín}} = 16{,}6\text{ mm}$ → seleciona-se **`-12` ($d = 19{,}0\text{ mm}$, `EN 853 2SN`)**, mantendo baixa contrapressão na porta `T` do PVG 32 ($3{,}48 \le 25\text{ bar}$).
- **Dreno de carcaça `L` ($v_{\text{lim}} = 1{,}0\text{ m/s}$):** $d_{\text{mín}} = 7{,}6\text{ mm}$ → seleciona-se **`-6` ($d = 9{,}5\text{ mm}$, `EN 853 1SN`)** ligada direto ao tanque abaixo do nível do óleo para limitar a contrapressão no retentor a $\le 2{,}0\text{ bar}$ até a $10\ ^\circ\text{C}$.

#### Passo 5.2 — Perdas de carga por Darcy-Weisbach a quente ($55\ ^\circ\text{C}$) e na partida a frio ($10\ ^\circ\text{C}$)

$$
v = \frac{4\,Q}{60000\,\pi\,d^2}, \qquad \Delta p = \left(f\,\frac{L}{d} + \sum K\right)\frac{\rho\,v^2}{2 \times 10^5} \quad [\text{bar}] \qquad \text{(5.2)}
$$

Adota-se $f = 64/Re$ a quente ($55\ ^\circ\text{C}$, $26\text{ cSt}$) e o fator conservador de parede fria $f = 75/Re$ na partida a frio ($10\ ^\circ\text{C}$, $230\text{ cSt}$, $\rho = 885\text{ kg/m}^3$):

| Linha | Q [L/min] | $d_{\text{mín}}$ [mm] | Mangueira selecionada | d [mm] | L [m] | v [m/s] | $v_{\text{lim}}$ | Re (55°C) | $\Delta p$ 55°C [bar] | $\Delta p$ 10°C [bar] |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Sucção (tanque → bomba) | 35,35 | 25,0 | SAE 100R4 (-20) | 31,8 | 1,2 | 0,742 | 1,2 | 907 | 0,010 | 0,071 |
| Pressão (bomba → PVG → motor) | 35,35 | 12,2 | EN 853 2SN (-10) | 15,9 | 4,5 | 2,967 | 5,0 | 1814 | 0,534 | 4,187 |
| Retorno (motor → PVG → tanque) | 32,65 | 16,6 | EN 853 2SN (-12) | 19,0 | 5,5 | 1,920 | 2,5 | 1403 | 0,283 | 2,306 |
| Dreno carcaça (porta L → tanque) | 2,69 | 7,6 | EN 853 1SN (-6) | 9,5 | 3,5 | 0,633 | 1,0 | 231 | 0,182 | 1,878 |

- **Fechamento exato do balanço de pressões (validando o $\Delta p_m$ da Folha 2):**
  - Lado pressão: $\Delta p_P = 0{,}534\text{ (mang.)} + 10{,}00\text{ (PVG } P \to A\text{)} + 1{,}00\text{ (manifold)} = 11{,}53\text{ bar}$.
  - Lado retorno: $\Delta p_T = 2{,}20\text{ (PVG Carretel D } B \to T\text{)} + 0{,}283\text{ (mang.)} + 3{,}20\text{ (trocador + filtro)} = 5{,}69\text{ bar}$.
  - Total de perdas: $\Delta p_{\text{circ}} = 11{,}53 + 5{,}69 = 17{,}22\text{ bar} \implies \Delta p_m = 170{,}00 - 17{,}22 = 152{,}78\text{ bar}$.
- **Verificação de partida a frio ($10\ ^\circ\text{C}$, $230\text{ cSt}$):**
  - Sucção da bomba (descontando $0{,}060\text{ bar}$ na tela `90 µm` a frio): $p_{\text{in,frio}} = 1{,}013 - 0{,}071 - 0{,}060 = 0{,}882\text{ bar abs} \ge 0{,}800\text{ bar abs}$ (sem cavitação).
  - Contrapressão no dreno `L`: $p_{L,\text{frio}} = 1{,}878\text{ bar} \le 2{,}0\text{ bar}$ (retentor protegido).

#### Passo 5.3 — Justificativa das conexões `Parker Seal-Lok ORFS / BSPP-ED` e tomadas `M1/M2`

Roscas cônicas (`NPT` / `BSPT`) sofrem afrouxamento e exsudação de óleo sob vibração severa de desbastadores florestais. Por isso, **100 % das conexões do circuito** são especificadas no padrão **ISO 8434-3 / Parker Seal-Lok ORFS × BSPP-ED** (vedação elastomérica dupla: O-ring frontal face plana + anel perfilado ED na porta do bloco, pressões dinâmicas $414\text{ a }634\text{ bar}$), acrescidas de **2 tomadas de diagnóstico `M1` e `M2` (`10-4 LOHL6G5TP + EMA3`)** atendendo à **ISO 4413** para ajuste de bancada do alívio ($190\text{ bar}$) e choque ($215\text{ bar}$):

| Aplicação | Código Parker | Tipo (ORFS / BSPP-ED) | p din. [bar] | Qtd | Catálogo |
|---|:---:|---|---:|:---:|---|
| PVG 32 porta P (G1/2) → Mangueira -10 | `10F42EDMLO` | ORFS 5/8" × BSPP-ED G1/2 | 414 | 1 | Parker Cat. 4300 p.A15 |
| PVG 32 porta A (G1/2) → Mangueira pressão -10 | `10F42EDMLO` | ORFS 5/8" × BSPP-ED G1/2 | 414 | 1 | Parker Cat. 4300 p.A15 |
| PVG 32 porta B (G1/2) → Mangueira retorno -12 | `12-8F42EDMLO` | ORFS 3/4" × BSPP-ED G1/2 | 414 | 1 | Parker Cat. 4300 p.A15 |
| PVG 32 porta T (G3/4) → Mangueira retorno -12 | `12F42EDMLO` | ORFS 3/4" × BSPP-ED G3/4 | 414 | 1 | Parker Cat. 4300 p.A15 |
| Motor porta L / Tanque (G3/8) → Dreno -6 | `6-6F42EDMLO` | ORFS 3/8" × BSPP-ED G3/8 | 634 | 2 | Parker Cat. 4300 p.A15 |
| Tomada M/LS no módulo PVP (G1/4) | `4-4F42EDMLO` | ORFS 1/4" × BSPP-ED G1/4 | 634 | 1 | Parker Cat. 4300 p.A15 |
| Tomadas de diagnóstico `M1` (bomba) e `M2` (motor) | `10-4 LOHL6G5TP + EMA3` | Tê ORFS -10 c/ porta SAE-4 + bico EMA3 | 414 | 2 | Parker Cat. 4300 p.L5 |

---

### Folha 6 — Casos de Operação (7 Regimes) e Decomposição da Carga Térmica

Pela conservação de energia hidráulica, toda a diferença entre a potência mecânica fornecida no eixo da bomba ($P_{\text{eixo}}$) e a potência mecânica entregue no eixo do motor hidráulico ($P_{m,\text{eixo}}$) converte-se em calor rejeitado ao óleo, decomposto exatamente nos 5 grupos do circuito:

$$
\Phi = P_{\text{eixo}} - P_{m,\text{eixo}} = \Phi_{\text{bomba}} + \Phi_{\text{lin}} + \Phi_{\text{val}} + \Phi_{\text{mot}} + \Phi_{\text{ret}} \qquad \text{(6.1)}
$$

Em **corte contínuo ($170\text{ bar}$)**: $\Phi = 1{,}82\text{ (bomba)} + 0{,}05\text{ (linhas)} + 1{,}21\text{ (PVG 32 + piloto + manifold)} + 1{,}47\text{ (motor)} + 0{,}19\text{ (trocador + filtro)} = 4{,}74\text{ kW}$.

| Caso de operação | $p_P$ [bar] | $\Delta p_m$ [bar] | Q [L/min] | $n_{\text{rolo}}$ [rpm] | $T_{\text{rolo}}$ [N·m] | $P_{\text{eixo}}$ [kW] | $P_E$ [kW] | $P_{\text{rolo}}$ [kW] | $\Phi$ [kW] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Standby PVG (neutro) | 19,0 | 0,0 | 35,35 | 0 | 0,0 | 1,32 | 1,35 | 0,00 | 1,32 |
| Em vazio | 38,0 | 20,8 | 35,35 | 1935 | 4,6 | 2,64 | 2,70 | 0,93 | 1,68 |
| Corte médio | 120,0 | 102,8 | 35,35 | 1935 | 22,6 | 8,35 | 8,52 | 4,58 | 3,58 |
| **Corte contínuo** | **170,0** | **152,8** | **35,35** | **1935** | **33,6** | **11,83** | **12,07** | **6,81** | **4,74** |
| Pico no alívio (190 bar) | 190,0 | 172,8 | 35,35 | 1935 | 38,0 | 13,22 | 13,49 | 7,70 | 5,20 |
| Partida inercial (rampa) | 190,0 | 172,8 | 35,35 | 967 | 38,0 | 13,22 | 13,49 | 3,85 | 9,21 |
| Stall travado (190 bar) | 190,0 | 0,0 | 35,35 | 0 | 0,0 | 13,22 | 13,49 | 0,00 | 13,22 |

![Decomposição do Calor por Componente](./images/04_calor_por_componente.png)

---

### Folha 7 — Balanço Térmico, Trocador Ar-Óleo (`8.0`/`8.1`), Reservatório (`1.0`–`1.4`) e Filtragem (`9.0`)

#### Passo 7.1 — Dimensionamento do reservatório (`Item 1.0`) e dissipação natural

Para hidráulica móvel em circuito aberto com operação contínua, adota-se tempo de residência $\tau \in [1{,}5,\ 2{,}0]\text{ min}$ (desaeração, sedimentação e inércia térmica em *stall*) somado a $15\%$ de câmara de expansão de ar:

$$
V_{\text{tq,útil}} = 65 \ \text{L} \implies \tau_{\text{res}} = \frac{65.0}{35.35} = 1.84 \ \text{min}, \qquad V_{\text{tq,total}} = 1.15 \times 65 \approx 75 \ \text{L}, \qquad V_{\text{carga}} = 65 + 5 = 70 \ \text{L} \qquad \text{(7.1)}
$$

Com área externa efetiva de troca térmica $A_{\text{tq}} = 1{,}08\text{ m}^2$ e coeficiente global em convecção natural $k = 14\text{ W/(m}^2\cdot\text{K)}$ ($UA_{\text{tq}} = 0{,}0151\text{ kW/K}$), o tanque dissipa apenas $\Phi_{\text{tq}} = 0{,}0151 \times (60 - 35) = 0{,}38\text{ kW}$ — comprovando que o **trocador ar-óleo forçado é indispensável**. Constrói-se o reservatório em chapa SAE 1020 de $3{,}0\text{ mm}$ com chicana interna ($2/3$ da altura), retorno mergulhado a $45^\circ$ e bujão magnético.

#### Passo 7.2 — Dimensionamento e seleção do trocador ar-óleo (`8.0` — `ASA 0177 12 VDC`) e by-pass (`8.1`)

Descontando os $0{,}38\text{ kW}$ do reservatório e aplicando o fator de margem $f_{\text{suj}} = 1{,}25$ para poeira/serragem florestal sobre $\Delta T_{\text{proj}} = 60 - 35 = 25\text{ K}$:

$$
\Phi_{\text{troc,req}} = 1.25 \times (4.74 - 0.38) = 5.45 \ \text{kW} \implies P_{01,\text{req}} = \frac{5.45}{25} = 0.218 \ \text{kW/K} \qquad \text{(7.2)}
$$

- **Justificativa da seleção (`8.0` — `ASA Hydraulik ASA 0177` / `ASA0177AD01`, 12 VDC, 18,6 A, IP68, $P_{01} = 0{,}280\text{ kW/K}$):** um trocador menor ($0{,}195\text{ kW/K}$) reprovaria com poeira ($> 60\ ^\circ\text{C}$). O **`ASA0177AD01`** opera na rede de $12\text{ VDC}$ com motor selado IP68 e entrega $0{,}280\text{ kW/K} \ge 0{,}218\text{ kW/K}$ (eficaz $0{,}280 / 1{,}25 = 0{,}224\text{ kW/K}$ com $25\%$ de obstrução), mantendo o equilíbrio térmico com folga:

$$
T_{\text{eq,limpo}} = 35 + \frac{4.74}{0.280 + 0.0151} = 51.1 \ ^\circ\text{C}, \qquad T_{\text{eq,sujo}} = 35 + \frac{4.74}{0.224 + 0.0151} = 54.8 \ ^\circ\text{C} \le 60.0 \ ^\circ\text{C} \qquad \text{(7.3)}
$$

- **Justificativa da retenção de by-pass (`8.1` — `3,0 bar`, integrada ASA / `Sun CXDA-XCN`):** na partida a frio ($10\ ^\circ\text{C}$, $230\text{ cSt}$), a queda de pressão na colmeia cresce quase $9\times$; a válvula de by-pass em $3{,}0\text{ bar}$ desvia temporariamente o óleo frio protegendo os canais de alumínio contra ruptura por fadiga de pressão.

#### Passo 7.3 — Aquecimento em *stall* travado e justificativa dos acessórios do reservatório (`1.1`–`1.4`)

Em travamento total do tambor ($190\text{ bar}$, $\Phi_{\text{stall}} = 13{,}22\text{ kW}$), a capacidade térmica da carga de $70\text{ L}$ de óleo é $C_{\text{th}} = (70 \times 0{,}868) \times 2{,}0 = 121{,}5\text{ kJ/K}$, a condutância térmica efetiva com poeira é $UA_{\text{eff}} = 0{,}224 + 0{,}0151 = 0{,}2391\text{ kW/K}$ e a temperatura assintótica seria $T_\infty = 35 + 13{,}22 / 0{,}2391 = 90{,}3\ ^\circ\text{C}$. O tempo para o óleo subir de $55$ para $65\ ^\circ\text{C}$ é:

$$
t_{\text{stall},55\to 65} = -\frac{C_{\text{th}}}{UA_{\text{eff}}}\,\ln\!\left(\frac{T_\infty - 65}{T_\infty - 55}\right) = -\frac{121.5}{0.2391}\,\ln\!\left(\frac{25.3}{35.3}\right) = 169 \ \text{s} \ (2.8 \ \text{min}) \qquad \text{(7.4)}
$$

- **Justificativa dos acessórios do reservatório:**
  - **`1.3` — Sensor de temperatura `TT1` (`Hydac ETS 386` / PT100, alarme `60 °C` / corte `65 °C`):** justificado diretamente pelos $169\text{ s}$ da Eq. (7.4); ao atingir $65\ ^\circ\text{C}$, desenergiza automaticamente a válvula `PVPX 157B4236` (`5.2`) aliviando o circuito antes da degradação do óleo.
  - **`1.1` — Bocal com respiro filtrante (`MP Filtri TA80B10A001P01`, `3–10 µm`):** bloqueia o ingresso de poeira florestal fina durante a respiração térmica e de nível do reservatório.
  - **`1.2` — Visor de nível com termômetro (`MP Filtri LVA 20 T`, `0–100 °C`):** inspeção visual imediata do nível (garantindo $\Delta z \ge +0{,}30\text{ m}$ acima do motor) e redundância local de temperatura.
  - **`1.4` — Tela de sucção (`MP Filtri STR 100 3 S G1 M90`, `90 µm`, conexão `1-1/4" BSP`):** retém partículas metálicas grossas protegendo a bomba de engrenagens sem criar restrição excessiva ($90\ \mu\text{m}$ dentro da faixa normativa $60\text{–}125\ \mu\text{m}$ sem by-pass, dimensionada para $\ge 2 Q_P = 70{,}7\text{ L/min}$, mantendo $p_{\text{in,frio}} = 0{,}882\text{ bar abs}$ a $10\ ^\circ\text{C}$).

#### Passo 7.4 — Dimensionamento e seleção da filtragem de retorno (`Item 9.0`)

O componente mais sensível à contaminação do circuito é o atuador proporcional eletro-hidráulico **`Danfoss PVEH 157B4092`**, cujo catálogo (**Cat. PVE Series 4 p. 32**) exige classe de limpeza ISO 4406 $\le 18/16/13$. Para trabalhar com folga em partida a frio e meia-vida de saturação do elemento, adota-se vazão nominal do filtro $\ge 2 Q_P$:

$$
Q_{F,\text{mín}} = 2 \times Q_P = 2 \times 35.35 = 70.7 \ \text{L/min} \implies Q_{F,\text{sel}} = 80 \ \text{L/min} \qquad \text{(7.5)}
$$

- **Justificativa (`9.0` — `MP Filtri MPF 100 2 A G2 A10 H B P01`):** filtro em tanque de $80\text{ L/min}$ com elemento de microfibra absoluta **`A10`** ($10\ \mu\text{m}$ absoluto, $\beta_{10(c)} \ge 200$), válvula de by-pass integrada em $1{,}75\text{ bar}$ ($< 2{,}0\text{ bar}$ e muito abaixo dos $25\text{ bar}$ admissíveis na porta `T` do PVG 32) e indicador de saturação em $1{,}2\text{ bar}$ — garantindo de forma contínua a classe **ISO 4406 `18/16/13`**.

![Velocidades nas Mangueiras e Equilíbrio Térmico](./images/05_mangueiras_equilibrio_termico.png)

---

### Folha 8 — Matriz Consolidada de Seleção e Justificativa de Todos os Componentes (`1.0` a `FL`)

| Item | Componente | Modelo / Código Selecionado | Grandeza Calculada vs. Especificada | Justificativa Técnica Objetiva |
|:---:|---|---|---|--|
| `1.0` | Reservatório hidráulico | Fabricação própria (SAE 1020 3 mm) | $65\text{ L}$ úteis / $75\text{ L}$ tot. ($\tau = 1{,}84\text{ min}$) | Desaeração móvel ($1{,}5\text{–}2{,}0\text{ min}$), chicana $2/3$, câmara de ar $15\%$ e nível $\ge +0{,}30\text{ m}$ acima do motor. |
| `1.1` | Respiro filtrante | `MP Filtri TA80B10A001P01` | $3\text{–}10\ \mu\text{m}$ | Impede ingresso de poeira florestal fina mantendo a classe ISO 4406 do óleo. |
| `1.2` | Visor nível/termômetro | `MP Filtri LVA 20 T` | $0\text{–}100\ ^\circ\text{C}$ | Controle visual imediato de nível mínimo (anti-cavitação) e temperatura local. |
| `1.3` | Sensor temperatura `TT1` | `Hydac ETS 386` / PT100 | Alarme $60\ ^\circ\text{C}$ / corte $65\ ^\circ\text{C}$ | Desenergiza `PVPX` antes dos $169\text{ s}$ de aquecimento em *stall* travado ($13{,}22\text{ kW}$). |
| `1.4` | Tela de sucção | `MP Filtri STR 100 3 S G1 M90` | $90\ \mu\text{m}$ · $\ge 70{,}7\text{ L/min}$ · 1-1/4" | Proteção grossa da bomba na faixa normativa $60\text{–}125\ \mu\text{m}$ sem cavitar a $10\ ^\circ\text{C}$ ($0{,}882\text{ bar abs}$). |
| `2.0` | Motor a combustão | `Briggs & Stratton 24,0 HP` | Req. $\ge 16{,}71\text{ kW}$ brut. → $17{,}40\text{ kW}$ ($14{,}79$ cont.) | $18{,}4\%$ reserva contínua ($170\text{ bar}$) e $4{,}0\%$ sem *stall* na abertura plena do alívio ($200\text{ bar}$). |
| `2.1` | Acoplamento + campana | `KTR Rotex 24/28 (98 ShA)` + SAE-A | $T_{\text{eq}} = 58{,}6 \le T_{KN} = 60\text{ N}\cdot\text{m}$ | Absorve choques torcionais do V-twin e garante alinhamento coaxial rígido com a bomba. |
| `3.0` | Bomba hidráulica Gr. 2 | `Casappa PLP20.11,2` / `Rexroth AZPF-1X-011` | Calc. $11{,}30\text{ cm}^3$ → $35{,}35\text{ L/min}$ @ $3.400\text{ rpm}$ | Custo $3\text{–}4\times$ menor que LS variável/hidrostática para serviço contínuo constante; $p_{\text{cont}} \ge 210\text{ bar}$. |
| `4.0` | Alívio principal | Integrado no `PVP 157B5012` | Início $190\text{ bar}$ / plena $200\text{ bar}$ | Absorve $+10\text{ bar}$ reais de sobrepressão (Cat. p. 36) mantendo $P_E = 14{,}20 \le 14{,}79\text{ kW}$. |
| `5.0` | Comando proporcional | `Danfoss PVG 32 + PVE` (10 códigos) | $P \to A$: $10\text{ bar}$ · $B \to T$: $2{,}2\text{ bar}$ · $t_{\text{rampa}} = 5{,}0\text{ s}$ | Controle proporcional compensado, `PVPX` 12V NO emergência, Carretel D ($-0{,}125\text{ kW}$) e `PVEH` IP67 erro ativo. |
| `6.0` | Bloco manifold motor | Bloco aço/alumínio cavidades Sun | Montado direto nas portas do motor | Elimina $4{,}5\text{ m}$ de tubulação na malha de roda-livre (carretel aberto PVBS perde $\sim 110\text{ bar}$). |
| `6.1` | Anti-cavitação ($B \to A$) | `Sun Hydraulics CXFA-XBN` | Abertura $0{,}07\text{ bar}$ · $\ge 60\text{ L/min}$ | Garante $p_{\text{suc,mot}} = 0{,}889 \ge 0{,}80\text{ bar abs}$ na parada inercial ($18{,}9\text{ s}$) mesmo com motor desligado. |
| `6.2` | Alívio choque ($A \to B$) | `Sun Hydraulics RPEC-LAN` | Ajuste $215\text{ bar}$ | Protege o motor contra travamento súbito entre abertura plena PVP ($200\text{ bar}$) e PVLP ($230\text{ bar}$). |
| `7.0` | Motor hidráulico Gr. 2 | `Casappa PLM20.14` / `Rexroth AZMF-1X-014` | Calc. $14{,}00\text{ cm}^3$ · $2.211\text{ rpm}$ · *outboard* $2.500\text{ N}$ | Atinge $39{,}5\text{ m/s}$ (vs $16{,}5\text{ m/s}$ do `H-OMS 80`); mancal *outboard* absorve $F_r = 743\text{ N}$ e dreno `L` protege retentor. |
| `7.1` | Polias e correias em V | Polias GG25 `Ø140 → Ø160` + `2× BX` / `3× 3VX` | $D_1 = 140 \ge 125\text{ mm}$ · $i = 1{,}143$ · $FS = 1{,}21$ | Isola impactos do tambor por escorregamento e respeita diâmetro mínimo de flexão da correia B/BX. |
| `7.2` | Tambor florestal 70 cm | Conjunto CAD V4 (`SKF 32008 X`) | $56{,}71\text{ kg}$ · $J = 0{,}6075\text{ kg}\cdot\text{m}^2$ · $E_k = 12{,}47\text{ kJ}$ | Alta energia de volante ($34{,}6\text{ kW}$ instantâneos em $0{,}1\text{ s}$ com $-15\%$ rpm) sem estolar o circuito. |
| `8.0` | Trocador ar-óleo 12 VDC | `ASA Hydraulik ASA 0177` (`ASA0177AD01`) | Req. $0{,}218\text{ kW/K}$ → $0{,}280\text{ kW/K}$ (18,6 A, IP68) | Mantém $T_{\text{eq}} = 51{,}1\ ^\circ\text{C}$ limpo e $54{,}8 \le 60\ ^\circ\text{C}$ com $25\%$ de poeira florestal. |
| `8.1` | By-pass do trocador | Integrado ASA / `Sun CXDA-XCN` | Abertura $3{,}0\text{ bar}$ | Protege a colmeia contra picos de viscosidade na partida a frio ($10\ ^\circ\text{C}$, $230\text{ cSt}$). |
| `9.0` | Filtro de retorno | `MP Filtri MPF 100 2 A G2 A10 H B P01` | Req. $\ge 70{,}7$ → $80\text{ L/min}$ · $10\ \mu\text{m}$ abs $\beta_{10(c)} \ge 200$ | Atende classe ISO 4406 $\le 18/16/13$ exigida pelo atuador `PVEH`; by-pass $1{,}75\text{ bar}$ e indicador $1{,}2\text{ bar}$. |
| `M1/M2` | Diagnóstico + conexões | `Parker Seal-Lok ORFS` + `10-4 LOHL6G5TP + EMA3` | $p_{\text{din}} = 414\text{–}634\text{ bar}$ (7 códigos) | Vedação elastomérica dupla contra vibração (zero NPT/BSPT) e calibração conforme ISO 4413. |
| `FL` | Fluido hidráulico | `HVLP ISO VG 46` (`Tellus S2 VX 46` / `DTE 10`) | $70\text{ L}$ · $26\text{ cSt}$ @ $55\ ^\circ\text{C}$ · $230\text{ cSt}$ @ $10\ ^\circ\text{C}$ | Viscosidade ótima em regime quente ($15\text{–}35\text{ cSt}$) e partida a frio segura ($< 460\text{ cSt}$ PVE). |

---

### Folha 9 — Sensibilidade Paramétrica (Deslocamento do Motor e Pressão de Trabalho)

![Sensibilidade ao Motor e à Pressão](./images/06_sensibilidade_motor_pressao.png)

---

### Folha 10 — Verificações (`CA-01` a `CA-13`) e Conferência Independente do Modelo (**37/37 OK**)

| Verificação de projeto (`CHK_DET` — CA-01 a CA-13) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| CA-01 · Velocidade na ponta do dente (35–45 m/s) | 39,51 | 35 a 45 | m/s | **OK** |
| CA-02 · Vazão real da bomba na classe (25–40 L/min) | 35,35 | 25 a 40 | L/min | **OK** |
| CA-03a · Potência motor térmico contínuo (170 bar ≤ 90%) | 12,07 | ≤ 13,31 | kW | **OK** |
| CA-03b · Potência motor térmico abertura plena PVP (200 bar) | 14,20 | ≤ 14,79 | kW | **OK** |
| CA-04 · PVG 32 + PVE: porta T ≤ 25 bar e piloto 10–15 bar | 3,48 | ≤ 25,0 | bar | **OK** |
| CA-05 · Rampa de partida ≥ 1,2× t_part,mín e p ≤ alívio | 5,00 | ≥ 4,69 | s | **OK** |
| CA-06 · Anti-cavitação parada ≥ 0,80 bar abs e escada coerente | 0,89 | ≥ 0,80 | bar abs | **OK** |
| CA-07 · Temperatura de equilíbrio c/ poeira 1,25× ≤ 60 °C | 54,8 | ≤ 60 | °C | **OK** |
| CA-08a · Velocidade na sucção ≤ 1,20 m/s | 0,742 | ≤ 1,20 | m/s | **OK** |
| CA-08b · Velocidade na pressão ≤ 5,00 m/s | 2,967 | ≤ 5,00 | m/s | **OK** |
| CA-08c · Velocidade no retorno ≤ 2,50 m/s | 1,920 | ≤ 2,50 | m/s | **OK** |
| CA-08d · Velocidade no dreno L ≤ 1,00 m/s | 0,633 | ≤ 1,00 | m/s | **OK** |
| CA-09 · Sucção bomba partida a frio (10 °C, 230 cSt) ≥ 0,80 | 0,882 | ≥ 0,800 | bar abs | **OK** |
| CA-10 · Contrapressão dreno L (quente e frio 10 °C) ≤ 2,0 bar | 1,878 | ≤ 2,0 | bar | **OK** |
| CA-11 · Filtro retorno ≥ 2×Q_P (ISO 4406 18/16/13 p/ PVE) | 80,0 | ≥ 70,7 | L/min | **OK** |
| CA-12 · Rotação motor em vazio (3.600 rpm) ≤ limite catálogo | 2348 | ≤ 3500 | rpm | **OK** |
| CA-13 · Polia motora ≥ 125 mm e F_r pico ≤ mancal outboard | 743 | ≤ 2500 | N | **OK** |

| Conferência independente (`CONF`) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Balanço de energia (standby neutro): $\Sigma\Phi - \Phi$ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (vazio): $\Sigma\Phi - \Phi$ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (corte médio): $\Sigma\Phi - \Phi$ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (corte contínuo): $\Sigma\Phi - \Phi$ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (pico alívio): $\Sigma\Phi - \Phi$ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (partida inercial): $\Sigma\Phi - \Phi$ | 0,0 | < 1e-4 | kW | **OK** |
| Balanço de energia (stall contínuo): $\Sigma\Phi - \Phi$ | 0,0 | < 1e-4 | kW | **OK** |
| Hagen-Poiseuille × Darcy-Weisbach (pressão) | 0,0 | < 0,005 | bar | **OK** |
| Trabalho-energia na partida ($T\cdot\theta \times E_k$) | 0,0 | < 1e-4 | kJ | **OK** |

---

## Technical References

- **Vacca, A. & Franzoni, G.** — *Hydraulic Fluid Power: Fundamentals, Applications, and Circuit Design* (Wiley, 2021).
- **Bosch Rexroth** — *The Hydraulic Trainer, Vol. 3: Planning and Design of Hydraulic Power Systems*.
- **Fialho, A. B.** — *Automação Hidráulica*, 6ª ed.; **Fox, McDonald & Pritchard** — *Fluid Mechanics*, 8th ed.; **Shigley** — *Mechanical Engineering Design*, 10th ed. (Ch. 17).
- **Catalogs:** Danfoss PVG 32 Technical Information (`520L0344`) · Danfoss PVE Series 4 (`BC152886484010`) · Hybel Orbital Motors (`H-OMS`) · Parker Catalog 4300 (`Seal-Lok ORFS` / `Diagnostic EMA3`) · Briggs & Stratton 24.0 HP Gross Power Curve (SAE J1940).
- **Standards:** ISO 1219-1 (Fluid power symbols), ISO 4406 (Fluid cleanliness), ISO 4413 (Hydraulic fluid power safety), ISO 8434-3 (ORFS connectors), DIN 51524-3 (HVLP hydraulic oils).
