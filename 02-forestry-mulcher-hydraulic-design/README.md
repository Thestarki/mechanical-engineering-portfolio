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

## Memorial de Cálculo Passo a Passo (Folhas 0 a 10)

> Versão integral e comentada do memorial [`Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf`](./reports/Memorial_de_calculo_Sistema_hidraulico_Desbastador_florestal.pdf), cujos números são gerados diretamente por [`projeto_hidraulico_desbastador.ipynb`](./projeto_hidraulico_desbastador.ipynb).

### Folha 0 — Dados de entrada

Entradas centralizadas na Seção 1 do notebook, distinguindo parâmetros do usuário (`[usuário]`), cotas do CAD (`[CAD]`), dados de catálogo (`[cat]`), hipóteses (`[adotado]`) e requisitos (`[req.]`).

| Nome | Símbolo | Valor | Unidade | Origem |
|---|:---:|---:|:---:|:---:|
| Massa específica do aço | $\rho$ | 7850,00 | kg/m³ | `[adotado]` |
| Largura útil do tambor | $L_{\text{t}}$ | 717,00 | mm | `[CAD]` |
| Diâmetro efetivo de corte | $D_{\text{corte}}$ | 390,00 | mm | `[CAD]` |
| Número de dentes fixos | $z$ | 13 | – | `[CAD]` |
| Potência bruta do motor térmico | $P_{\text{E,hp}}$ | 23,00 | hp | `[usuário]` |
| Fator de regime contínuo | $k_{\text{cont}}$ | 0,85 | – | `[adotado]` |
| Rotação nominal de trabalho | $n_{\text{E}}$ | 3400,00 | rpm | `[cat]` |
| Rendimento do acoplamento elástico | $\eta_{\text{ac}}$ | 0,98 | – | `[adotado]` |
| Deslocamento da bomba | $V_{\text{D,P}}$ | 11,30 | cm³/rev | `[cat]` |
| Rendimento volumétrico da bomba | $\eta_{\text{v,P}}$ | 0,92 | – | `[cat]` |
| Rendimento hidromecânico da bomba | $\eta_{\text{hm,P}}$ | 0,92 | – | `[cat]` |
| Pressão nominal de corte contínuo | $p_{\text{P}}$ | 175,00 | bar | `[usuário]` |
| Ajuste do alívio principal | $p_{\text{aliv}}$ | 195,00 | bar | `[adotado]` |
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
| Perda comando + manifold (lado P) | $\Delta p_{\text{val}}$ | 4,50 | bar | `[adotado]` |
| Perda retorno (comando + trocador + filtro) | $\Delta p_{\text{ret}}$ | 3,20 | bar | `[adotado]` |
| Temperatura ambiente de projeto | $T_{\text{ar}}$ | 35,00 | °C | `[usuário]` |
| Temperatura máxima contínua do óleo | $T_{\text{oleo}}$ | 60,00 | °C | `[req.]` |
| Volume útil do reservatório | $V_{\text{tq}}$ | 65,00 | L | `[adotado]` |
| Fator de margem para poeira florestal | $f_{\text{suj}}$ | 1,25 | – | `[adotado]` |
| Vazão nominal do filtro de retorno | $Q_{\text{F}}$ | 80,00 | L/min | `[adotado]` |

---

### Folha 1 — Caracterização física e inercial do tambor de corte (CAD V4)

**Objetivo:** calcular a massa rotativa total e o momento de inércia polar $J_{tot}$ do tambor de 70 cm em torno do eixo de giro, parâmetro indispensável para dimensionar o torque de partida e a proteção anti-cavitação na parada.

**Passo 1.1 — Peças axissimétricas (tubo, anéis, discos, flanges, eixos e polia):**
Para cada cilindro vazado em aço carbono ($\rho = 7.850\text{ kg/m}^3$), com raio externo $r_e$, raio interno $r_i$ e comprimento $L$:

$$
m = \rho\,\pi\,(r_e^2 - r_i^2)\,L \qquad \text{(1.1)}
$$


