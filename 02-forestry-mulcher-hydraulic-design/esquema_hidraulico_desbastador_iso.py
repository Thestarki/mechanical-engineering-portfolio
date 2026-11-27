"""Esquema hidráulico do desbastador florestal 70 cm em símbolos ISO 1219-1 (folha A3 paisagem).

Motor a combustão 23 hp → bomba de engrenagens 11,3 cm³ → alívio 195 bar → comando 4/3 centro motor proporcional →
manifold de proteção (anti-cavitação B→A 0,5 bar + choque cross-port A→B 205 bar) → motor 14 cm³ com dreno externo L →
polias Ø140→Ø160 → tambor florestal 70 cm; retorno por trocador ar-óleo com by-pass e filtro de retorno.
Lê projeto_hidraulico_desbastador_resultados.json e componentes_desbastador.py; usa primitivas de iso_simbolos.py.
Grava "Esquema hidraulico - Desbastador florestal 70 cm" em .pdf, .svg e .png (A3).
"""
import math
import textwrap

from componentes_desbastador import PASTA, _f, carregar, componentes
from iso_simbolos import *  # noqa: F401,F403 (fig, ax, primitivas)

R = carregar()
SAIDA = PASTA / "Esquema hidraulico - Desbastador florestal 70 cm"
aj = R["ajustes"]
b = R["bomba"]
m = R["motor_hid"]
tr = R["transmissao"]
ro = R["rotor"]
te = R["termico"]
fi = R["filtro"]
mc = R["motor_comb"]

ENV = (0, (6, 1.5, 1.2, 1.5))          # envoltória de conjunto

# moldura A3
caixa(5, 5, 410, 287, lw=1.2, fc=None)

# =====================================================================================================================
# 1. Reservatório 1.0 (base da folha, esquerda ao centro-direita)
# =====================================================================================================================
# linha de nível simbólica do reservatório principal (x=28..286, y=14..26)
ln((28, 25), (28, 12), (286, 12), (286, 25), lw=LW * 0.9)
ln((28, 22), (286, 22), lw=0.45, ls=(0, (6, 3)))         # nível de óleo
ln((160, 12), (160, 20), lw=0.7)                         # chicana interna (2/3 altura)
item(32, 16.5, "1.0", ha="left")
txt(41, 16.5, "reservatório %s L (%s L tot.)" % (_f(te["V_tanque_util"]), _f(te["V_tanque_total"])), fontsize=4.7, ha="left")
txt(164, 16.5, "chicana interna · ISO VG 46", fontsize=4.7, ha="left")

# acessórios do reservatório: 1.1 respiro, 1.2 visor, 1.3 TT1
# 1.1 respiro filtrante
ln((118, 25), (118, 30), lw=LS_)
filtro_simb(118, 34, s=3.6, vert=True)
item(118, 41.0, "1.1")
txt(118, 44.5, "respiro 3–10 µm", fontsize=4.4)
# 1.2 visor nível/termômetro
caixa(135, 26, 3.6, 10, lw=LS_)
ln((136.8, 27.5), (136.8, 34.5), lw=0.4)
item(136.8, 40.5, "1.2")
txt(136.8, 44.0, "visor", fontsize=4.4)
# 1.3 sensor de temperatura TT1
ax.add_patch(Circle((152, 31.5), 2.5, fc="white", ec=K, lw=LS_, zorder=5))
txt(152, 31.5, "T", fontsize=5.0)
ln((152, 29.0), (152, 22.0), lw=LP)
item(152, 37.5, "1.3")
txt(152, 41.0, "TT1 %s °C" % _f(te["T_oil_max"]), fontsize=4.4)

# =====================================================================================================================
# 2. Unidade de potência: motor 2.0, acoplamento 2.1, bomba 3.0, tela 1.4, alívio 4.0
# =====================================================================================================================
XP, YPB = 74.0, 56.0
# tela de sucção 1.4 submersa -> bomba 3.0
ln((XP, 17.0), (XP, 28.0))
filtro_simb(XP, 32.0, s=4.0, vert=True)
ln((XP, 36.0), (XP, YPB - 7.5))
item(XP - 7.5, 32.0, "1.4", ha="right")
txt(XP - 7.5, 28.5, "tela 90 µm (M90)", fontsize=4.4, ha="right")

