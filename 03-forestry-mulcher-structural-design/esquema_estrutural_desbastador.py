"""Esquema estrutural e diagrama de corpo livre do conjunto rotativo do desbastador florestal 70 cm (A3 paisagem).

Desenha o corte longitudinal cotado (polia Ø160, eixo esquerdo, cubo esquerdo 2× SKF 32008 X, flange esquerdo 8× M12,
tubo central Ø203,2×3 mm com 14 anéis e 13 dentes Ø390 mm, flange direito, cubo direito 2× SKF 32008 X, eixo direito),
as seções críticas A/B/C, o diagrama de corpo livre com cargas e reações, tabela de materiais e carimbo técnico.
Lê projeto_estrutural_desbastador_resultados.json e grava .pdf, .svg e .png.
"""
import json
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

PASTA = Path(__file__).resolve().parent
R = json.loads((PASTA / "projeto_estrutural_desbastador_resultados.json").read_text(encoding="utf-8"))
SAIDA = PASTA / "Esquema estrutural - Desbastador florestal 70 cm"

fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 420)
ax.set_ylim(0, 297)
ax.set_aspect("equal")
ax.axis("off")

K = "#111111"
VERDE = "#375623"
AZUL = "#1f4e79"
VERM = "#b3261e"
CINZA = "#595959"
LAR = "#c55a11"
ENV = (0, (6, 1.5, 1.2, 1.5))

def _f(x, n=1):
    return ("%.*f" % (n, x)).replace(".", ",")

def ln(*pts, lw=0.9, ls="-", cor=K, z=2):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=cor, lw=lw, ls=ls, zorder=z)

def caixa(x, y, w, h, lw=0.8, ls="-", fc="white", ec=K, z=3):
    ax.add_patch(Rectangle((x, y), w, h, fill=fc is not None, fc=fc or "none", ec=ec, lw=lw, ls=ls, zorder=z))

def txt(x, y, s, size=5.4, cor=K, ha="center", va="center", weight="normal", style="normal"):
    ax.text(x, y, s, fontsize=size, color=cor, ha=ha, va=va, fontweight=weight, style=style, family="DejaVu Sans", zorder=8)

def seta(x0, y0, x1, y1, cor=K, lw=1.0, cab=2.4):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.32", color=cor, lw=lw), zorder=7)

def cota_h(x0, x1, y, lbl, y_ref=None):
    if y_ref is not None:
        ln((x0, y_ref), (x0, y + (2 if y > y_ref else -2)), lw=0.35, cor=CINZA)
        ln((x1, y_ref), (x1, y + (2 if y > y_ref else -2)), lw=0.35, cor=CINZA)
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops=dict(arrowstyle="<->", color=CINZA, lw=0.55), zorder=6)
    txt((x0 + x1) / 2, y + 2.6, lbl, size=4.9, cor=CINZA)

# moldura A3
caixa(5, 5, 410, 287, lw=1.2, fc=None)

# =====================================================================================================================
# 1. Corte longitudinal do conjunto rotativo (metade superior: y_axis = 212 mm)
# Escala visual: 1 mm desenho ≈ 0,24 mm real (x=22..282 representa ~1080 mm)
# =====================================================================================================================
YC = 210.0
txt(18, 282, "1. ARRANJO MECÂNICO E SEÇÕES CRÍTICAS (CORTE LONGITUDINAL — COTAS DO CAD V4)",
    size=7.0, weight="bold", ha="left", cor=VERDE)

# linha de centro
ln((14, YC), (288, YC), lw=0.55, ls=ENV, cor=CINZA, z=1)