$$
J = \frac{1}{2}\,m\,(r_e^2 + r_i^2) \qquad \text{(1.2)}
$$


**Passo 1.2 — Massas excêntricas (13 coquinhos e 13 dentes fixos):**
Como o centro de massa de cada conjunto fica a uma distância radial $r_{CG,k}$ do eixo ($125\text{ mm}$ nos coquinhos e $162\text{ mm}$ nos dentes), aplica-se o teorema dos eixos paralelos e soma-se a contribuição de todas as 54 peças girantes:

$$
J_k = m_k\,r_{CG,k}^2, \qquad J_{tot} = \sum_{k} J_k \qquad \text{(1.3)}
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
| Polia movida (eixo esquerdo) | Ø160 mm ferro fundido (2B / 3VX) | 1 | 6,01 | 0,02016 |
| **TOTAL DO CONJUNTO ROTATIVO** | L = 717 mm · Ø corte = 390 mm | 54 | **56,71** | **0,60748** |

**Leitura física:** os 13 coquinhos, os 13 dentes e os 14 anéis concentram mais de $71\%$ de toda a inércia ($0{,}434\text{ kg}\cdot\text{m}^2$ de $0{,}6075\text{ kg}\cdot\text{m}^2$) por estarem no maior raio do tambor.

---

### Folha 2 — Unidade de potência: motor térmico e bomba hidráulica

**Objetivo:** determinar a potência contínua real disponível no motor a combustão, a vazão efetiva da bomba e confirmar se há reserva de torque suficiente sem apagar o motor sob carga máxima.

**Passo 2.1 — Potência contínua disponível no motor a combustão (Rexroth Vol. 3):**
Um motor industrial de $23\text{ hp}$ ($17{,}15\text{ kW}$ brutos a $3.400\text{ rpm}$) sofre derating contínuo $k_{cont} = 0{,}85$ por temperatura ambiente, altitude e regime ininterrupto:

$$
P_{E,cont} = k_{cont}\,P_{E,bruta} = 0.85 \times 17.15 = 14.58 \ \text{kW} \qquad \text{(2.1)}
$$


**Passo 2.2 — Vazão real da bomba de engrenagens Grupo 2 (Vacca Eqs. 6.10a e 6.40):**
Com deslocamento $V_{D,P} = 11{,}3\text{ cm}^3/\text{rev}$ acoplada direto ($i = 1{,}00$) a $n_P = 3.400\text{ rpm}$ e rendimento volumétrico $\eta_{v,P} = 0{,}92$:

$$
Q_P = \frac{V_{D,P}\,n_P\,\eta_{v,P}}{1000} = \frac{11.3 \times 3400 \times 0.92}{1000} = 35.35 \ \text{L/min} \qquad \text{(2.2)}
$$


**Passo 2.3 — Potência hidráulica, no eixo da bomba e demandada do motor térmico (Vacca Eqs. 6.13a e 6.44):**
Operando em regime contínuo a $p_P = 175\text{ bar}$ ($\eta_{hm,P} = 0{,}92$, acoplamento $\eta_{ac} = 0{,}98$):

$$
P_{hid} = \frac{Q_P\,p_P}{600} = \frac{35.35 \times 175}{600} = 10.31 \ \text{kW} \qquad \text{(2.3)}
$$


$$
P_{eixo} = \frac{P_{hid}}{\eta_{v,P}\,\eta_{hm,P}} = \frac{10.31}{0.92 \times 0.92} = 12.18 \ \text{kW}, \qquad P_E = \frac{P_{eixo}}{\eta_{ac}} = \frac{12.18}{0.98} = 12.43 \ \text{kW} \qquad \text{(2.4)}
$$

- **Reserva contínua a 175 bar:** $(1 - 12{,}43 / 14{,}58) = \mathbf{14{,}7\%}$.
- **Verificação no alívio principal (195 bar):** $P_{E,pico} = 13{,}85\text{ kW} \le 14{,}58\text{ kW}$, impedindo o apagamento do motor térmico durante cortes severos e partida inercial.