# motor a combustão 2.0 + acoplamento 2.1
caixa(16, YPB - 7.5, 26, 15, lw=LW * 0.8)
txt(29, YPB + 2.5, "M", fontsize=9.5, fontweight="bold")
txt(29, YPB - 3.3, "B&S %s hp · %s rpm" % (_f(mc["P_bruta_hp"]), _f(mc["n_rpm"])), fontsize=4.3)
item(29, YPB + 10.5, "2.0")
ln((42, YPB), (XP - 7.5, YPB), lw=LW * 1.6)
ax.add_patch(Circle((54, YPB), 1.6, fc="white", ec=K, lw=LS_, zorder=5))
item(54, YPB + 4.8, "2.1")
txt(54, YPB - 4.4, "i = 1,00", fontsize=4.6)

# bomba 3.0 (deslocamento fixo)
maquina(XP, YPB, r=7.5, tipo="bomba", var=False)
item(XP + 10.5, YPB + 7.0, "3.0", ha="left")
txt(29, YPB - 11.5, "bomba engren. %s cm³\n%s rpm · %s L/min"
    % (_f(b["VD"], 1), _f(b["n_rpm"]), _f(b["Q"], 1)), fontsize=4.6, va="top")

# linha P saindo da bomba + alívio principal 4.0 + M1
YP0 = 84.0
ln((XP, YPB + 7.5), (XP, 118.0))
ponto(XP, YP0)
ln((XP, YP0), (104.0, YP0))
alivio(104.0, YP0, 104.0, 58.0, ajuste="", lado=1)
ln((104.0, 58.0), (104.0, 18.0))
item(97.5, 71.0, "4.0", ha="right")
txt(114.0, 68.0, "%s bar (PVP 157B5012)\nabert. plena 200 bar" % _f(aj["alivio_principal"]), fontsize=4.1, ha="left")
tomada(XP, 96.0, "M1", lado=-1)
txt(XP - 13.0, 96.0, "0–250 bar", fontsize=4.3, ha="right")

# =====================================================================================================================
# 3. Comando 4/3 centro motor proporcional 5.0 (Danfoss PVG 32)
# =====================================================================================================================
CX0_V, CY0_V = 54.0, 118.0
S = 15.0
XC_V = 114.0
YV = 138.0
DXP = 4.6

# envoltória do comando 5.0 (Danfoss PVG 32: PVP + PVPX 5.2 + PVB + 2×PVLP 5.5 + PVEH)
caixa(58.0, 114.0, 128.0, 62.0, lw=0.7, ls=ENV, fc=None, z=1)
item(60.5, 172.5, "5.0", ha="left")
txt(60.5, 168.0, "Danfoss PVG 32 (Conceito B2 · 12 VDC)\nPVP 157B5012 · PVB 157B6238\nPVBS 157B7123 · PVS 157B2000", fontsize=4.1, ha="left", va="top", style="italic")
# 5.2 PVPX (solenoide NO descarga LS -> T dentro do PVP)
caixa(154.0, 120.0, 26.0, 11.0, lw=LS_, fc="white", z=4)
txt(167.0, 127.2, "PVPX (NO 12V)", fontsize=3.9, fontweight="bold")
txt(167.0, 122.8, "157B4236 · LS→T", fontsize=3.7)
item(154.0, 134.0, "5.2", ha="left")
pil((154.0, 125.5), (144.0, 125.5))
# 5.5 PVLP (2x choque/sucção backup 230 bar nas portas A/B do PVB)
caixa(154.0, 156.0, 26.0, 11.0, lw=LS_, fc="white", z=4)
txt(167.0, 163.2, "2× PVLP 230 bar", fontsize=3.9, fontweight="bold")
txt(167.0, 158.8, "157B2230 (A/B)", fontsize=3.7)
item(154.0, 170.0, "5.5", ha="left")
pil((154.0, 161.5), (144.0, 161.5))

# 3 quadrados da 4/3 (esquerda = avanço P→A, B→T; centro = neutro P bloq., A,B→T; direita = reverso P→B, A→T)
x0 = XC_V - 1.5 * S
for i in range(3):
    caixa(x0 + i * S, YV, S, S)

def _pbox(xb, yb):
    xm = xb + S / 2
    return dict(A=(xm - DXP, yb + S), B=(xm + DXP, yb + S), P=(xm - DXP, yb), T=(xm + DXP, yb))