# coordenadas X no desenho (mm)
X_POL_0, X_POL_1 = 22.0, 34.0        # polia movida Ø160 (na ponta Ø38,1)
X_EIXO_E0 = 20.0                     # ponta esquerda do eixo esquerdo
X_ROSCA_E = 38.0                     # início rosca M40x1,5
X_MANC_E0, X_MANC_E1 = 43.0, 67.0    # cubo esquerdo (2x SKF 32008 X, L=98 mm)
X_COL_E0, X_COL_E1 = 67.0, 75.0      # colar Ø53,98 + flange esquerdo (4,76 mm)
X_TUBO_0, X_TUBO_1 = 75.0, 225.0     # tubo central Ø203,2x3,0 mm (L = 717 mm)
X_COL_D0, X_COL_D1 = 225.0, 233.0    # flange direito + colar Ø53,98
X_MANC_D0, X_MANC_D1 = 233.0, 257.0  # cubo direito (2x SKF 32008 X)
X_EIXO_D1 = 264.0                    # ponta roscada M40x1,5 direita

# polia movida Ø160 (em balanço)
caixa(X_POL_0, YC - 26, X_POL_1 - X_POL_0, 52, lw=0.9, fc="#e9ecef")
ln((X_POL_0 + 3, YC - 26), (X_POL_0 + 3, YC + 26), lw=0.4, cor=CINZA)
ln((X_POL_1 - 3, YC - 26), (X_POL_1 - 3, YC + 26), lw=0.4, cor=CINZA)
txt((X_POL_0 + X_POL_1) / 2, YC + 31, "Polia movida\nØ160 mm (2×BX)", size=4.8, weight="bold")

# eixo esquerdo (Ø38,1 -> Ø40,0 -> Ø53,98)
caixa(X_EIXO_E0, YC - 5.5, X_ROSCA_E - X_EIXO_E0, 11.0, lw=0.85, fc="#f8f9fa")        # Ø38,10 (L=60)
caixa(X_ROSCA_E, YC - 6.2, X_COL_E0 - X_ROSCA_E, 12.4, lw=0.85, fc="#f8f9fa")         # Ø40,00 (rosca + rol.)
caixa(X_COL_E0, YC - 8.5, X_COL_E1 - X_COL_E0, 17.0, lw=0.85, fc="#f8f9fa")           # Ø53,98 (L=27,35)
# rasgo de chaveta 7,93 mm
caixa(X_POL_0 + 1, YC + 3.0, 11.0, 2.5, lw=0.6, fc="#adb5bd", z=5)

# cubo esquerdo (2x SKF 32008 X em arranjo O)
caixa(X_MANC_E0, YC - 16.0, X_MANC_E1 - X_MANC_E0, 32.0, lw=0.8, fc="none", ls=ENV)
for xb in (X_MANC_E0 + 2.5, X_MANC_E1 - 9.5):
    caixa(xb, YC + 6.2, 7.0, 6.8, lw=0.7, fc="#dce6f1", z=4)
    caixa(xb, YC - 13.0, 7.0, 6.8, lw=0.7, fc="#dce6f1", z=4)
    ln((xb, YC + 6.2), (xb + 7, YC + 13.0), lw=0.45, z=5)
    ln((xb + 7, YC + 6.2), (xb, YC + 13.0), lw=0.45, z=5)
    ln((xb, YC - 13.0), (xb + 7, YC - 6.2), lw=0.45, z=5)
    ln((xb + 7, YC - 13.0), (xb, YC - 6.2), lw=0.45, z=5)
txt((X_MANC_E0 + X_MANC_E1) / 2, YC - 21.5, "Cubo E (FIXO)\n2× SKF 32008 X\n7× M16 (chapa 7,93)", size=4.6, cor=AZUL)

# flange esquerdo + parafusos 8x M12
caixa(X_COL_E1 - 2.2, YC - 25.0, 2.2, 50.0, lw=0.85, fc="#dee2e6", z=4)
txt(X_COL_E1 - 1.0, YC + 30.5, "Flange E\nØ170×4,76\n8× M12", size=4.4)

