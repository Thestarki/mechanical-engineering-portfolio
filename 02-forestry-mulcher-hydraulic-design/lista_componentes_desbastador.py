"""Grava "Lista de componentes - Projeto hidraulico Desbastador florestal.xlsx" (Rev. 2 — 8 abas)
a partir de componentes_desbastador.py e projeto_hidraulico_desbastador_resultados.json.

Abas: Componentes, Comando PVG 32, Conexoes Parker, Ajustes, Mangueiras, Casos, Pendencias e Verificacoes.
"""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

from componentes_desbastador import PASTA, carregar, componentes, pvg32_modulos, conexoes_parker

R = carregar()
ARQ = PASTA / "Lista de componentes - Projeto hidraulico Desbastador florestal.xlsx"

CAB = PatternFill("solid", fgColor="375623")
FONTE_CAB = Font(bold=True, color="FFFFFF")
FINA = Side(style="thin", color="BFBFBF")
BORDA = Border(left=FINA, right=FINA, top=FINA, bottom=FINA)
QUEBRA = Alignment(wrap_text=True, vertical="top")


def aba(wb, nome, cab, linhas, larg, titulo):
    ws = wb.create_sheet(nome)
    ws["A1"] = titulo
    ws["A1"].font = Font(bold=True, size=12, color="243F17")
    ws["A2"] = "Desbastador florestal 70 cm · %s · gerado por lista_componentes_desbastador.py" % R["revisao"]
    ws["A2"].font = Font(italic=True, color="666666")
    for j, c in enumerate(cab, 1):
        cel = ws.cell(row=4, column=j, value=c)
        cel.fill, cel.font, cel.border, cel.alignment = CAB, FONTE_CAB, BORDA, QUEBRA
    for i, l in enumerate(linhas, 5):
        for j, v in enumerate(l, 1):
            cel = ws.cell(row=i, column=j, value=v)
            cel.border, cel.alignment = BORDA, QUEBRA
    for j, w in enumerate(larg):
        ws.column_dimensions[chr(65 + j)].width = w
    ws.freeze_panes = "A5"
    return ws


wb = Workbook()
wb.remove(wb.active)

comp = componentes(R)
aba(wb, "Componentes",
    ["Item", "Grupo", "Descrição", "Dado principal", "Especificação", "Qtd.", "Modelo / Código selecionado"],
    [[c["item"], c["grupo"], c["descricao"], c["dado"], c["espec"], c["qtd"], c["ref"]] for c in comp],
    [10, 16, 40, 22, 68, 6, 38],
    "Lista de componentes — sistema hidráulico do desbastador florestal 70 cm (Rev. 2)")

aba(wb, "Comando PVG 32",
    ["Pos.", "Módulo Danfoss PVG 32 / PVE", "Código Danfoss", "Portas / Interface", "Qtd.", "Fonte Catálogo", "Justificativa de Projeto"],
    [[m["pos"], m["modulo"], m["codigo"], m["portas"], m["qtd"], m["cat"], m["justificativa"]] for m in pvg32_modulos()],
    [8, 44, 28, 28, 6, 24, 62],
    "Detalhamento de compra — Comando Danfoss PVG 32 + PVE Series 4 (Conceito B2)")

aba(wb, "Conexoes Parker",
    ["Aplicação", "Código Parker", "Tipo / Norma (ISO 8434-3 / ISO 1179)", "p din. [bar]", "Qtd.", "Fonte Catálogo", "Justificativa"],
    [[c["local"], c["codigo"], c["tipo"], c["p_din_bar"], c["qtd"], c["cat"], c["justificativa"]] for c in conexoes_parker()],
    [38, 22, 32, 12, 6, 24, 54],
    "Conexões elastoméricas Parker Seal-Lok ORFS / BSPP-ED e tomadas de diagnóstico (Zero NPT/BSPT)")