# esquerda: P -> A, B -> T (trabalho normal do rolo)
pl = _pbox(x0, YV)
seta(*pl["P"], *pl["A"], cab=1.5)
seta(*pl["B"], *pl["T"], cab=1.5)
# centro: P bloqueada; A e B ligados a T (centro motor — roda-livre!)
pc = _pbox(x0 + S, YV)
bloqueio(*pc["P"], "baixo", t=2.0)
ln(pc["A"], (pc["A"][0], YV + 5.5), (pc["B"][0], YV + 5.5), lw=LS_, z=4)
ln(pc["B"], (pc["B"][0], YV + 5.5), lw=LS_, z=4)
ln((pc["T"][0], YV + 5.5), pc["T"], lw=LS_, z=4)
ponto(pc["T"][0], YV + 5.5)
# direita: P -> B, A -> T (reversão eventual para desatolamento em baixa)
pr = _pbox(x0 + 2 * S, YV)
seta(*pr["P"], *pr["B"], cab=1.5)
seta(*pr["A"], *pr["T"], cab=1.5)

# solenoide proporcional Y1 à esquerda + molas de centragem
mola(x0, YV + S * 0.72, x0 - 5.0, YV + S * 0.72, n=3, amp=0.9)
solenoide(x0 - 11.5, YV + 2.2, 6.5, 5.2, prop=True)
ln((x0, YV + 4.8), (x0 - 5.0, YV + 4.8), lw=LS_)
txt(x0 - 8.2, YV - 2.6, "PVEH 157B4092", fontsize=4.3)
mola(x0 + 3 * S, YV + S * 0.50, x0 + 3 * S + 5.5, YV + S * 0.50, n=3, amp=0.9)
# barras paralelas de proporcionalidade (ISO 1219-1)
ln((x0, YV + S + 1.5), (x0 + 3 * S, YV + S + 1.5), lw=LS_)
ln((x0, YV + S + 2.5), (x0 + 3 * S, YV + S + 2.5), lw=LS_)

# conexões P e T do comando
xP_cmd = XC_V - DXP
xT_cmd = XC_V + DXP
ln((XP, 118.0), (XP, 126.0), (xP_cmd, 126.0), (xP_cmd, YV))
txt(xP_cmd - 3.0, 132.0, "P", fontsize=5.0)
ln((xT_cmd, YV), (xT_cmd, 126.0), (224.0, 126.0), (224.0, 96.0))
txt(xT_cmd + 3.0, 132.0, "T", fontsize=5.0)
txt(xP_cmd - 3.0, YV + S + 5.2, "A", fontsize=5.0)
txt(xT_cmd + 3.0, YV + S + 5.2, "B", fontsize=5.0)

# =====================================================================================================================
# 4. Manifold de proteção 6.0 (anti-cavitação 6.1 + choque 6.2), motor 7.0, polias 7.1, tambor 7.2
# =====================================================================================================================
XA, XB = 94.0, 138.0
YM0, YM1 = 192.0, 234.0

# mangueiras principais A (pressão 5/8") e B (retorno 3/4") do comando ao manifold
ln((xP_cmd, YV + S), (xP_cmd, 182.0), (XA, 182.0), (XA, YM1 + 12.0))
ln((xT_cmd, YV + S), (xT_cmd, 182.0), (XB, 182.0), (XB, YM1 + 12.0))
txt(XA - 2.5, 185.5, "P · 5/8\" 2SN", fontsize=4.3, ha="right")
txt(XB + 2.5, 185.5, "R · 3/4\" 2SN", fontsize=4.3, ha="left")

# envoltória manifold 6.0
caixa(78.0, YM0, 76.0, YM1 - YM0 + 5.0, lw=0.7, ls=ENV, fc=None, z=1)
item(80.5, YM1 + 1.5, "6.0", ha="left")
txt(97.5, YM1 + 1.5, "manifold de proteção (junto ao motor)", fontsize=4.7, ha="left", style="italic")

# 6.1 retenção anti-cavitação / roda-livre (fluxo livre B -> A, 0,5 bar)
YAC = 203.0
ln((XB, YAC), (120.0, YAC))
retencao(116.0, YAC, ang=180, s=1.4)
mola(110.5, YAC, 106.0, YAC, n=2, amp=0.7)
ln((106.0, YAC), (XA, YAC))
ponto(XA, YAC)
ponto(XB, YAC)
item(116.0, YAC - 4.8, "6.1")
txt(116.0, YAC - 8.2, "anti-cavitação B→A · %s bar (CXFA-XBN)" % _f(aj["anticavitacao"], 2), fontsize=4.5)