---

### Folha 3 — Motor de corte e comparação de arquiteturas

**Objetivo:** comparar o motor orbital `OMS 80` do projeto antigo com motores de alta rotação de $14\text{ cm}^3/\text{rev}$ para atingir a faixa ótima de corte florestal ($35\text{ a }45\text{ m/s}$ na ponta do dente).

**Passo 3.1 — Rotação do motor, rotação do tambor e velocidade na ponta do dente (Vacca Eqs. 6.10b e 6.41):**
Com o motor de engrenagens adotado ($V_{D,m} = 14{,}0\text{ cm}^3/\text{rev}$, $\eta_{v,m} = 0{,}92$) e polias redutoras $\varnothing 140 \to \varnothing 160\text{ mm}$ ($i = 160 / 140 = 1{,}143$):

$$
n_m = \frac{1000\,Q_P\,\eta_{v,m}}{V_{D,m}} = \frac{1000 \times 35.35 \times 0.92}{14.0} = 2323 \ \text{rpm} \qquad \text{(3.1)}
$$


$$
n_{rolo} = \frac{n_m}{i} = \frac{2323}{1.143} = 2032 \ \text{rpm}, \qquad v_{ponta} = \frac{\pi\,D_{corte}\,n_{rolo}}{60} = \frac{\pi \times 0.390 \times 2032}{60} = 41.5 \ \text{m/s} \qquad \text{(3.2)}
$$


**Passo 3.2 — Torque efetivo, potência útil no tambor e energia cinética armazenada (Vacca Eqs. 6.11b e 6.43):**
Usando a queda de pressão efetiva no motor $\Delta p_m = 166{,}48\text{ bar}$ (calculada na Folha 6), $\eta_{hm,m} = 0{,}90$, rendimento das correias $\eta_{corr} = 0{,}96$ e $\omega_{rolo} = 2\pi n_{rolo}/60 = 212{,}8\text{ rad/s}$:

$$
T_m = \frac{\Delta p_m\,V_{D,m}\,\eta_{hm,m}}{20\pi} = \frac{166.48 \times 14.0 \times 0.90}{20\pi} = 33.4 \ \text{N}\cdot\text{m} \qquad \text{(3.3)}
$$


$$
T_{rolo} = T_m\,i\,\eta_{corr} = 33.4 \times 1.143 \times 0.96 = 36.6 \ \text{N}\cdot\text{m}, \qquad P_{rolo} = \frac{T_{rolo}\,\omega_{rolo}}{1000} = 7.80 \ \text{kW} \qquad \text{(3.4)}
$$


$$
E_k = \frac{1}{2}\frac{J_{tot}\,\omega_{rolo}^2}{1000} = \frac{0.5 \times 0.6075 \times 212.8^2}{1000} = 13.76 \ \text{kJ} \qquad \text{(3.5)}
$$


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

**Decisão:** o orbital `OMS 80` entrega apenas $16{,}5\text{ m/s}$ (insuficiente para trituração florestal) e ainda viola o diâmetro mínimo da correia perfil B. O motor de engrenagens de $14\text{ cm}^3$ coloca o tambor exatamente no centro da faixa ótima ($41{,}5\text{ m/s}$) e eleva a energia cinética de impacto em $6{,}3\times$.

---

### Folha 4 — Transmissão por correias e carga radial no eixo do motor (Shigley Cap. 17)

**Objetivo:** verificar a velocidade linear das correias, o diâmetro mínimo de norma e a força radial imposta ao eixo do motor hidráulico.

**Passo 4.1 — Velocidade linear da correia e força tangencial na polia motora ($D_1 = 140\text{ mm}$):**

$$
v_c = \frac{\pi\,D_1\,n_m}{60000} = \frac{\pi \times 140 \times 2323}{60000} = 17.0 \ \text{m/s} \qquad \text{(4.1)}
$$