# tubo central Ø203,2 x 3,0 mm + 14 anéis + 13 dentes
caixa(X_TUBO_0, YC - 28.0, X_TUBO_1 - X_TUBO_0, 56.0, lw=1.0, fc="#f1f3f5")
ln((X_TUBO_0, YC - 25.0), (X_TUBO_1, YC - 25.0), lw=0.45, ls="--", cor=CINZA)
ln((X_TUBO_0, YC + 25.0), (X_TUBO_1, YC + 25.0), lw=0.45, ls="--", cor=CINZA)
# anéis externos e dentes representativos
for i in range(1, 14):
    xx = X_TUBO_0 + i * (X_TUBO_1 - X_TUBO_0) / 14.0
    ln((xx, YC - 33.5), (xx, YC + 33.5), lw=0.45, cor="#6c757d", z=4)
    if i % 2 == 1:
        caixa(xx - 2.2, YC + 28.0, 4.4, 15.0, lw=0.7, fc="#ced4da", z=5)
    else:
        caixa(xx - 2.2, YC - 43.0, 4.4, 15.0, lw=0.7, fc="#ced4da", z=5)
txt((X_TUBO_0 + X_TUBO_1) / 2, YC + 4.0, "Tubo central Ø203,2 × 3,0 mm (L = 717 mm)", size=5.5, weight="bold")
txt((X_TUBO_0 + X_TUBO_1) / 2, YC - 3.5, "14 anéis Ø257,2 × 4,76 · 5 discos internos · 13 coquinhos + 13 dentes (Ø corte 390 mm)", size=4.7)
txt((X_TUBO_0 + X_TUBO_1) / 2, YC - 10.5, "Massa rotativa: %s kg  ·  J = %s kg·m²  ·  2.032 rpm (41,5 m/s)"
    % (_f(R["entradas"]["massa_rotor_kg"], 1), _f(R["entradas"]["J_rotor_kgm2"], 3)), size=4.7, cor=VERDE, weight="bold")

# flange direito + eixo direito + cubo direito (flutuante)
caixa(X_COL_D0, YC - 25.0, 2.2, 50.0, lw=0.85, fc="#dee2e6", z=4)
txt(X_COL_D0 + 1.0, YC + 30.5, "Flange D\nØ170×4,76\n8× M12", size=4.4)
caixa(X_COL_D0, YC - 8.5, X_COL_D1 - X_COL_D0, 17.0, lw=0.85, fc="#f8f9fa")
caixa(X_COL_D1, YC - 6.2, X_EIXO_D1 - X_COL_D1, 12.4, lw=0.85, fc="#f8f9fa")
caixa(X_MANC_D0, YC - 16.0, X_MANC_D1 - X_MANC_D0, 32.0, lw=0.8, fc="none", ls=ENV)
for xb in (X_MANC_D0 + 2.5, X_MANC_D1 - 9.5):
    caixa(xb, YC + 6.2, 7.0, 6.8, lw=0.7, fc="#dce6f1", z=4)
    caixa(xb, YC - 13.0, 7.0, 6.8, lw=0.7, fc="#dce6f1", z=4)
    ln((xb, YC + 6.2), (xb + 7, YC + 13.0), lw=0.45, z=5)
    ln((xb + 7, YC + 6.2), (xb, YC + 13.0), lw=0.45, z=5)
    ln((xb, YC - 13.0), (xb + 7, YC - 6.2), lw=0.45, z=5)
    ln((xb + 7, YC - 13.0), (xb, YC - 6.2), lw=0.45, z=5)
txt((X_MANC_D0 + X_MANC_D1) / 2, YC - 21.5, "Cubo D (FLUTUANTE*)\n2× SKF 32008 X\n7× M16 (chapa 7,93)", size=4.6, cor=AZUL)

# marcação das 3 seções críticas do eixo esquerdo (A, B, C)
for xs, lbl, dy in [(28.0, "Seção A\n(chaveta Ø38,1)", -40), (41.0, "Seção B\n(rosca/Ø40)", 45), (67.0, "Seção C\n(ressalto Ø54→40)", 45)]:
    ln((xs, YC - 15 if dy < 0 else YC + 15), (xs, YC + dy * 0.72), lw=0.65, ls="--", cor=VERM, z=6)
    txt(xs, YC + dy * 0.85, lbl, size=4.6, cor=VERM, weight="bold")