# 6.2 alívio de choque cross-port (A -> B, 205 bar)
YCH = 221.0
alivio(XA, YCH, XB, YCH, ajuste="", lado=1, pil_int=True)
ponto(XA, YCH)
ponto(XB, YCH)
item(116.0, YCH - 5.5, "6.2")
txt(116.0, YCH - 9.0, "choque A→B · %s bar" % _f(aj["choque_cross"]), fontsize=4.5)

# tomada de teste M2 na entrada A
tomada(XA, 212.0, "M2", lado=-1)

# motor hidráulico 7.0 (unidirecional de alta rotação, portas embaixo/em cima, eixo à direita, dreno externo L)
XMOT, YMOT = 116.0, 264.0
ln((XA, YM1 + 12.0), (XA, 250.0), (XMOT, 250.0), (XMOT, YMOT - 7.5))
ln((XB, YM1 + 12.0), (XB, 277.0), (XMOT, 277.0), (XMOT, YMOT + 7.5))
maquina(XMOT, YMOT, r=7.5, tipo="motor", bi=False)
item(XMOT - 11.0, YMOT + 9.0, "7.0", ha="right")
txt(XMOT, YMOT + 16.5, "motor engren. %s cm³ · %s rpm · Δp %s bar"
    % (_f(m["VD"], 1), _f(m["n_motor"]), _f(m["dp_util"], 1)), fontsize=4.8)

# dreno externo L (3/8" 1SN) direto ao reservatório (linha tracejada ISO 1219-1, isolada do retorno!)
pil((XMOT + 5.3, YMOT - 5.3), (164.0, YMOT - 5.3), (164.0, 22.0))
txt(166.5, 240.0, "dreno L · 3/8\" 1SN\n(direto ao tanque ≤ %s bar)" % _f(aj["dreno_max"], 1),
    fontsize=4.5, ha="left", va="top")

# transmissão por polias/correias 7.1 + tambor florestal 7.2 (à direita do motor, eixo horizontal)
XP1, YP1 = 172.0, 264.0      # polia motora Ø140
XP2, YP2 = 212.0, 264.0      # polia movida Ø160
ln((XMOT + 7.5, YMOT), (XP1 - 4.5, YP1), lw=LW * 1.5)
ax.add_patch(Circle((XP1, YP1), 4.5, fc="white", ec=K, lw=LS_, zorder=5))
ax.add_patch(Circle((XP2, YP2), 5.5, fc="white", ec=K, lw=LS_, zorder=5))
ln((XP1, YP1 + 4.5), (XP2, YP2 + 5.5), lw=0.7)
ln((XP1, YP1 - 4.5), (XP2, YP2 - 5.5), lw=0.7)
item(192.0, YP1 + 9.5, "7.1")
txt(192.0, YP1 - 9.0, "polias Ø%s→Ø%s\ni = %s · 2×BX / 3×3VX"
    % (_f(tr["D_motora"]), _f(tr["D_movida"]), _f(tr["i_red"], 2)), fontsize=4.5)

# eixo e tambor de corte 7.2
ln((XP2 + 5.5, YP2), (235.0, YP2), lw=LW * 1.5)
caixa(235.0, YP2 - 9.0, 44.0, 18.0, lw=LW * 0.8)
for xd in (242.0, 250.0, 258.0, 266.0, 274.0):
    ln((xd, YP2 + 9.0), (xd, YP2 + 12.2), lw=LS_)
    ln((xd - 3.0, YP2 - 9.0), (xd - 3.0, YP2 - 12.2), lw=LS_)
txt(257.0, YP2 + 2.0, "tambor 70 cm", fontsize=5.2, fontweight="bold")
txt(257.0, YP2 - 3.2, "13 dentes · Ø%s mm" % _f(ro["D_corte_mm"]), fontsize=4.4)
item(257.0, YP2 + 16.0, "7.2")
txt(257.0, YP2 - 16.5, "%s rpm · %s m/s · J = %s kg·m² · %s kJ"
    % (_f(ro["n_rolo"]), _f(ro["v_ponta_ms"], 1), _f(ro["J_kgm2"], 3), _f(ro["E_kin_kJ"], 2)), fontsize=4.6)

