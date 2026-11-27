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

## Memorial de Cálculo Completo (Folhas 0 a 7)

> Versão em texto integral do documento [`Memorial_de_calculo_Assoalho_estrutural_de_chassi.pdf`](./reports/Memorial_de_calculo_Assoalho_estrutural_de_chassi.pdf) gerado automaticamente por [`estudo_estrutural_assoalho.ipynb`](./estudo_estrutural_assoalho.ipynb).

### Folha 0 — Dados de entrada

| Nome | Símbolo | Valor | Unidade | Origem |
|---|:---:|---:|:---:|:---:|
| Largura do assoalho (X) | $X$ | 900,00 | mm | `[CAD]` |
| Comprimento do assoalho (Y) | $Y$ | 1400,00 | mm | `[CAD]` |
| Espessura baseline V2 (5/16'') | $t_{\mathrm{0}}$ | 7,93 | mm | `[CAD]` |
| Vão livre 1 (entre Apoios 1 e 2) | $L_{\mathrm{1}}$ | 308,90 | mm | `[FEA]` |
| Vão livre crítico 2 (entre Apoios 2 e 3) | $L_{\mathrm{2}}$ | 376,70 | mm | `[FEA]` |
| Massa baseline V2 | $m_{\mathrm{0}}$ | 75,72 | kg | `[FEA]` |
| Módulo de elasticidade do aço | $E$ | 210000,00 | MPa | `[cat]` |
| Coeficiente de Poisson | $\nu$ | 0,3000 | – | `[cat]` |
| Massa específica do aço | $\rho$ | 7850,00 | kg/m³ | `[cat]` |
| Tensão de escoamento (ASTM A36) | $S_{\mathrm{y}}$ | 250,00 | MPa | `[cat]` |
| Elementos sólidos CTETRA4 | $N_{\mathrm{el}}$ | 601999 | – | `[FEA]` |
| Graus de liberdade ativos | $N_{\mathrm{GDL}}$ | 380670 | – | `[FEA]` |
| Carga estática vertical total | $F_{\mathrm{z}}$ | 2373,65 | N | `[FEA]` |
| Pressão média na borda direita do Vão 2 | $q_{\mathrm{eq}}$ | 5,84 | kPa | `[FEA]` |
| Deslocamento máximo FEA (Grid 2782) | $w_{\mathrm{FEA}}$ | 0,0313 | mm | `[FEA]` |
| Compliance baseline (OptiStruct) | $C_{\mathrm{V2}}$ | 5,88 | N·mm | `[FEA]` |
| Espessura da chapa na topologia (3/16'') | $t_{\mathrm{top}}$ | 4,76 | mm | `[CAD]` |
| Massa cheia do Design Space (PSOLID 1) | $m_{\mathrm{des0}}$ | 45,21 | kg | `[OptiStruct]` |
| Massa fixa do Non-Design Space (PSOLID 2) | $m_{\mathrm{nd}}$ | 0,2750 | kg | `[OptiStruct]` |
| Carga total no deck SIMP (13 pontos) | $F_{\mathrm{top}}$ | 1950,00 | N | `[OptiStruct]` |
| Membro mínimo (DTPL MEMBSIZ) | $d_{\mathrm{min}}$ | 10,00 | mm | `[OptiStruct]` |
| Limite de flecha no Vão 2 (L_2/500) | $w_{\mathrm{lim}}$ | 0,7534 | mm | `[req.]` |
| Fator de segurança estático mínimo (1g) | $FS_{\mathrm{1g}}$ | 2,00 | – | `[req.]` |
| Fator de segurança dinâmico mínimo (3g) | $FS_{\mathrm{3g}}$ | 1,50 | – | `[req.]` |
| Fator de forma em flexão (nervuras/abas) | $\varphi$ | 3,50 | – | `[adotado]` |

### Folha 1 — Modelo baseline (7,93 mm): cargas, apoios e vãos

