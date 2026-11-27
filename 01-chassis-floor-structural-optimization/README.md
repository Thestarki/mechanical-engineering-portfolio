# Case Study 01 — Vehicle Chassis Floor Panel: Linear Static FEA & SIMP Topology Optimization

> **Tools:** SolidWorks · Altair HyperMesh / OptiStruct / HyperView 2025 · Python (`Jupyter`, `matplotlib`, `python-docx` OMML)
> **Methods:** Linear Static FEA · Closed-Form Plate Verification (*Roark*) · Material & Shape Indices (*Ashby*) · SIMP Topology Optimization (*OptiStruct*)

*(Note: All component identifiers and internal references have been anonymized to a generic **Chassis Floor Panel** designation.)*

---

## Executive Summary

This two-phase structural engineering case study evaluates and optimizes a steel vehicle **Chassis Floor Panel** (`900 × 1,400 mm`) using a fully reproducible calculation-sheet workflow:

- **Phase 1 — Baseline Linear Static Analysis (`t = 7.93 mm`, `75.72 kg`):** Identified severe over-engineering under static loading (`2,373.6 N`), with maximum FEA deflection of **`0.0313 mm`** (`L₂/12,046`) and analytical bending stress of **`8.15 MPa`** (`FS ≈ 30.7` for ASTM A36 steel). Validated against closed-form Kirchhoff-Love plate theory (*Roark's Formulas*, Cap. 11) and audited for element formulation and load completeness (*Logan*, *Norton*, *Ashby*).
- **Phase 2 — Thickness Reduction (`t = 4.76 mm / 3/16"`, `45.48 kg`) + SIMP Topology Optimization:** Separated **Design Space** (`PSOLID 1`, `297,176` elements) from **Non-Design Space** (`PSOLID 2`, fastener collars around all mounting holes) and solved two mass-fraction targets (`MASSFRAC ≤ 60%` and `MASSFRAC ≤ 40%`) minimizing global compliance.

### Key Results Across Design Iterations

| Design Stage | Thickness | Total Mass | Mass Savings vs. Baseline | Compliance / Deflection | Discreteness (0/1) |
|---|---|---:|---:|---:|---:|
| **Phase 1 — Baseline Solid Plate** | 7.93 mm (5/16") | 75.72 kg | — | `w = 0.0313 mm` (`C = 5.88 N·mm`) | — |
| **Phase 2 — Sheet Reduction (Full)** | 4.76 mm (3/16") | 45.48 kg | **−39.9%** (−30.2 kg) | `w ≈ 0.146 mm` *(est.)* | — |
| **Phase 2 — Topology Opt. (60% Mass)** | 4.76 mm (3/16") | **27.40 kg** | **−63.8%** (−48.3 kg) | **157.74 N·mm** (−63.4% vs. Iter. 0) | **0.90** (87.0% binary) |
| **Phase 2 — Topology Opt. (40% Mass)** | 4.76 mm (3/16") | **18.36 kg** | **−75.8%** (−57.4 kg) | **161.98 N·mm** (−83.1% vs. Iter. 0) | **0.92** (94.1% binary) |
| **DFM Target (3.0 mm + Ribs/Flanges)** | 3.00 mm + beads | **28.65 kg** | **−62.2%** (−47.1 kg) | `w ≈ 0.165 mm` (`FS 3g ≈ 2.7`) | — |

> **Pareto Efficiency Highlight:** Removing an additional **9.04 kg (−33.0%)** between the 60% and 40% topology runs increased compliance by only **+2.69%** (`157.74 → 161.98 N·mm`), proving that the primary load paths are tightly concentrated within the retained 40% material budget.

### Full Calculation Memorial & Reproducible Files

- 📄 [**Unified Calculation Memorial (PDF, 23 pages — Calculation Sheets 0–7, OMML Equations & Verification)**](./reports/Memorial_de_calculo_Assoalho_estrutural_de_chassi.pdf)
- 📝 [**Unified Calculation Memorial (Word `.docx` with native Office Math)**](./reports/Memorial_de_calculo_Assoalho_estrutural_de_chassi.docx)
- 📓 [**Executed Calculation Notebook (`.ipynb`)**](./estudo_estrutural_assoalho.ipynb) · [**JSON Data Contract**](./estudo_estrutural_assoalho_resultados.json)
- ✅ **Automated Verification (Sheet 7):** **10/10** structural/numerical criteria, **6/6** independent cross-checks (`ρ·V` mass, SIMP fractions, load balance, Roark Green/uniform ratio), and **9/9** `Memorial × JSON` matches passed.

---

## Memorial de Cálculo Passo a Passo (Folhas 0 a 7)

> Versão integral e comentada do memorial [`Memorial_de_calculo_Assoalho_estrutural_de_chassi.pdf`](./reports/Memorial_de_calculo_Assoalho_estrutural_de_chassi.pdf), cujos números são gerados diretamente pelo notebook [`estudo_estrutural_assoalho.ipynb`](./estudo_estrutural_assoalho.ipynb).

### Folha 0 — Dados de entrada

Todos os parâmetros abaixo são centralizados na Seção 1 do notebook com marcador explícito de origem (`[CAD]`, `[FEA]`, `[OptiStruct]`, `[cat]`, `[adotado]` ou `[req.]`) para garantir rastreabilidade integral.

| Nome | Símbolo | Valor | Unidade | Origem |
|---|:---:|---:|:---:|:---:|
| Largura do assoalho (X) | $X$ | 900,00 | mm | `[CAD]` |
| Comprimento do assoalho (Y) | $Y$ | 1400,00 | mm | `[CAD]` |
| Espessura baseline V2 (5/16'') | $t_{\text{0}}$ | 7,93 | mm | `[CAD]` |
| Vão livre 1 (entre Apoios 1 e 2) | $L_{\text{1}}$ | 308,90 | mm | `[FEA]` |
| Vão livre crítico 2 (entre Apoios 2 e 3) | $L_{\text{2}}$ | 376,70 | mm | `[FEA]` |
| Massa baseline V2 | $m_{\text{0}}$ | 75,72 | kg | `[FEA]` |
| Módulo de elasticidade do aço | $E$ | 210000,00 | MPa | `[cat]` |
| Coeficiente de Poisson | $\nu$ | 0,3000 | – | `[cat]` |
| Massa específica do aço | $\rho$ | 7850,00 | kg/m³ | `[cat]` |
| Tensão de escoamento (ASTM A36) | $S_{\text{y}}$ | 250,00 | MPa | `[cat]` |
| Elementos sólidos CTETRA4 | $N_{\text{el}}$ | 601999 | – | `[FEA]` |
| Graus de liberdade ativos | $N_{\text{GDL}}$ | 380670 | – | `[FEA]` |
| Carga estática vertical total | $F_{\text{z}}$ | 2373,65 | N | `[FEA]` |
| Pressão média na borda direita do Vão 2 | $q_{\text{eq}}$ | 5,84 | kPa | `[FEA]` |
| Deslocamento máximo FEA (Grid 2782) | $w_{\text{FEA}}$ | 0,0313 | mm | `[FEA]` |
| Compliance baseline (OptiStruct) | $C_{\text{V2}}$ | 5,88 | N·mm | `[FEA]` |
| Espessura da chapa na topologia (3/16'') | $t_{\text{top}}$ | 4,76 | mm | `[CAD]` |
| Massa cheia do Design Space (PSOLID 1) | $m_{\text{des0}}$ | 45,21 | kg | `[OptiStruct]` |
| Massa fixa do Non-Design Space (PSOLID 2) | $m_{\text{nd}}$ | 0,2750 | kg | `[OptiStruct]` |
| Carga total no deck SIMP (13 pontos) | $F_{\text{top}}$ | 1950,00 | N | `[OptiStruct]` |
| Membro mínimo (DTPL MEMBSIZ) | $d_{\text{min}}$ | 10,00 | mm | `[OptiStruct]` |
| Limite de flecha no Vão 2 (L_2/500) | $w_{\text{lim}}$ | 0,7534 | mm | `[req.]` |
| Fator de segurança estático mínimo (1g) | $FS_{\text{1g}}$ | 2,00 | – | `[req.]` |
| Fator de segurança dinâmico mínimo (3g) | $FS_{\text{3g}}$ | 1,50 | – | `[req.]` |
| Fator de forma em flexão (nervuras/abas) | $\varphi$ | 3,50 | – | `[adotado]` |

---

### Folha 1 — Modelo baseline (7,93 mm): regime de placa, apoios e cargas

**Objetivo:** classificar o regime estrutural da chapa e separar a parcela da carga que efetivamente gera flexão nos vãos livres daquela que descarrega diretamente sobre os apoios.

**Passo 1.1 — Classificação como placa fina (Kirchhoff-Love):**
As três faixas transversais engastadas na face inferior ($Z = 0$) dividem o assoalho em dois vãos livres: Vão 1 ($L_1 = 308{,}9\text{ mm}$) e Vão Crítico 2 ($L_2 = 376{,}7\text{ mm}$). Verifica-se a razão vão/espessura:

$$
\frac{L_1}{t_0} = \frac{308.9}{7.93} = 39.0, \qquad \frac{L_2}{t_0} = \frac{376.7}{7.93} = 47.5, \qquad \frac{X}{t_0} = \frac{900.0}{7.93} = 113.5 \gg 20 \qquad \text{(1.1)}
$$

Como todas as razões excedem largamente $20$, o painel opera em regime clássico de **placa fina**, onde a deformação por cisalhamento transversal é desprezível (*Roark*, Cap. 11; *Logan*, Cap. 12). Isso também antecipa que elementos sólidos tetraédricos lineares (`CTETRA4`) com apenas 2 camadas na espessura tendem a apresentar enrijecimento artificial (*shear locking*).

**Passo 1.2 — Mapeamento dos quatro grupos de carregamento:**
Extraindo os cards `FORCE` e `SPC` do deck `.fem`, observa-se que $56{,}0\%$ da carga total ($2.373{,}65\text{ N}$) solicita os vãos livres, enquanto $44{,}0\%$ (incluindo todo o Grupo 4) recai diretamente sobre regiões engastadas:

| Grupo de carga (LOAD = 2) | Nós | Fz/nó [N] | F total [N] | F total [kgf] | Região e efeito estrutural |
|---|---:|---:|---:|---:|---|
| Grupo 1 (Vão 1 + transição) | 16155 | -0,030 | -484,65 | 49,4 | 336,3 N no Vão 1 (q ≈ 1,21 kPa) |
| Grupo 2 (Vão 2: centro + dir.) | 5192 | -0,200 | -1038,40 | 105,9 | 489,0 N centro + 437,2 N borda dir. (q ≈ 5,84 kPa) |
| Grupo 3 (Vão 2: faixa esq.) | 4872 | -0,018 | -87,70 | 8,9 | Baixa intensidade na borda esquerda (q ≈ 1,61 kPa) |
| Grupo 4 (Sobre Apoio 2) | 2543 | -0,300 | -762,90 | 77,8 | Integralmente sobre SPC (compressão direta) |

- **Peso próprio ausente no deck baseline:** $W = m_0 \cdot g = 75{,}72 \times 9{,}80665 = 742{,}6\text{ N}$ (equivalente a $31\%$ da carga externa aplicada — registrado na auditoria para inclusão via card `GRAV`).
- **Qualidade numérica do solver MUMPS:** razão de energia residual $\varepsilon = 1{,}22 \times 10^{-12} \ll 10^{-9}$, confirmando excelente condicionamento da matriz de rigidez.

---

### Folha 2 — Resultados FEA baseline e validação analítica (Roark & Shigley)

**Objetivo:** validar independentemente a ordem de grandeza do deslocamento máximo obtido no Altair OptiStruct ($w_{\text{FEA}} = 0{,}0313\text{ mm}$ no Grid 2782, meio do Vão Crítico 2 junto à borda livre $X = 900\text{ mm}$) e estimar a tensão máxima de flexão e o fator de segurança.

**Passo 2.1 — Rigidez flexural da placa ($D$) e da borda livre ($EI_b$):**
Pela teoria de placas finas (*Roark's Formulas*, Cap. 11), a rigidez por unidade de largura no interior da placa (com restrição anticlástica pelo efeito Poisson $\nu = 0{,}30$) e na borda livre vale:

$$
D = \frac{E\,t_0^3}{12(1 - \nu^2)} = \frac{210000 \times 7.93^3}{12(1 - 0.30^2)} = 9.59 \times 10^6 \ \text{N}\cdot\text{mm} \qquad \text{(2.1)}
$$


$$
EI_b = \frac{E\,t_0^3}{12} = \frac{210000 \times 7.93^3}{12} = 8.73 \times 10^6 \ \text{N}\cdot\text{mm} \qquad \text{(2.2)}
$$


**Passo 2.2 — Deflexão máxima analítica no Vão Crítico 2:**
Modelando a faixa crítica direita ($L_2 = 376{,}7\text{ mm}$, pressão média $q_{eq} = 5{,}84\text{ kPa} = 5{,}84 \times 10^{-3}\text{ MPa}$) como faixa biengastada entre os Apoios 2 e 3:

$$
w_{\text{unif}} = \frac{q_{eq}\,L_2^4}{384\,D} = \frac{0.00584 \times 376.7^4}{384 \times 9.59 \times 10^6} = 0.0319 \ \text{mm} \qquad \text{(2.3)}
$$

Integrando a função de Green exata sobre a distribuição nodal real da borda direita ($F = 437{,}16\text{ N}$), obtém-se $w_{\text{placa}} = 0{,}0372\text{ mm}$ (rigidez $D$) a $w_{\text{borda}} = 0{,}0409\text{ mm}$ (borda livre). Comparando com $w_{\text{FEA}} = 0{,}0313\text{ mm}$:
- A concordância de ordem de grandeza valida unidades, material e condições de contorno do modelo FEA.
- A diferença de $-15{,}9\%$ (FEA mais rígido) decorre da colaboração transversal da chapa vizinha não carregada somada ao *shear locking* dos elementos `CTETRA4`.

**Passo 2.3 — Tensão máxima de flexão e Fator de Segurança (Shigley Cap. 5):**
A partir do momento fletor de engaste $M_{eng}$ na extremidade $Y = 1.302{,}7\text{ mm}$:

$$
\sigma_{\max} = \frac{6\,M_{eng}}{t_0^2} = 8.15 \ \text{MPa} \qquad \text{(2.4)}
$$

Pelo critério de von Mises para aço dúctil ASTM A36 ($S_y = 250\text{ MPa}$) sob carga estática ($1g$) e sobrecarga dinâmica de impacto ($3g$):

$$
FS_{1g} = \frac{S_y}{\sigma_{\max}} = \frac{250}{8.15} = 30.7, \qquad FS_{3g} = \frac{FS_{1g}}{3} = 10.2 \qquad \text{(2.5)}
$$


| Grandeza (Vão Crítico 2) | Símbolo | Analítico (Roark) | FEA (OptiStruct) | Unidade | Origem |
|---|:---:|---:|---:|:---:|:---:|
| Rigidez flexural da placa | $D$ | 9,59 × 10⁶ | — | N·mm | [2.1] |
| Rigidez de borda livre | $EI_{\text{b}}$ | 8,73 × 10⁶ | — | N·mm | [2.2] |
| Deflexão sob carga uniforme (fechada) | $w_{\text{unif}}$ | 0,0319 | 0,0313 | mm | [2.3] |
| Deflexão integração exata (placa) | $w_{\text{placa}}$ | 0,0372 | 0,0313 | mm | [2.3] |
| Deflexão integração exata (borda livre) | $w_{\text{borda}}$ | 0,0409 | 0,0313 | mm | [2.3] |
| Diferença relativa FEA × analítico | — | -15,9 | — | % | placa + shear locking |
| Tensão máxima de flexão no engaste | $\sigma_{\max}$ | 8,15 | — | MPa | [2.4] |
| Fator de segurança estático (1g, A36) | $FS_{1g}$ | 30,7 | — | – | [2.5] |
| Fator de segurança dinâmico (3g, A36) | $FS_{3g}$ | 10,2 | — | – | [2.5] |

**Conclusão diagnóstica:** o deslocamento é $24\times$ menor que o limite $L_2/500 = 0{,}753\text{ mm}$ e o fator de segurança é uma ordem de grandeza acima do necessário, comprovando forte superdimensionamento em massa ($75{,}72\text{ kg}$).

---

### Folha 3 — Estudo paramétrico de espessura e fator de forma (Ashby §12.6)

**Objetivo:** quantificar quanta massa pode ser eliminada reduzindo a espessura $t$ e introduzindo rigidez geométrica (nervuras estampadas ou abas dobradas em viradeira CNC).

**Passo 3.1 — Índices de desempenho para painéis em flexão:**
Segundo *Ashby* (3ª ed., Cap. 5 e §12.6 — *Increasing the Stiffness of Steel Sheet*), a massa mínima de um painel sob rigidez ou resistência prescritas é governada pelos índices:

$$
M_1 = \frac{E^{1/3}}{\rho}, \qquad M_2 = \frac{S_y^{1/2}}{\rho} \qquad \text{(3.1)}
$$

Como a rigidez de uma chapa plana varia com $t^3$ enquanto a massa varia apenas linearmente com $t$, aumentar a espessura maciça penaliza fortemente o peso. A solução eficiente é reduzir $t$ e elevar o **fator de forma elástico em flexão** ($\varphi = 3{,}5$ típico com nervuras/flanges).

**Passo 3.2 — Leis de escala de deflexão, tensão e massa:**
Partindo do baseline ($t_0 = 7{,}93\text{ mm}$, $w_0 = 0{,}0313\text{ mm}$, $\sigma_0 = 8{,}15\text{ MPa}$):

$$
w(t,\varphi) = \frac{w_0}{\varphi}\left(\frac{t_0}{t}\right)^3, \qquad \sigma(t,\varphi) = \frac{\sigma_0}{\sqrt{\varphi}}\left(\frac{t_0}{t}\right)^2 \qquad \text{(3.2)}
$$

Para o alvo recomendado ($t = 3{,}00\text{ mm}$ com $\varphi = 3{,}5$):
- Massa: $m = 75{,}72 \times (3{,}00 / 7{,}93) = 28{,}65\text{ kg}$ ($-62{,}2\%$, economia de $47{,}1\text{ kg}$).
- Deflexão: $w = (0{,}0313 / 3{,}5) \times (7{,}93 / 3{,}00)^3 = 0{,}165\text{ mm} \ll 0{,}753\text{ mm}$ ($L_2/500$).
- Tensão e segurança $3g$: $\sigma = (8{,}15 / \sqrt{3{,}5}) \times (7{,}93 / 3{,}00)^2 = 30{,}5\text{ MPa}$ → $FS_{1g} = 8{,}2$ e $FS_{3g} = 2{,}7 \ge 1{,}5$.

| Configuração | t [mm] | φ [–] | Massa [kg] | Red. [%] | w_máx [mm] | σ_máx [MPa] | FS 1g | FS 3g |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline V2 (chapa plana) | 7,93 | 1,0 | 75,72 | -0,0 | 0,0313 | 8,2 | 30,7 | 10,2 |
| Alt. 1 — Chapa plana 3/16'' | 4,76 | 1,0 | 45,45 | -40,0 | 0,1446 | 22,6 | 11,1 | 3,7 |
| Alt. 2 — Chapa plana fina | 3,00 | 1,0 | 28,65 | -62,2 | 0,5775 | 56,9 | 4,4 | 1,5 |
| Alt. 3 — Alvo 3,0 mm + nervuras | 3,00 | 3,5 | 28,65 | -62,2 | 0,1650 | 30,4 | 8,2 | 2,7 |
| Alt. 4 — Ultra-leve 2,5 mm + nerv. | 2,50 | 3,5 | 23,87 | -68,5 | 0,2851 | 43,8 | 5,7 | 1,9 |

![Curvas Ashby de Rigidez, Segurança 3g e Massa](./images/12_memorial_ashby_curves.png)

---

### Folhas 4 e 5 — Otimização topológica SIMP (chapa 4,76 mm), convergência e Pareto

**Objetivo:** partindo da chapa comercial padrão **3/16"** ($4{,}76\text{ mm}$, massa cheia $45{,}48\text{ kg}$), identificar os caminhos ótimos de carga mantendo intactos todos os furos de fixação (*Non-Design Space*) e comparar duas metas de massa ($60\%$ e $40\%$).

**Passo 4.1 — Formulação matemática SIMP (Altair OptiStruct):**
O otimizador minimiza a compliance global $C(\rho)$ (o que equivale a maximizar a rigidez estrutural) penalizando densidades intermediárias com $p = 3$, sob restrição de fração de massa no domínio otimizável (`PSOLID 1`, $297.176$ elementos) e membro mínimo `MEMBSIZ = 10 mm`:

$$
\min_{\rho} \; C(\rho) = \mathbf{f}^{T}\mathbf{u}(\rho) \qquad \text{(4.1)}
$$


$$
E_e(\rho_e) = \rho_e^{3}\,E_0, \qquad \frac{\sum_{e} \rho_e V_e}{V_{\text{des}}} \le f_{\max}, \qquad 0.01 \le \rho_e \le 1.0 \qquad \text{(4.2)}
$$


**Passo 5.1 — Interpretação da fronteira de Pareto (40 % vs. 60 %):**
Comparando as duas rodadas convergidas:

$$
\Delta m = \frac{18.36 - 27.40}{27.40} = -33.0\%, \qquad \Delta C = \frac{161.98 - 157.74}{157.74} = +2.69\% \qquad \text{(5.1)}
$$

Remover **$9{,}04\text{ kg}$ adicionais** custa apenas $+2{,}69\%$ em compliance — evidência clara de que quase toda a rigidez útil do assoalho concentra-se nos caminhos de carga principais retidos no caso de $40\%$, com excelente binarização 0/1 ($94{,}1\%$ dos elementos nos extremos).

| Métrica SIMP (PSOLID 1 + 2) | Caso 60 % (.out) | Caso 40 % (_001.out) | Unidade |
|---|---:|---:|:---:|
| Restrição MASSFRAC (PSOLID 1) | 0,60 | 0,40 | – |
| Massa final do Design Space | 27,12 | 18,08 | kg |
| Massa fixa do Non-Design Space | 0,275 | 0,275 | kg |
| Massa final total | 27,40 | 18,36 | kg |
| Redução vs. chapa 3/16'' (45,48 kg) | -39,8 | -59,6 | % |
| Redução acumulada vs. baseline 7,93 mm | -63,8 | -75,8 | % |
| Compliance inicial (Iter. 0) → final | 430,52 → 157,74 | 960,06 → 161,98 | N·mm |
| Ganho de rigidez (C₀ / C_f) | 2,73 | 5,93 | × |
| Índice de discretização (0/1) | 0,90 (87,0 %) | 0,92 (94,1 %) | – |
| Violação máxima / iterações | 0,00044 % (6 iter.) | 0,00000 % (12 iter.) | – |

![Convergência SIMP e Fronteira de Pareto](./images/13_memorial_simp_convergence_pareto.png)

---

### Folha 6 — Auditoria crítica FEA e diretrizes DFM para reconstrução CAD (V3)

1. **Formulação de elemento (`CTETRA4` → `CQUAD4`):** extrair a superfície média e migrar para casca 2D (`PSHELL`), eliminando o *shear locking* e habilitando Otimização Topográfica direta no OptiStruct.
2. **Modelagem de cargas (`FORCE` → `RBE3` / `PLOAD4`):** distribuir as forças sobre os furos do *Non-Design Space* para remover singularidades nodais e adicionar peso próprio (`GRAV`), subcasos dinâmicos ($2{,}5g\text{ a }3g$, frenagem, torção) e análise modal (`EIGRL`).
3. **Manufatura em chapa CNC (`PATRN` + `EXTRUDE`):** alterar o plano de simetria para lateral ($X = 450\text{ mm}$, normal $(1,0,0)$) com restrição `EXTRUDE` em $Z$, garantindo janelas passantes fabricáveis por corte a laser/plasma.
4. **Reconstrução CAD V3 via OSSmooth:** extrair a isosuperfície ($\rho \ge 0{,}30$), arredondar recortes com $R \ge 15\text{ a }20\text{ mm}$ (controle de $K_t$, *Shigley* Cap. 3) e dobrar abas de $25\text{ a }30\text{ mm}$ nas bordas livres $X = 0$ e $X = 900\text{ mm}$.

---

### Folha 7 — Verificações e conferência do modelo (**25/25 OK**)

| Verificação estrutural / numérica | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Deflexão baseline V2 ≤ L_2/500 | 0,0313 | ≤ 0,753 | mm | **OK** |
| FS estático 1g baseline ≥ 2,0 | 30,7 | ≥ 2,0 | – | **OK** |
| Deflexão alvo 3 mm + nervuras ≤ L_2/500 | 0,165 | ≤ 0,753 | mm | **OK** |
| FS dinâmico 3g alvo 3 mm + nervuras ≥ 1,5 | 2,7 | ≥ 1,5 | – | **OK** |
| Qualidade da malha SIMP (CHECKEL) ≥ 99 % | 99,91 | ≥ 99,0 | % | **OK** |
| Violação de restrição SIMP 60 % ≤ 0,5 % | 0,00044 | ≤ 0,50 | % | **OK** |
| Violação de restrição SIMP 40 % ≤ 0,5 % | 0,0 | ≤ 0,50 | % | **OK** |
| Discreteness 0/1 SIMP 60 % ≥ 0,85 | 0,9 | ≥ 0,85 | – | **OK** |
| Discreteness 0/1 SIMP 40 % ≥ 0,85 | 0,92 | ≥ 0,85 | – | **OK** |
| Resíduo numérico MUMPS (Epsilon) < 1e-9 | 1,22·10⁻¹² | < 1e-9 | – | **OK** |

| Conferência independente (CONF) | Obtido | Referência | Unidade | Situação |
|---|---:|:---:|:---:|:---:|
| Massa baseline ρ·V × massa .out | 0,003 | < 0,05 | kg | **OK** |
| Massa chapa 3/16'' ρ·V × Design+NonDesign | 0,0 | < 0,05 | kg | **OK** |
| Fração final SIMP 60 % (m_des / m_des0) | 0,6 | 0,600 ± 0,002 | – | **OK** |
| Fração final SIMP 40 % (m_des / m_des0) | 0,4 | 0,400 ± 0,002 | – | **OK** |
| Soma dos 4 grupos de carga × F_total | 0,0 | < 0,05 | N | **OK** |
| Razão w_Green / w_uniforme (Roark) | 1,16 | 0,8 a 1,5 | – | **OK** |

### Pendências para fechamento da revisão V3

- Reconstruir a geometria V3 no SolidWorks a partir do OSSmooth (ρ ≥ 0,30) com raios R ≥ 15–20 mm nos recortes e abas dobradas nas bordas livres.
- Migrar o modelo de validação V3 de CTETRA4 para casca 2D CQUAD4 (PSHELL) e substituir forças nodais pontuais por RBE3 / PLOAD4.
- Incluir peso próprio (GRAV), subcasos dinâmicos (impacto vertical 2,5g–3g, frenagem 1g e torção do chassi) e análise modal (EIGRL).
- Inspecionar o campo completo de tensão equivalente de von Mises no H3D da versão V3 (não salvo no .mvw baseline).

---

## Visual Highlights

| HyperMesh Setup (Loads & Supports) | Tetrahedral Mesh Detail (`t = 7.93 mm`) |
|---|---|
| ![Static Loads and BCs](./images/01_static_loads_bcs.png) | ![Static Mesh Detail](./images/02_static_mesh_detail.png) |

| 2D Structural Map Reconstructed from `.fem` Deck | HyperView Displacement Contour (`Max = 0.0313 mm`) |
|---|---|
| ![2D Structural Map](./images/03_static_fem_map.png) | ![HyperView Displacement](./images/04_static_displacement.png) |

| Non-Design Fastener Collars (`t = 4.76 mm`) | Converged SIMP Density Field (`MASSFRAC ≤ 60%`) |
|---|---|
| ![Non-Design Collars](./images/07_topo_nondesign_mesh.png) | ![Topology Density Plot](./images/09_topo_density_iter6.png) |

---

## Technical References

- **Altair Engineering** — *Practical Aspects of Structural Optimization with Altair OptiStruct* (Ch. 8, 11, 13 & OSSmooth).
- **Young, W. C. & Budynas, R. G.** — *Roark's Formulas for Stress and Strain* (Ch. 11, Table 11.4).
- **Ashby, M. F.** — *Materials Selection in Mechanical Design*, 3rd ed. (Ch. 5, 11 & §12.6).
- **Budynas, R. G. & Nisbett, J. K.** — *Shigley's Mechanical Engineering Design*, 10th ed. (Ch. 3 & 5).
- **Logan, D. L.** — *A First Course in the Finite Element Method*, 5th ed.; **Norton, R. L.** — *Machine Design*, 4th ed.; **Bralla, J. G.** — *Design for Manufacturability Handbook*.