# =====================================================================================================================
# 5. Condicionamento de retorno: trocador ar-óleo 8.0 + by-pass 8.1 + filtro de retorno 9.0
# =====================================================================================================================
XR = 224.0
# trocador ar-óleo 8.0 com ventilador 12/24V e by-pass 8.1 em paralelo
ln((XR, 96.0), (XR, 89.5))
resfriador(XR, 84.0, s=5.5)
# motor do ventilador ao lado do trocador
ax.add_patch(Circle((XR - 13.0, 84.0), 3.2, fc="white", ec=K, lw=LS_, zorder=5))
txt(XR - 13.0, 84.0, "M", fontsize=5.0, fontweight="bold")
ln((XR - 9.8, 84.0), (XR - 5.5, 84.0), lw=LS_)
item(XR - 19.0, 86.0, "8.0", ha="right")
txt(XR - 19.0, 80.5, "trocador ASA 0177 (12V)\n0,280 kW/K (≥ %s)" % _f(te["P01_spec"], 3), fontsize=4.4, ha="right")

# by-pass 8.1 (3,0 bar) em paralelo à direita do trocador
ln((XR, 93.0), (XR + 14.0, 93.0), (XR + 14.0, 86.5))
retencao(XR + 14.0, 84.0, ang=-90, s=1.25)
mola(XR + 14.0, 81.2, XR + 14.0, 78.2, n=2, amp=0.6)
ln((XR + 14.0, 78.2), (XR + 14.0, 75.0), (XR, 75.0))
ponto(XR, 93.0)
ponto(XR, 75.0)
item(XR + 20.5, 86.0, "8.1", ha="left")
txt(XR + 20.5, 82.0, "by-pass %s bar" % _f(aj["bypass_cooler"], 1), fontsize=4.4, ha="left")

# filtro de retorno 9.0 com by-pass 1,7 bar e indicador Δp
ln((XR, 78.5), (XR, 55.0))
filtro_simb(XR, 50.0, s=5.0, vert=True)
ln((XR, 45.0), (XR, 18.0))                    # retorno mergulhado abaixo do nível
# by-pass interno do filtro
ln((XR, 57.0), (XR + 10.5, 57.0), (XR + 10.5, 52.5))
retencao(XR + 10.5, 50.0, ang=-90, s=1.15)
mola(XR + 10.5, 47.4, XR + 10.5, 44.6, n=2, amp=0.6)
ln((XR + 10.5, 44.6), (XR + 10.5, 42.5), (XR, 42.5))
ponto(XR, 57.0)
ponto(XR, 42.5)
# indicador diferencial Δp
pil((XR - 1.5, 57.0), (XR - 10.0, 57.0), (XR - 10.0, 52.4))
ax.add_patch(Circle((XR - 10.0, 50.0), 2.4, fc="white", ec=K, lw=LS_, zorder=5))
txt(XR - 10.0, 50.0, "Δp", fontsize=4.3)
pil((XR - 1.5, 42.5), (XR - 10.0, 42.5), (XR - 10.0, 47.6))
item(XR - 16.0, 52.0, "9.0", ha="right")
txt(XR - 16.0, 46.5, "filtro 10 µm (β≥200)\nby-pass %s bar" % _f(fi["bypass"], 1), fontsize=4.4, ha="right")

# =====================================================================================================================
# 6. Coluna da direita: Lista de componentes, Legenda, Notas e Carimbo (idêntico ao padrão LS)
# =====================================================================================================================
CX0, CX1 = 300.0, 413.0
comp = componentes(R)
y = 289.0
caixa(CX0, 122.0, CX1 - CX0, y - 122.0 + 1.0, lw=0.6, fc=None)
txt(CX0 + 2, y - 3.0, "Lista de componentes", fontsize=6.4, fontweight="bold", ha="left")
y -= 7.0
txt(CX0 + 2, y, "item", fontsize=4.6, fontweight="bold", ha="left")
txt(CX0 + 14, y, "descrição", fontsize=4.6, fontweight="bold", ha="left")
txt(CX1 - 1.5, y, "dado / ajuste", fontsize=4.6, fontweight="bold", ha="right")
ln((CX0, y - 1.8), (CX1, y - 1.8), lw=0.4)
y -= 4.2
for c in comp:
    linhas = textwrap.wrap(c["descricao"], 44)
    txt(CX0 + 2, y, c["item"], fontsize=4.3, ha="left")
    for k, l_ in enumerate(linhas):
        txt(CX0 + 14, y - 2.6 * k, l_, fontsize=4.3, ha="left")
    txt(CX1 - 1.5, y, c["dado"], fontsize=4.3, ha="right")
    y -= 2.6 * len(linhas) + 1.6

