"""Primitivas de desenho em símbolos ISO 1219-1 (matplotlib, mm numa folha A3 paisagem 420 × 297).

Usado por esquema_hidraulico_ls_iso.py. Ao importar, cria a figura (fig) e os eixos (ax) da folha.
"""
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

plt.rcParams["lines.scale_dashes"] = False
fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 420)
ax.set_ylim(0, 297)
ax.set_aspect("equal")
ax.axis("off")

K = "#111111"
VERM = "#b3261e"
LW, LP, LS_ = 1.0, 0.6, 0.55          # trabalho, piloto/dreno, símbolo [pt]
TRAC = (0, (5, 2.5))                  # piloto e dreno (ISO 1219-1: linha tracejada)
TXT = dict(fontsize=5.6, color=K, family="DejaVu Sans")


# =====================================================================================================================
# primitivas
# =====================================================================================================================
def ln(*pts, lw=LW, ls="-", z=2, cor=K):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=cor, lw=lw, ls=ls, solid_capstyle="butt", dash_capstyle="butt", zorder=z)


def pil(*pts, z=2):
    ln(*pts, lw=LP, ls=TRAC, z=z)


def ponto(x, y):
    ax.add_patch(Circle((x, y), 0.65, color=K, zorder=6))


def txt(x, y, s, **kw):
    d = dict(TXT)
    d.update(kw)
    ax.text(x, y, s, ha=d.pop("ha", "center"), va=d.pop("va", "center"), zorder=8, **d)


def item(x, y, s, **kw):
    txt(x, y, s, fontsize=6.4, fontweight="bold", **kw)


def caixa(x, y, w, h, lw=LS_, ls="-", z=3, fc="white"):
    ax.add_patch(Rectangle((x, y), w, h, fill=fc is not None, fc=fc or "none", ec=K, lw=lw, ls=ls, zorder=z))


def seta(x0, y0, x1, y1, cab=1.6, lw=LS_, z=4):
    """Linha de fluxo com ponta cheia em (x1, y1)."""
    a = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - cab * math.cos(a), y1 - cab * math.sin(a)
    ln((x0, y0), (bx, by), lw=lw, z=z)
    p = [(x1, y1), (bx + 0.55 * cab * math.sin(a) * 0.75, by - 0.55 * cab * math.cos(a) * 0.75),
         (bx - 0.55 * cab * math.sin(a) * 0.75, by + 0.55 * cab * math.cos(a) * 0.75)]
    ax.add_patch(Polygon(p, closed=True, color=K, zorder=z))


def bloqueio(x, y, para="baixo", t=1.6):
    """Via bloqueada (T) a partir da borda da caixa em (x, y)."""
    d = {"baixo": (0, 1), "cima": (0, -1)}[para]
    ex, ey = x + d[0] * t, y + d[1] * t
    ln((x, y), (ex, ey), lw=LS_, z=4)
    ln((ex - 1.0, ey), (ex + 1.0, ey), lw=LS_, z=4)


def mola(x0, y0, x1, y1, n=5, amp=1.1, ajust=False):
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    pts = [(x0, y0)]
    for i in range(1, 2 * n):
        s = i / (2 * n) * L
        a = amp * (1 if i % 2 else -1)
        pts.append((x0 + ux * s + nx * a, y0 + uy * s + ny * a))
    pts.append((x1, y1))
    ln(*pts, lw=LS_, z=4)
    if ajust:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        seta(cx - 2.2 * ux - 2.4 * nx, cy - 2.2 * uy - 2.4 * ny, cx + 2.2 * ux + 2.4 * nx, cy + 2.2 * uy + 2.4 * ny, cab=1.1)


def solenoide(x, y, w=6.0, h=5.0, prop=True):
    caixa(x, y, w, h)
    ln((x + 1.2, y), (x + w - 1.2, y + h), lw=LS_, z=4)
    if prop:
        seta(x + 0.8, y + h * 0.2, x + w - 0.6, y + h * 0.95, cab=1.0)


def triangulo(cx, cy, ang, s=2.2, cheio=True):
    a = math.radians(ang)
    p = [(cx + s * math.cos(a), cy + s * math.sin(a)),
         (cx + s * 0.95 * math.cos(a + 2.35), cy + s * 0.95 * math.sin(a + 2.35)),
         (cx + s * 0.95 * math.cos(a - 2.35), cy + s * 0.95 * math.sin(a - 2.35))]
    ax.add_patch(Polygon(p, closed=True, fc=K if cheio else "white", ec=K, lw=LS_, zorder=5))