# cotas principais
cota_h(X_TUBO_0, X_TUBO_1, 152.0, "L_tubo = 717 mm", y_ref=182.0)
cota_h(55.0, 245.0, 141.0, "L_manc = 835 mm (entre centros dos cubos)", y_ref=194.0)
cota_h(28.0, 55.0, 141.0, "a = 80 mm", y_ref=184.0)

# =====================================================================================================================
# 2. Diagrama de corpo livre (metade inferior: y = 78 mm)
# =====================================================================================================================
YD = 78.0
txt(18, 126, "2. DIAGRAMA DE CORPO LIVRE — CARGAS DE PROJETO E REAÇÕES NOS MANCAIS",
    size=7.0, weight="bold", ha="left", cor=VERDE)

ln((28, YD), (245, YD), lw=2.2, cor=K, z=3)
# apoios (triângulos em x=55 e x=245)
for xa, lbl in [(55.0, "R_E (Cubo E)"), (245.0, "R_D (Cubo D)")]:
    ax.add_patch(Polygon([(xa, YD), (xa - 4.5, YD - 8), (xa + 4.5, YD - 8)], closed=True, fc="#dce6f1", ec=AZUL, lw=0.8, zorder=4))
    seta(xa, YD - 24, xa, YD - 9, cor=AZUL, lw=1.2)
    txt(xa, YD - 28, lbl, size=5.2, cor=AZUL, weight="bold")

# força da correia em balanço (x=28)
seta(28, YD + 24, 28, YD + 2, cor=VERM, lw=1.2)
txt(28, YD + 30, "F_corr\n%s N (cont.)\n%s N (pico)" % (_f(R["cargas"]["F_corr_cont"], 0), _f(R["cargas"]["F_corr_pico"], 0)),
    size=4.8, cor=VERM, weight="bold")

# peso próprio + desbalanceamento G16 + corte (centro x=150)
seta(150, YD + 26, 150, YD + 2, cor=LAR, lw=1.2)
txt(150, YD + 33, "W + F_desb (G16) + F_corte\nW = %s N · F_desb = %s N · F_c = %s N"
    % (_f(R["cargas"]["W_rotor_N"], 0), _f(R["cargas"]["F_desb_G16_N"], 0), _f(R["cargas"]["F_corte_cont_N"], 0)),
    size=4.8, cor=LAR, weight="bold")

# carga de impacto em um dente (Caso 3 — em x=115)
seta(112, YD - 24, 112, YD - 2, cor=VERM, lw=1.3)
txt(112, YD - 31, "Caso 3 — Impacto em 1 dente (stall inercial)\nF_imp = %s kN · T_imp = %s N·m"
    % (_f(R["cargas"]["F_imp_N"] / 1000.0, 2), _f(R["cargas"]["T_imp_Nm"], 0)), size=4.8, cor=VERM, weight="bold")

# caixa resumo das reações nos casos
caixa(18, 12, 268, 28, lw=0.6, fc="#f8f9fa", ec=CINZA)
txt(22, 36, "Resumo de reações e solicitações críticas:", size=5.4, weight="bold", ha="left", cor=VERDE)
txt(22, 30, "• Caso 1 (Contínuo 175 bar): R_E = %s N | R_D = %s N | M_max,eixo = %s N·m | T_rolo = %s N·m | L_10h (E) = %s h"
    % (_f(R["casos"]["continuo"]["R_E_N"], 0), _f(R["casos"]["continuo"]["R_D_N"], 0),
       _f(R["casos"]["continuo"]["M_eixo_E_Nm"], 1), _f(R["entradas"]["T_rolo_cont_Nm"], 1),
       _f(R["rolamentos"]["L10h_cont_E"], 0)), size=4.9, ha="left")