$$
F_t = \frac{2000\,T_m}{D_1} = \frac{2000 \times 33.4}{140} = 476.8 \ \text{N} \qquad \text{(4.2)}
$$


**Passo 4.2 — Carga radial resultante no eixo do motor (razão de tração $k_T = F_1/F_2 = 5$):**

$$
F_r = F_t\,\frac{k_T + 1}{k_T - 1} = 476.8 \times \frac{6}{4} = 715 \ \text{N} \quad (\text{pico a 195 bar: } 801 \ \text{N}) \qquad \text{(4.3)}
$$

- **Verificação normativa:** $D_1 = 140\text{ mm} \ge 125\text{ mm}$ (mínimo de norma para correias perfil B/BX), suportando $> 12\text{ kW}$ com $2\times\text{BX}$ ou $3\times\text{3VX}$.
- **Recomendação mecânica obrigatória:** especificar o motor `7.0` com **rolamento frontal reforçado (*outboard bearing*)** ou manter mancal de apoio no eixo extensor para isolar os $715\text{ N}$ radiais das engrenagens internas.

---

### Folha 5 — Proteção inercial, partida, parada e escada de pressões

**Objetivo:** evitar cavitação e picos destrutivos ao desligar um tambor com $13{,}76\text{ kJ}$ de energia cinética, além de escalonar todas as válvulas de pressão com folga segura.

**Passo 5.1 — Tempo mínimo físico de partida inercial (com bomba no alívio a 195 bar, $T_{rolo,pico} = 41{,}0\text{ N}\cdot\text{m}$):**

$$
t_{part} = \frac{J_{tot}\,\omega_{rolo}}{T_{rolo,pico}} = \frac{0.6075 \times 212.8}{41.0} = 3.15 \ \text{s} \qquad \text{(5.1)}
$$

A rampa eletrônica do comando proporcional `Y1` (Danfoss PVG 32) estende a aceleração para $4{,}0\text{ s}$, suavizando o pico na correia e no motor térmico.

**Passo 5.2 — Tempo estimado de parada em roda-livre (retenção anti-cavitação `6.1` a 0,5 bar):**
Ao retornar o comando ao centro motor ($A, B \to T$), a retenção `6.1` ($B \to A$) recircula o óleo em malha fechada local enquanto o tambor desacelera sob o torque resistivo de arrasto ($T_{res} \approx 6{,}5\text{ N}\cdot\text{m}$ adotado):

$$
t_{roda} = \frac{J_{tot}\,\omega_{rolo}}{T_{res}} = \frac{0.6075 \times 212.8}{6.5} = 19.9 \ \text{s} \qquad \text{(5.2)}
$$

- **Escada de pressões coordenada:** Anti-cavitação `0,5 bar` < By-pass filtro `1,7 bar` < Limite dreno L `2,0 bar` < By-pass trocador `3,0 bar` < Corte contínuo `175 bar` < Alívio principal `195 bar` < Choque cross-port `205 bar` < Limite pico motor `250 bar`.

![Escada de Pressões do Circuito](./images/03_escada_pressoes.png)

---

### Folha 6 — Linhas hidráulicas e perdas de carga (Darcy-Weisbach)

**Objetivo:** dimensionar as quatro linhas (sucção, pressão, retorno e dreno externo) pelos limites de velocidade da Bosch Rexroth Vol. 3 e calcular as perdas de carga reais para óleo ISO VG 46 a $55\ ^\circ\text{C}$ ($\rho = 868\text{ kg/m}^3$, $\nu = 26\text{ cSt}$).

**Passo 6.1 — Velocidade média e número de Reynolds (Fox Cap. 8):**

$$
v = \frac{4\,Q}{60000\,\pi\,d^2}, \qquad Re = \frac{v\,d}{\nu} \qquad \text{(6.1)}
$$

Como todas as linhas resultam em $Re < 2.300$, o escoamento é **laminar**, logo o fator de atrito é exatamente $f = 64 / Re$.