As três faixas transversais de apoio (`SPC = 1`, face inferior `Z = 0`) dividem a chapa de `900 × 1.400 × 7,93 mm` em dois vãos livres em flexão (**Vão 1:** `L₁ = 308,9 mm`; **Vão Crítico 2:** `L₂ = 376,7 mm`). Como `L₂/t = 47,5 ≫ 20` e `X/t = 113,5`, aplica-se a teoria de placas finas de Kirchhoff-Love (*Roark*, Cap. 11; *Logan*, Cap. 12).

$$\frac{L_2}{t} \gg 20, \qquad m = \rho V, \qquad q_{eq} = \frac{F}{A_{car}} \tag{1.1}$$

| Grupo de carga (LOAD = 2) | Nós | Fz/nó [N] | F total [N] | F total [kgf] | Região e efeito estrutural |
|---|---:|---:|---:|---:|---|
| Grupo 1 (Vão 1 + transição) | 16155 | -0,030 | -484,65 | 49,4 | 336,3 N no Vão 1 (q ≈ 1,21 kPa) |
| Grupo 2 (Vão 2: centro + dir.) | 5192 | -0,200 | -1038,40 | 105,9 | 489,0 N centro + 437,2 N borda dir. (q ≈ 5,84 kPa) |
| Grupo 3 (Vão 2: faixa esq.) | 4872 | -0,018 | -87,70 | 8,9 | Baixa intensidade na borda esquerda (q ≈ 1,61 kPa) |
| Grupo 4 (Sobre Apoio 2) | 2543 | -0,300 | -762,90 | 77,8 | Integralmente sobre SPC (compressão direta) |

- **Parcela atuante sobre os vãos livres:** `56,0 %` (`44 %` descarrega diretamente sobre os apoios SPC) · **Peso próprio (fora do card GRAV):** `742,8 N` · **Resíduo MUMPS:** `ε = 1,22·10⁻¹²`.

### Folha 2 — Resultados FEA baseline e validação analítica (Roark & Shigley)

$$D = \frac{E\,t^3}{12(1 - \nu^2)}, \qquad EI_b = \frac{E\,t^3}{12} \tag{2.1}$$

$$w_{an} = \frac{q_{eq}\,L_2^4}{384\,D}, \qquad M_{eng} = \frac{q_{eq}\,L_2^2}{12}, \qquad \sigma_{\max} = \frac{6\,M_{eng}}{t^2} \tag{2.2}$$

$$FS_{1g} = \frac{S_y}{\sigma_{\max}}, \qquad FS_{3g} = \frac{FS_{1g}}{3} \tag{2.3}$$

| Grandeza (Vão Crítico 2) | Símbolo | Analítico (Roark) | FEA (OptiStruct) | Unidade | Origem |
|---|:---:|---:|---:|:---:|:---:|
| Rigidez flexural da placa | $D$ | 9,59·10⁶ | — | N·mm | [2.1] |
| Rigidez de borda livre | $EI_b$ | 8,73·10⁶ | — | N·mm | [2.1] |
| Deslocamento máximo (placa) | $w$ | 0,0372 | 0,0313 | mm | [2.2] |
| Deslocamento máximo (borda livre) | $w_b$ | 0,0409 | 0,0313 | mm | [2.2] |
| Diferença FEA × analítico | — | -15,9 | — | % | shear locking + placa |
| Tensão máxima no engaste | $\sigma_{\max}$ | 8,15 | — | MPa | [2.2] |
| Fator de segurança estático (1g, A36) | $FS_{1g}$ | 30,7 | — | – | [2.3] |
| Fator de segurança dinâmico (3g, A36) | $FS_{3g}$ | 10,2 | — | – | [2.3] |

### Folha 3 — Estudo paramétrico de espessura e fator de forma (Ashby §12.6)

$$M_1 = \frac{E^{1/3}}{\rho}, \qquad M_2 = \frac{S_y^{1/2}}{\rho} \tag{3.1}$$

$$w(t,\varphi) = \frac{w_0}{\varphi}\left(\frac{t_0}{t}\right)^3, \qquad \sigma(t,\varphi) = \frac{\sigma_0}{\sqrt{\varphi}}\left(\frac{t_0}{t}\right)^2 \tag{3.2}$$