YL0 = 119.0
caixa(CX0, 88.0, CX1 - CX0, YL0 - 88.0, lw=0.6, fc=None)
txt(CX0 + 2, YL0 - 3.5, "Legenda", fontsize=6.0, fontweight="bold", ha="left")
for k, (estilo, t_) in enumerate([("trab", "linha de trabalho (pressão, retorno, sucção)"),
                                   ("pil", "piloto e dreno externo de carcaça (linha L)"),
                                   ("env", "envoltória de conjunto (comando, manifold)")]):
    yy = YL0 - 8.5 - 4.5 * k
    if estilo == "trab":
        ln((CX0 + 3, yy), (CX0 + 16, yy))
    elif estilo == "pil":
        pil((CX0 + 3, yy), (CX0 + 16, yy))
    else:
        ln((CX0 + 3, yy), (CX0 + 16, yy), lw=0.6, ls=ENV)
    txt(CX0 + 19, yy, t_, fontsize=4.8, ha="left")
txt(CX0 + 3, YL0 - 22.0,
    "PVEH 157B4092 IP67 (rampa 5 s; erro ativo 500 ms) + PVPX 157B4236 NO (emergência).\n"
    "Carretel aberto PVG 32 é estrangulado (~110 bar @ 35 L/min): parada livre garantida\n"
    "pela retenção Sun CXFA-XBN (6.1, 0,07 bar) no motor. Dreno L (3/8\") direto ao tanque.",
    fontsize=4.2, ha="left", va="top")

caixa(CX0, 50.0, CX1 - CX0, 35.0, lw=0.6, fc=None)
txt(CX0 + 2, 81.5, "Notas de montagem e comissionamento", fontsize=5.8, fontweight="bold", ha="left", color=K)
pend = (
    "Montagem e comissionamento: instalar reservatório com nível mínimo ≥ +0,30 m acima do motor 7.0 "
    "(anti-cavitação Q_P=0); especificar motor 7.0 com mancal frontal reforçado (F_r = %s N) e dreno L "
    "direto ao tanque abaixo do nível (< %s bar); verificar estator 12 VDC p/ 18,6 A do trocador ASA0177AD01 "
    "(≥ %s kW/K) e validar T_óleo, pressão piloto (10–15 bar) e J = %s kg·m² em bancada."
    % (_f(tr["F_radial_cont"]), _f(aj["dreno_max"], 1), _f(te["P01_spec"], 3), _f(ro["J_kgm2"], 3))
)
for k, l_ in enumerate(textwrap.wrap(pend, 64)):
    txt(CX0 + 2, 77.0 - 3.2 * k, l_, fontsize=4.6, ha="left", color="#333333")

caixa(CX0, 8.0, CX1 - CX0, 39.0, lw=0.9, fc=None)
txt((CX0 + CX1) / 2, 41.5, "Desbastador florestal de tambor 70 cm", fontsize=7.5, fontweight="bold")
txt((CX0 + CX1) / 2, 36.2, "Unidade B&S 24 hp (12 VDC) · bomba %s cm³ · motor %s cm³ · PVG 32"
    % (_f(b["VD"], 1), _f(m["VD"], 1)), fontsize=5.1)
ln((CX0, 32.5), (CX1, 32.5), lw=0.5)
campos = [("Documento", "Esquema hidráulico — Desbastador 70 cm"), ("Símbolos", "ISO 1219-1"),
          ("Revisão", R["revisao"]), ("Projeto", "Fabrício Martins"),
          ("Cálculo", "projeto_hidraulico_desbastador.ipynb"), ("Folha", "A3 · 1/1 · sem escala")]
for k, (a_, b_) in enumerate(campos):
    cxx = CX0 + 2 + (k % 2) * 56.5
    cyy = 28.5 - (k // 2) * 7.0
    txt(cxx, cyy, a_, fontsize=4.4, ha="left", color="#555555")
    txt(cxx, cyy - 3.2, b_, fontsize=5.2, ha="left")
ln(((CX0 + CX1) / 2 + 0.25, 32.5), ((CX0 + CX1) / 2 + 0.25, 8.0), lw=0.4)

for ext in ("pdf", "svg", "png"):
    fig.savefig(str(SAIDA) + "." + ext, dpi=200 if ext == "png" else None)
print("Esquema gravado:", SAIDA.name + ".pdf/.svg/.png")