txt(22, 24, "• Caso 2 (Pico alívio 195 bar): R_E = %s N | R_D = %s N | n_fadiga eixo E (Goodman, Seção B/C) = %s | n_y = %s"
    % (_f(R["casos"]["pico"]["R_E_N"], 0), _f(R["casos"]["pico"]["R_D_N"], 0),
       _f(R["eixo_E"]["n_f_min"], 2), _f(R["eixo_E"]["n_y_min"], 2)), size=4.9, ha="left")
txt(22, 18, "• Caso 3 (Impacto inercial em 1 dente): F_imp = %s kN | s_0 rolamento = %s | n_tubo = %s | τ_solda coquinho = %s MPa"
    % (_f(R["cargas"]["F_imp_N"] / 1000.0, 2), _f(R["rolamentos"]["s0_impacto"], 2),
       _f(R["tubo"]["n_y_impacto"], 2), _f(R["soldas"]["tau_coq_imp_MPa"], 1)), size=4.9, ha="left")

# =====================================================================================================================
# 3. Coluna direita: Tabela de peças estruturais, Notas, Pendências e Carimbo
# =====================================================================================================================
CX0, CX1 = 300.0, 413.0
caixa(CX0, 128.0, CX1 - CX0, 162.0, lw=0.6, fc=None)
txt(CX0 + 2, 286.0, "Componentes estruturais verificados", size=6.2, weight="bold", ha="left")
y = 279.0
txt(CX0 + 2, y, "item", size=4.6, weight="bold", ha="left")
txt(CX0 + 13, y, "componente / material", size=4.6, weight="bold", ha="left")
txt(CX1 - 1.5, y, "critério / resultado", size=4.6, weight="bold", ha="right")
ln((CX0, y - 1.8), (CX1, y - 1.8), lw=0.4)
y -= 4.5
itens = [
    ("E1", "Eixo esquerdo (AISI 1045 CD)", "n_f = %s · n_y = %s" % (_f(R["eixo_E"]["n_f_min"], 2), _f(R["eixo_E"]["n_y_min"], 2))),
    ("E2", "Eixo direito (AISI 1045 CD)", "n_f = %s · θ = %s mrad" % (_f(R["eixo_D"]["n_f"], 2), _f(R["eixo_D"]["theta_mrad"], 2))),
    ("R1/2", "Rolamentos 4× SKF 32008 X", "L_10h = %s h · s_0 = %s" % (_f(R["rolamentos"]["L10h_cont_E"], 0), _f(R["rolamentos"]["s0_impacto"], 2))),
    ("T1", "Tubo central Ø203,2×3 (AISI 1020)", "n_y,imp = %s · n_flamb = %s" % (_f(R["tubo"]["n_y_impacto"], 2), _f(R["tubo"]["n_flamb_torc"], 1))),
    ("S1", "Solda coquinho/dente (ER70S-6)", "τ_imp = %s MPa · FAT OK" % _f(R["soldas"]["tau_coq_imp_MPa"], 1)),
    ("S2", "Solda eixo–flange Ø53,98", "τ_imp = %s MPa" % _f(R["soldas"]["tau_flange_imp_MPa"], 1)),
    ("C1", "Chaveta 7,93×7,93×50 (1045)", "n_cis = %s · n_esm = %s" % (_f(R["unioes"]["n_chav_cis"], 1), _f(R["unioes"]["n_chav_esm"], 1))),
    ("P1", "Flanges: 8× M12 cl. 8.8 (por lado)", "n_atrito = %s (pico)" % _f(R["unioes"]["n_flange_atrito"], 1)),
    ("P2", "Cubos: 7× M16 cl. 8.8 (por lado)", "n_cis = %s (impacto)" % _f(R["unioes"]["n_cubo_imp"], 1)),
    ("P3", "Pino conexão Ø30 (AISI 1020)", "n_cis = %s (3g)" % _f(R["unioes"]["n_pino_cis"], 1)),
    ("D1", "Dinâmica: 1ª velocidade crítica", "n_cr = %s rpm (%s× n_op)" % (_f(R["dinamica"]["n_cr_rpm"], 0), _f(R["dinamica"]["razao_ncr"], 1))),
    ("D2", "Balanceamento ISO 21940-11", "G 16 (U ≤ %s g·mm)" % _f(R["dinamica"]["U_per_gmm"], 0)),
]
for cod, desc, res_ in itens:
    txt(CX0 + 2, y, cod, size=4.4, ha="left", weight="bold")
    txt(CX0 + 13, y, desc, size=4.3, ha="left")
    txt(CX1 - 1.5, y, res_, size=4.3, ha="right")
    y -= 11.2