| Configuração | t [mm] | φ [–] | Massa [kg] | Red. [%] | w_máx [mm] | σ_máx [MPa] | FS 1g | FS 3g |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline V2 (chapa plana) | 7,93 | 1,0 | 75,72 | -0,0 | 0,0313 | 8,2 | 30,7 | 10,2 |
| Alt. 1 — Chapa plana 3/16'' | 4,76 | 1,0 | 45,45 | -40,0 | 0,1446 | 22,6 | 11,1 | 3,7 |
| Alt. 2 — Chapa plana fina | 3,00 | 1,0 | 28,65 | -62,2 | 0,5775 | 56,9 | 4,4 | 1,5 |
| Alt. 3 — Alvo 3,0 mm + nervuras | 3,00 | 3,5 | 28,65 | -62,2 | 0,1650 | 30,4 | 8,2 | 2,7 |
| Alt. 4 — Ultra-leve 2,5 mm + nerv. | 2,50 | 3,5 | 23,87 | -68,5 | 0,2851 | 43,8 | 5,7 | 1,9 |

![Ashby Stiffness, Safety Factor and Mass Trade-off](./images/12_memorial_ashby_curves.png)

### Folhas 4 e 5 — Otimização topológica SIMP (chapa 4,76 mm), convergência e Pareto

$$\min_{\rho} C(\rho) = \mathbf{f}^T\mathbf{u}(\rho), \qquad E_e = \rho_e^p E_0 \ (p=3), \qquad \frac{\sum_e \rho_e V_e}{V_{des}} \le f_{\max}, \qquad 0{,}01 \le \rho_e \le 1 \tag{4.1}$$

| Métrica SIMP (PSOLID 1 + 2) | Caso 60 % (.out) | Caso 40 % (_001.out) | Unidade |
|---|---:|---:|:---:|
| Restrição MASSFRAC (PSOLID 1) | 0,60 | 0,40 | – |
| Massa final total (Design + Non-Design) | 27,40 | 18,36 | kg |
| Redução vs. chapa 3/16'' (45,48 kg) | -39,8 | -59,6 | % |
| Redução acumulada vs. baseline 7,93 mm | -63,8 | -75,8 | % |
| Compliance inicial (Iter. 0) → final | 430,52 → 157,74 | 960,06 → 161,98 | N·mm |
| Ganho de rigidez (C₀ / C_f) | 2,73 | 5,93 | × |
| Índice de discretização (0/1) | 0,90 (87,0 %) | 0,92 (94,1 %) | – |
| Violação máxima / iterações | 0,00044 % (6 iter.) | 0,00000 % (12 iter.) | – |

![SIMP Convergence and Mass Pareto](./images/13_memorial_simp_convergence_pareto.png)

### Folha 6 — Auditoria crítica FEA e diretrizes DFM para V3

- **Elemento `CTETRA4` vs. Casca 2D (`CQUAD4`/`PSHELL`):** com `L/t = 113,5`, extrair a superfície média elimina *shear locking*, reduz o modelo de ~602 mil para ~20 mil elementos e habilita Otimização Topográfica direta.
- **Cargas nodais vs. `PLOAD4`/`RBE3`:** substituir forças nodais constantes/pontuais por acoplamento `RBE3` nos furos *Non-Design* e incluir peso próprio (`GRAV`), casos dinâmicos `2,5g–3g`, torção e análise modal (`EIGRL`).
- **Manufatura em chapa CNC (`PATRN` + `EXTRUDE`):** ajustar simetria para plano lateral `X = 450 mm` `(1,0,0)` com `EXTRUDE` em Z, reconstruir via OSSmooth (`ρ ≥ 0,30`) com raios `R ≥ 15–20 mm` e abas dobradas de `25–30 mm` nas bordas livres.

### Folha 7 — Verificações e conferência do modelo (25/25 OK)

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

### Pendências e limitações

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