**Passo 6.2 — Perda de carga distribuída + localizada (Darcy-Weisbach, Fialho Cap. 6):**

$$
\Delta p = \left(f\,\frac{L}{d} + \sum K\right)\frac{\rho\,v^2}{2 \times 10^5} \quad [\text{bar}] \qquad \text{(6.2)}
$$


| Linha | Q [L/min] | L [m] | Mangueira | d [mm] | v [m/s] | v lim [m/s] | Re | Δp [bar] |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Sucção (tanque → bomba) | 35,35 | 1,2 | SAE 100R4 (-20) | 31,8 | 0,74 | 1,2 | 907 | 0,010 |
| Pressão (bomba → motor) | 35,35 | 4,5 | EN 853 2SN (-10) | 15,9 | 2,97 | 5,0 | 1814 | 0,534 |
| Retorno (motor → tanque) | 32,52 | 5,5 | EN 853 2SN (-12) | 19,0 | 1,91 | 2,5 | 1397 | 0,282 |
| Dreno carcaça (porta L → tanque) | 2,83 | 3,5 | EN 853 1SN (-6) | 9,5 | 0,67 | 1,0 | 243 | 0,191 |

**Passo 6.3 — Balanço de perdas e queda útil no motor:**
- **Linha de pressão ($P$):** $\Delta p_P = 0{,}534 + 4{,}50 \text{ (comando + manifold)} = \mathbf{5{,}03\text{ bar}}$.
- **Linha de retorno ($T$):** $p_B = 0{,}282 + 3{,}20 \text{ (retorno + trocador + filtro)} = \mathbf{3{,}48\text{ bar}}$.
- **Queda útil disponível no motor a 175 bar:** $\Delta p_m = 175 - (5{,}03 + 3{,}48) = \mathbf{166{,}48\text{ bar}}$ ($95{,}1\%$ de eficiência de transmissão nas linhas).
- **Linha de dreno externo $L$ ($3/8\text{''}$ direto ao tanque):** $p_L = \mathbf{0{,}191\text{ bar}} \ll 2{,}0\text{ bar}$, protegendo integralmente o retentor do eixo do motor.

---

### Folha 7 — Casos de operação, balanço de potência e decomposição do calor

**Objetivo:** avaliar potência mecânica e geração de calor em cinco regimes (vazio, corte médio, contínuo, pico no alívio e partida), decompondo exatamente onde o calor nasce (Vacca §4.3).

**Passo 7.1 — Calor total rejeitado ao fluido hidráulico:**
As perdas mecânicas das correias vão direto para o ar ambiente; tudo o que se perde entre o eixo da bomba e o eixo do motor hidráulico vira calor no óleo:

$$
P_{m,eixo} = \frac{T_m\,\omega_m}{1000}, \qquad \Phi = P_{eixo} - P_{m,eixo} \qquad \text{(7.1)}
$$


**Passo 7.2 — Decomposição por componente (usada na conferência de conservação de energia):**

$$
\Phi = \Phi_{bomba} + \Phi_{lin} + \Phi_{val} + \Phi_{mot} + \Phi_{ret} \qquad \text{(7.2)}
$$

onde cada perda de carga $\Delta p$ converte exatamente $Q_P \cdot \Delta p / 600$ [kW] em calor.

| Caso | p_P [bar] | Δp_m [bar] | Q [L/min] | n_rolo [rpm] | T_rolo [N·m] | P_eixo [kW] | P_E [kW] | P_rolo [kW] | Φ [kW] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Em vazio | 28 | 19,5 | 35,35 | 2032 | 4,3 | 1,95 | 1,99 | 0,91 | 1,00 |
| Corte médio | 120 | 111,5 | 35,35 | 2032 | 24,5 | 8,35 | 8,52 | 5,22 | 2,91 |
| Corte contínuo | 175 | 166,5 | 35,35 | 2032 | 36,6 | 12,18 | 12,43 | 7,80 | 4,06 |
| Pico alívio | 195 | 186,5 | 35,35 | 2032 | 41,0 | 13,57 | 13,85 | 8,73 | 4,48 |
| Partida | 195 | 186,5 | 35,35 | 1016 | 41,0 | 13,57 | 13,85 | 4,37 | 9,02 |