caixa(CX0, 88.0, CX1 - CX0, 36.0, lw=0.6, fc=None)
txt(CX0 + 2, 120.5, "Notas de projeto", size=5.8, weight="bold", ha="left")
notas = (
    "1. Materiais conforme listas de produção CAD V4 (AISI 1045 CD nos eixos e flanges; "
    "AISI 1020 nos cubos, tubo, carcaça e pinos; consumível ER70S-6 nas soldas).\n"
    "2. Cargas operacionais acopladas ao Memorial Hidráulico (n_rolo = 2.032 rpm, T_cont = 36,6 N·m, "
    "F_corr = 715 N; polias Ø140 → Ø160 mm).\n"
    "3. *Cubo direito deve permitir folga axial (montagem flutuante) para ΔL térmico ≈ 0,34 mm."
)
for k, l_ in enumerate(textwrap.wrap(notas, 64)):
    txt(CX0 + 2, 115.5 - 3.3 * k, l_, size=4.4, ha="left")

caixa(CX0, 50.0, CX1 - CX0, 35.0, lw=0.6, fc=None)
txt(CX0 + 2, 81.5, "Pendências e ações recomendadas", size=5.8, weight="bold", ha="left", cor=VERM)
pend = (
    "Especificar raio de concordância r ≥ 1,5 mm nos ressaltos dos eixos Ø53,98→40→38,1 mm "
    "(ausente no desenho V4); adotar filete h ≥ 6 mm contínuo nos coquinhos (WPS ER70S-6, ISO 5817-C); "
    "garantir cubo direito flutuante axialmente; executar balanceamento dinâmico ISO 21940-11 G 16 após soldagem."
)
for k, l_ in enumerate(textwrap.wrap(pend, 64)):
    txt(CX0 + 2, 76.5 - 3.3 * k, l_, size=4.5, ha="left", cor=VERM)

caixa(CX0, 8.0, CX1 - CX0, 39.0, lw=0.9, fc=None)
txt((CX0 + CX1) / 2, 41.5, "Desbastador florestal de tambor 70 cm", size=7.5, weight="bold")
txt((CX0 + CX1) / 2, 36.2, "Memorial estrutural: eixos, SKF 32008 X, tubo, soldas, uniões e vibração", size=5.2)
ln((CX0, 32.5), (CX1, 32.5), lw=0.5)
campos = [("Documento", "Esquema estrutural — Desbastador 70 cm"), ("Normas", "Shigley · ISO 281 · AWS · IIW"),
          ("Revisão", R["revisao"]), ("Projeto", "Fabrício Martins"),
          ("Cálculo", "projeto_estrutural_desbastador.ipynb"), ("Folha", "A3 · 1/1 · sem escala")]
for k, (a_, b_) in enumerate(campos):
    cxx = CX0 + 2 + (k % 2) * 56.5
    cyy = 28.5 - (k // 2) * 7.0
    txt(cxx, cyy, a_, size=4.4, ha="left", cor=CINZA)
    txt(cxx, cyy - 3.2, b_, size=5.2, ha="left")
ln(((CX0 + CX1) / 2 + 0.25, 32.5), ((CX0 + CX1) / 2 + 0.25, 8.0), lw=0.4)

for ext in ("pdf", "svg", "png"):
    fig.savefig(str(SAIDA) + "." + ext, dpi=200 if ext == "png" else None)
print("Esquema estrutural gravado:", SAIDA.name + ".pdf/.svg/.png")
