"""Grava "Lista de componentes - Projeto hidraulico Desbastador florestal.xlsx" a partir de
componentes_desbastador.py e projeto_hidraulico_desbastador_resultados.json.

Abas: Componentes (itens do esquema), Ajustes (pressões), Mangueiras, Casos, Pendencias e Verificacoes.
Uso: python lista_componentes_desbastador.py
"""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

from componentes_desbastador import PASTA, carregar, componentes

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
    ["Item", "Grupo", "Descrição", "Dado principal", "Especificação", "Qtd.", "Referência (exemplo)", "Fornecedor / modelo escolhido"],
    [[c["item"], c["grupo"], c["descricao"], c["dado"], c["espec"], c["qtd"], c["ref"], ""] for c in comp],
    [10, 16, 42, 22, 68, 6, 32, 28],
    "Lista de componentes — sistema hidráulico do desbastador florestal 70 cm")

a = R["ajustes"]
aba(wb, "Ajustes",
    ["Ajuste", "Item", "Valor [bar]", "Critério / função"],
    [["Pressão nominal de corte contínuo", "3.0 / 7.0", R["bomba"]["p_trab"], "Regime nominal de trabalho"],
     ["Alívio principal pilotado", "4.0", a["alivio_principal"], "p_trab + 20 bar; limita potência no motor térmico"],
     ["Alívio de choque cross-port (A → B)", "6.2", a["choque_cross"], "> alívio principal; ≤ p_pico do motor (250 bar)"],
     ["Retenção anti-cavitação / roda-livre (B → A)", "6.1", a["anticavitacao"], "Baixa pressão de abertura para desaceleração inercial"],
     ["By-pass do trocador ar-óleo", "8.1", a["bypass_cooler"], "Protege colmeia na partida a frio"],
     ["By-pass do filtro de retorno", "9.0", R["filtro"]["bypass"], "Evita colapso do elemento filtrante"],
     ["Indicador de saturação do filtro", "9.0", R["filtro"]["indicador"], "Avisa antes da abertura do by-pass"],
     ["Limite máximo de contrapressão no dreno L", "7.0", a["dreno_max"], "Proteção do retentor do eixo do motor"]],
    [44, 12, 14, 54],
    "Escada de ajustes de pressão")

aba(wb, "Mangueiras",
    ["Linha", "Vazão [L/min]", "L [m]", "Norma / tipo", "Traço SAE", "Ø int. [mm]", "v [m/s]", "v lim [m/s]", "Re", "Δp [bar]"],
    [[l["linha"], l["Q"], l["L_m"], l["espec"], l["traco"], l["d_mm"], l["v_ms"], l["v_lim"], l["Re"], l["dp_bar"]] for l in R["linhas"]],
    [34, 13, 8, 22, 11, 13, 10, 11, 10, 11],
    "Linhas hidráulicas, velocidades e perdas de carga (Darcy-Weisbach · ISO VG 46 a 55 °C)")

aba(wb, "Casos",
    ["Caso", "p bomba [bar]", "Δp motor [bar]", "Q bomba [L/min]", "n rolo [rpm]", "T rolo [N·m]",
     "P eixo bomba [kW]", "P motor comb. [kW]", "P útil rolo [kW]", "Calor óleo [kW]"],
    [[k, v["p_P"], v["dp_m"], v["Q"], v["n_rolo"], v["T_rolo"], v["P_eixo"], v["P_motor"], v["P_rolo"], v["calor"]]
     for k, v in R["casos"].items()],
    [24, 14, 14, 15, 13, 13, 17, 17, 15, 15],
    "Desempenho e balanço térmico por caso de operação")

aba(wb, "Pendencias",
    ["#", "Pendência"],
    [[i, p] for i, p in enumerate(R["pendencias"], 1)],
    [5, 115],
    "Pendências e valores a confirmar")

aba(wb, "Verificacoes",
    ["Verificação", "Obtido", "Referência", "Unidade", "Situação"],
    [[v["nome"], v["obtido"], v["referencia"], v["unidade"], "OK" if v["ok"] else "NÃO ATENDE"] for v in R["verificacoes"]],
    [54, 14, 18, 12, 14],
    "Verificações de projeto")

wb.save(ARQ)
print("Lista gravada:", ARQ.name)