a = R["ajustes"]
aba(wb, "Ajustes",
    ["Ajuste", "Item", "Valor [bar]", "Critério / função"],
    [["Pressão nominal de corte contínuo", "3.0 / 7.0", R["bomba"]["p_trab"], "Regime nominal contínuo (18,4 % de reserva no motor térmico)"],
     ["Alívio principal pilotado (início de abertura)", "4.0 / 5.1", a["alivio_principal"], "p_trab + 20 bar (+11,8 %); integrado no Danfoss PVP 157B5012"],
     ["Alívio principal em abertura plena (35 L/min)", "4.0 / 5.1", a["alivio_plena"], "Sobrepressão real +10 bar (Cat. PVG 32 p.36); P_E = 14,20 ≤ 14,79 kW"],
     ["Alívio de choque cross-port (A → B)", "6.2", a["choque_cross"], "Sun RPEC no motor: +15 bar sobre abertura plena PVP; 35 bar abaixo de 250 bar"],
     ["Choque/sucção backup no PVB (PVLP)", "5.5", a["pvlp_backup"], "2× Danfoss PVLP 157B2230: redundância secundária < 250 bar pico motor"],
     ["Retenção anti-cavitação / roda-livre (B → A)", "6.1", a["anticavitacao"], "Sun CXFA-XBN (0,07 bar) no motor: recirculação local (p_suc = 0,89 bar abs mesmo c/ Q_P=0)"],
     ["By-pass do trocador ar-óleo", "8.1", a["bypass_cooler"], "Protege colmeia ASA 0177 (12 VDC) na partida a frio (10 °C, 230 cSt)"],
     ["By-pass do filtro de retorno", "9.0", R["filtro"]["bypass"], "Evita colapso do elemento 10 µm absoluto (MP Filtri MPF 100 A10 — by-pass 1,75 bar)"],
     ["Indicador de saturação do filtro", "9.0", R["filtro"]["indicador"], "Avisa saturação antes da abertura do by-pass"],
     ["Limite máximo de contrapressão no dreno L", "7.0", a["dreno_max"], "Proteção do retentor do eixo (0,18 bar quente / 1,88 bar frio a 10 °C)"]],
    [46, 12, 14, 62],
    "Escada coordenada de ajustes de pressão (Rev. 2)")

aba(wb, "Mangueiras",
    ["Linha", "Vazão [L/min]", "L [m]", "Norma / tipo", "Traço SAE", "Ø int. [mm]", "v [m/s]", "v lim [m/s]", "Re (55°C)", "Δp 55°C [bar]", "Δp 10°C [bar]"],
    [[l["linha"], l["Q"], l["L_m"], l["espec"], l["traco"], l["d_mm"], l["v_ms"], l["v_lim"], l["Re"], l["dp_bar"], l["dp_frio_bar"]] for l in R["linhas"]],
    [34, 13, 8, 18, 10, 12, 10, 11, 11, 13, 13],
    "Linhas hidráulicas — Darcy-Weisbach a quente (55 °C, 26 cSt) e partida a frio (10 °C, 230 cSt, λ = 75/Re)")

aba(wb, "Casos",
    ["Caso", "p bomba [bar]", "Δp motor [bar]", "Q bomba [L/min]", "n rolo [rpm]", "T rolo [N·m]",
     "P eixo bomba [kW]", "P motor comb. [kW]", "P útil rolo [kW]", "Calor óleo [kW]"],
    [[k, v["p_P"], v["dp_m"], v["Q"], v["n_rolo"], v["T_rolo"], v["P_eixo"], v["P_motor"], v["P_rolo"], v["calor"]]
     for k, v in R["casos"].items()],
    [24, 14, 14, 15, 13, 13, 17, 17, 15, 15],
    "Desempenho e balanço térmico por caso de operação (7 regimes incluindo standby PVG 32 e stall travado)")

aba(wb, "Pendencias",
    ["#", "Pendência"],
    [[i, p] for i, p in enumerate(R["pendencias"], 1)],
    [5, 118],
    "Pendências e valores a confirmar")

aba(wb, "Verificacoes",
    ["Verificação", "Obtido", "Referência", "Unidade", "Situação"],
    [[v["nome"], v["obtido"], v["referencia"], v["unidade"], "OK" if v["ok"] else "NÃO ATENDE"] for v in R["verificacoes"]],
    [56, 14, 18, 12, 14],
    "Verificações de projeto (CA-01 a CA-14)")

wb.save(ARQ)
print("Lista Rev. 2 gravada (8 abas):", ARQ.name)