![Decomposição do Calor por Componente](./images/04_calor_por_componente.png)

---

### Folha 8 — Balanço térmico, trocador ar-óleo, reservatório e filtragem

**Objetivo:** garantir que o óleo ISO VG 46 opere abaixo de $60\ ^\circ\text{C}$ em ambiente florestal de $35\ ^\circ\text{C}$ ($\Delta T = 25\text{ K}$).

**Passo 8.1 — Dissipação natural do tanque de 65 L úteis ($A_{tq} = 1{,}08\text{ m}^2$, $k = 14\text{ W/m}^2\text{K}$):**

$$
\Phi_{tq} = \frac{k\,A_{tq}\,\Delta T}{1000} = \frac{14 \times 1.08 \times 25}{1000} = 0.38 \ \text{kW} \qquad \text{(8.1)}
$$

Como o reservatório dissipa menos de $10\%$ dos $4{,}06\text{ kW}$ gerados em corte contínuo, o trocador ar-óleo é obrigatório.

**Passo 8.2 — Capacidade mínima especificada do trocador (fator de poeira florestal $f_{suj} = 1{,}25$):**

$$
\Phi_{troc} = f_{suj}\,(\Phi - \Phi_{tq}) = 1.25 \times (4.06 - 0.38) = 4.60 \ \text{kW} \qquad \text{(8.2)}
$$


$$
P_{01} = \frac{\Phi_{troc}}{\Delta T} = \frac{4.60}{25} = 0.184 \ \text{kW/K} \quad (184 \ \text{W/K}) \qquad \text{(8.3)}
$$


**Passo 8.3 — Temperatura de equilíbrio com trocador comercial de $0{,}195\text{ kW/K}$ e tempo de residência:**

$$
T_{eq} = T_{ar} + \frac{\Phi}{P_{01,cat} + k\,A_{tq}/1000} = 35 + \frac{4.06}{0.195 + 0.0151} = 54.3 \ ^\circ\text{C} \le 60 \ ^\circ\text{C} \qquad \text{(8.4)}
$$


$$
\tau = \frac{V_{tq}}{Q_P} = \frac{65}{35.35} = 1.84 \ \text{min} \qquad \text{(8.5)}
$$

- **Filtragem (ISO 4406 ≤ 18/16/13):** strainer de sucção $125\ \mu\text{m}$ sem by-pass; filtro de retorno $80\text{ L/min}$ ($\ge 2 Q_P$), $10\ \mu\text{m}$ absoluto ($\beta_{10(c)} \ge 200$), by-pass $1{,}7\text{ bar}$ e indicador de saturação $1{,}2\text{ bar}$; respiro anti-poeira $3\text{ a }10\ \mu\text{m}$.

![Velocidades nas Mangueiras e Equilíbrio Térmico](./images/05_mangueiras_equilibrio_termico.png)

---

### Folha 9 — Sensibilidade paramétrica (deslocamento do motor e pressão)

Avalia como a velocidade na ponta do dente, o torque no tambor e a demanda no motor térmico respondem à troca do deslocamento comercial do motor ($10\text{ a }22\text{ cm}^3$) ou à pressão de trabalho ($120\text{ a }195\text{ bar}$):

![Sensibilidade ao Motor e à Pressão](./images/06_sensibilidade_motor_pressao.png)

---

### Folha 10 — Verificações e conferência do modelo (**31/31 OK**)

Além dos 13 critérios de projeto, o modelo é conferido por três caminhos físicos independentes: conservação de energia nos 5 casos ($\Sigma\Phi = \Phi$), fórmula exata de Hagen-Poiseuille contra Darcy-Weisbach e teorema trabalho-energia na partida ($T\cdot\theta = E_k$).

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