def retencao(x, y, ang=90, s=1.25):
    """Retenção: esfera e sede; ang = sentido do fluxo livre (graus). Centro em (x, y)."""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    ax.add_patch(Circle((x + 0.3 * s * ux, y + 0.3 * s * uy), 0.85 * s, fc="white", ec=K, lw=LS_, zorder=5))
    ln((x + 0.55 * s * ux + 1.3 * s * nx, y + 0.55 * s * uy + 1.3 * s * ny), (x - 1.3 * s * ux, y - 1.3 * s * uy),
       (x + 0.55 * s * ux - 1.3 * s * nx, y + 0.55 * s * uy - 1.3 * s * ny), lw=LS_, z=6)


def tanque(x, y, w=5.0, h=2.6):
    """Reservatório aberto (símbolo local): (x, y) = ponto da linha que chega por cima."""
    ln((x - w / 2, y - h), (x - w / 2, y - h - 0.0), lw=LS_)
    ln((x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), lw=LS_, z=4)
    ln((x, y + 1.5), (x, y - h + 0.5), lw=LP)


def seletora(xe, xd, y, saida="baixo"):
    """Válvula seletora (shuttle) horizontal entre xe e xd na altura y; saída no meio."""
    cx = (xe + xd) / 2
    caixa(cx - 3.2, y - 1.4, 6.4, 2.8)
    ax.add_patch(Circle((cx, y), 0.9, fc="white", ec=K, lw=LS_, zorder=5))
    for s_ in (-1, 1):
        ln((cx + s_ * 3.2, y + 1.4), (cx + s_ * 2.0, y), (cx + s_ * 3.2, y - 1.4), lw=LS_, z=5)
    return cx, (y - 1.4 if saida == "baixo" else y + 1.4)


def alivio(xe, ye, xs, ys, ajuste="", lado=1, pil_int=True):
    """Válvula de alívio entre a entrada (xe, ye) e a saída (xs, ys), alinhadas na vertical ou na horizontal.
    lado = +1/−1: de que lado fica a mola. Retorna nada; desenha caixa, seta deslocada, mola ajustável e piloto."""
    vert = abs(xe - xs) < 1e-6
    w, h = (6.0, 8.0) if vert else (8.0, 6.0)
    cx, cy = (xe + xs) / 2, (ye + ys) / 2
    caixa(cx - w / 2, cy - h / 2, w, h)
    if vert:
        sgn = 1 if ys > ye else -1
        ln((xe, ye), (xe, cy - sgn * h / 2))
        ln((xs, cy + sgn * h / 2), (xs, ys))
        off = -lado * 1.3
        seta(cx + off, cy - sgn * h / 2 + sgn * 0.9, cx + off, cy + sgn * h / 2 - sgn * 0.9, cab=1.4)
        mola(cx + lado * w / 2, cy + sgn * 1.2, cx + lado * (w / 2 + 5.0), cy + sgn * 1.2, n=4, amp=0.9, ajust=True)
        if pil_int:
            pil((cx - lado * w / 2, cy - sgn * 2.4), (cx - lado * (w / 2 + 1.6), cy - sgn * 2.4),
                (cx - lado * (w / 2 + 1.6), cy - sgn * (h / 2 + 1.6)), (cx, cy - sgn * (h / 2 + 1.6)))
        if ajuste:
            txt(cx + lado * (w / 2 + 2.5), cy - sgn * 3.6, ajuste, fontsize=5.0, ha="center")
    else:
        sgn = 1 if xs > xe else -1
        ln((xe, ye), (cx - sgn * w / 2, ye))
        ln((cx + sgn * w / 2, ys), (xs, ys))
        off = -lado * 1.3
        seta(cx - sgn * w / 2 + sgn * 0.9, cy + off, cx + sgn * w / 2 - sgn * 0.9, cy + off, cab=1.4)
        mola(cx + sgn * 1.2, cy + lado * h / 2, cx + sgn * 1.2, cy + lado * (h / 2 + 5.0), n=4, amp=0.9, ajust=True)
        if pil_int:
            pil((cx - sgn * 2.4, cy - lado * h / 2), (cx - sgn * 2.4, cy - lado * (h / 2 + 1.6)),
                (cx - sgn * (w / 2 + 1.6), cy - lado * (h / 2 + 1.6)), (cx - sgn * (w / 2 + 1.6), cy))
        if ajuste:
            txt(cx - sgn * 4.0, cy + lado * (h / 2 + 3.6), ajuste, fontsize=5.0)


def filtro_simb(cx, cy, s=5.0, vert=True):
    p = [(cx, cy + s), (cx + s, cy), (cx, cy - s), (cx - s, cy)]
    ax.add_patch(Polygon(p, closed=True, fc="white", ec=K, lw=LS_, zorder=4))
    if vert:
        ln((cx - s * 0.75, cy), (cx + s * 0.75, cy), lw=LS_, ls=(0, (1.6, 1.0)), z=5)
    else:
        ln((cx, cy - s * 0.75), (cx, cy + s * 0.75), lw=LS_, ls=(0, (1.6, 1.0)), z=5)


def resfriador(cx, cy, s=5.5):
    p = [(cx, cy + s), (cx + s, cy), (cx, cy - s), (cx - s, cy)]
    ax.add_patch(Polygon(p, closed=True, fc="white", ec=K, lw=LS_, zorder=4))
    ln((cx - s, cy), (cx + s, cy), lw=LS_, z=5)
    triangulo(cx - s * 0.55, cy, 180, s=1.4)
    triangulo(cx + s * 0.55, cy, 0, s=1.4)


def maquina(cx, cy, r=7.0, tipo="bomba", var=False, bi=False):
    """Bomba ou motor hidráulico de deslocamento fixo/variável; portas em cima e embaixo."""
    ax.add_patch(Circle((cx, cy), r, fc="white", ec=K, lw=LW * 0.8, zorder=4))
    s = r * 0.33
    if tipo == "bomba":
        triangulo(cx, cy + r - s * 0.95, 90, s=s)
    else:
        triangulo(cx, cy - r + s * 0.95 + 0.2, 90, s=s)      # aponta para dentro (entrada embaixo)
        if bi:
            triangulo(cx, cy + r - s * 0.95 - 0.2, -90, s=s)
    if var:
        seta(cx - r * 0.95, cy - r * 0.95, cx + r * 1.15, cy + r * 1.15, cab=1.8)


def transdutor(x, y, nome, lado=1):
    """Transdutor de pressão: (x, y) = tomada na linha."""
    ex = x + lado * 6.0
    ln((x, y), (ex - lado * 2.2, y), lw=LP)
    ax.add_patch(Circle((ex, y), 2.2, fc="white", ec=K, lw=LS_, zorder=5))
    txt(ex, y, "P", fontsize=5.0)
    ln((ex + lado * 2.2, y), (ex + lado * 4.0, y), lw=LS_)
    ln((ex + lado * 4.0, y), (ex + lado * 4.0 + lado * 0.8, y + 0.8), (ex + lado * 4.0 + lado * 1.6, y - 0.8),
       (ex + lado * 4.0 + lado * 2.4, y), lw=LS_)         # saída elétrica
    txt(ex, y + 3.6, nome, fontsize=5.2, fontweight="bold")
    ponto(x, y)


def transdutor_v(x, y, nome):
    """Transdutor de pressão para baixo da linha."""
    ln((x, y), (x, y - 3.8), lw=LP)
    ax.add_patch(Circle((x, y - 6.0), 2.2, fc="white", ec=K, lw=LS_, zorder=5))
    txt(x, y - 6.0, "P", fontsize=5.0)
    ln((x + 2.2, y - 6.0), (x + 4.0, y - 6.0), (x + 4.8, y - 5.2), (x + 5.6, y - 6.8), (x + 6.4, y - 6.0), lw=LS_)
    txt(x - 5.0, y - 6.0, nome, fontsize=5.2, fontweight="bold", ha="right")
    ponto(x, y)


def tomada(x, y, nome, lado=1, dy=0.0):
    ex = x + lado * 3.5
    ln((x, y), (ex, y + dy), lw=LP)
    ax.add_patch(Circle((ex + lado * 1.3, y + dy), 1.3, fc="white", ec=K, lw=LS_, zorder=5))
    ln((ex + lado * 0.4, y + dy - 0.9), (ex + lado * 2.2, y + dy + 0.9), lw=LS_, z=6)
    ln((ex + lado * 0.4, y + dy + 0.9), (ex + lado * 2.2, y + dy - 0.9), lw=LS_, z=6)
    txt(ex + lado * 1.3, y + dy + 2.9, nome, fontsize=5.0)
    ponto(x, y)


