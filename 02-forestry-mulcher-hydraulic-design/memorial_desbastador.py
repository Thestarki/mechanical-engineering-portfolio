"""Memorial de cálculo do sistema hidráulico do desbastador florestal 70 cm, em Word.

Formato idêntico ao padrão das Folhas de Cálculo (Projeto hidraulico LS): capa, sumário, esquema ISO 1219-1,
"Como usar", sequência de cálculo, resumo, Folhas 0 a 10 com equações nativas OMML numeradas [n.m] e folhas de
resultados com a coluna Origem, seguidas de pendências, limitações, referências e Anexo A (lista de componentes).

Uso (última seção de projeto_hidraulico_desbastador.ipynb):  memorial_desbastador.gerar_memorial(globals(), caminho_docx)
Não recalcula o projeto: lê as variáveis do notebook e confere contra o JSON exportado.
"""
import datetime
import io
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

PASTA = Path(__file__).resolve().parent
TEMPLATE = PASTA / "template_folhas_calculo.docx"
ESQUEMA_PNG = PASTA / "Esquema hidraulico - Desbastador florestal 70 cm.png"
TITULO = "Memorial de cálculo — sistema hidráulico do desbastador florestal"

# recortes do esquema ISO A3 (mm da folha 420×297; origem embaixo à esquerda)
RECORTES = {
    "bomba": (10, 8, 175, 110),
    "comando": (54, 114, 182, 184),
    "corte": (68, 186, 290, 288),
    "retorno": (182, 8, 294, 114),
}
MARCA = {
    "usuário": "[usuário]",
    "cat": "[cat]",
    "adotado": "[adotado]",
    "CAD": "[CAD]",
    "req.": "[req.]",
}
CASOS_ORD = [
    ("standby neutro", "Standby PVG"),
    ("vazio", "Em vazio"),
    ("corte medio", "Corte médio"),
    ("corte continuo", "Corte contínuo"),
    ("pico alivio", "Alívio 190"),
    ("partida inercial", "Partida"),
    ("stall continuo", "Stall 190"),
]

# paleta sóbria de engenharia (idêntica ao padrão do usuário)
SERIES = ["#1f4e79", "#375623", "#c55a11", "#6c757d", "#8a5cc2"]
COR = {"critico": "#b3261e", "tinta": "#111111", "muda": "#595959", "ok": "#375623"}


def _carregar_relatorio():
    import relatorio_word
    return vars(relatorio_word)


def _s(txt):
    """Símbolo 'Q_P' ou 'η_hm,P' em OMML: base itálica e índice reto se tiver mais de uma letra."""
    if not txt or "_" not in txt:
        return txt
    base, ind = txt.split("_", 1)
    return sub(base, N(ind) if len(ind) > 1 else ind)


def _png(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=160, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


def _recorte(nome):
    if not ESQUEMA_PNG.exists():
        return None, 0
    x0, y0, x1, y1 = RECORTES[nome]
    im = Image.open(ESQUEMA_PNG)
    kx, ky = im.width / 420.0, im.height / 297.0
    caixa = (int(x0 * kx), int((297 - y1) * ky), int(x1 * kx), int((297 - y0) * ky))
    buf = io.BytesIO()
    im.crop(caixa).save(buf, format="PNG")
    return buf.getvalue(), (x1 - x0) / 10.0 * 1.15


def _fig_recorte(Rp, nome, legenda):
    png, larg = _recorte(nome)
    if png is None:
        Rp.nota("Recorte do esquema não incluído: %s não foi encontrado." % ESQUEMA_PNG.name)
        return
    Rp.figura(png, legenda, largura_cm=min(larg, Rp.larg / 567.0, 15.5))


def f(v, n=1):
    return ("%.*f" % (n, v)).replace(".", ",")


def _por_caso(chave):
    return [RES[k][chave] for k, _ in CASOS_ORD]


# =====================================================================================================================
# figuras
# =====================================================================================================================
def _fig_arquiteturas():
    nomes = [a["curto"] for a in ARQS]
    fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.3))
    cores = [COR["critico"], SERIES[1], SERIES[0]]

    axs[0].bar(nomes, [a["v_ponta"] for a in ARQS], color=cores, width=0.55)
    axs[0].axhspan(35, 45, color="#c6e0b4", alpha=0.45, label="faixa ótima (35–45 m/s)")
    axs[0].set_ylabel("velocidade na ponta [m/s]")
    axs[0].set_title("Velocidade de corte", loc="left", fontsize=9)
    axs[0].legend(fontsize=7, loc="upper left")
    for i, a in enumerate(ARQS):
        axs[0].text(i, a["v_ponta"] + 1.0, f(a["v_ponta"], 1), ha="center", fontsize=8)

    axs[1].bar(nomes, [a["E_kin"] for a in ARQS], color=cores, width=0.55)
    axs[1].set_ylabel("energia cinética [kJ]")
    axs[1].set_title("Energia cinética do tambor", loc="left", fontsize=9)
    for i, a in enumerate(ARQS):
        axs[1].text(i, a["E_kin"] + 0.4, f(a["E_kin"], 2), ha="center", fontsize=8)

    x = range(len(nomes))
    w = 0.35
    axs[2].bar([i - w / 2 for i in x], [a["P_rolo"] for a in ARQS], width=w, color=SERIES[1], label="útil no rolo [kW]")
    axs[2].bar([i + w / 2 for i in x], [a["calor"] for a in ARQS], width=w, color=SERIES[2], label="calor no óleo [kW]")
    axs[2].set_xticks(list(x))
    axs[2].set_xticklabels(nomes)
    axs[2].set_ylabel("potência [kW]")
    axs[2].set_title("Potência útil × calor gerado", loc="left", fontsize=9)
    axs[2].legend(fontsize=7, loc="upper right")

    for ax in axs:
        ax.grid(axis="y", alpha=0.3)
        ax.tick_params(axis="x", labelsize=7.5)
    plt.tight_layout()
    return _png(fig)


def _fig_escada():
    itens = [
        ("Anti-cavitação 6.1 (B→A)", AJ["anticavitacao"]),
        ("By-pass filtro 9.0", FILTRO["bypass"]),
        ("Limite dreno carcaça L", AJ["dreno_max"]),
        ("By-pass trocador 8.1", AJ["bypass_cooler"]),
        ("Pressão nominal de corte", BOMBA["p_trab_bar"]),
        ("Alívio PVP 4.0 (início)", AJ["alivio_principal"]),
        ("Alívio PVP (abertura plena)", AJ["alivio_plena"]),
        ("Choque cross-port 6.2 (RPEC)", AJ["choque_cross"]),
        ("Backup PVLP 5.5 (157B2230)", AJ["pvlp_backup"]),
        ("Limite pico motor 7.0", MOTOR_HID["p_pico_bar"]),
        ("Limite PVG 32 (PVS)", PVG32["p_lim_PVS_bar"]),
    ]
    itens = sorted(itens, key=lambda x: x[1])
    fig, ax = plt.subplots(figsize=(8.0, 3.4))
    cols = [COR["critico"] if "Limite" in n else SERIES[0] for n, _ in itens]
    ax.barh(range(len(itens)), [v for _, v in itens], color=cols)
    for i, (_, v) in enumerate(itens):
        ax.text(v + 3, i, f(v, 0 if v >= 10 else 1), va="center", fontsize=7.5)
    ax.set_yticks(range(len(itens)))
    ax.set_yticklabels([n for n, _ in itens], fontsize=7.8)
    ax.grid(axis="x", alpha=0.3)
    ax.set_xlabel("pressão [bar]")
    ax.set_title("Escada de pressões do circuito (vermelho: limites de componente)", loc="left", fontsize=9)
    ax.set_xlim(0, max(v for _, v in itens) * 1.15)
    plt.tight_layout()
    return _png(fig)


def _fig_perdas():
    nomes = [k for k, _ in CASOS_ORD]
    rot = [r for _, r in CASOS_ORD]
    partes = [
        ("Phi_bomba", "bomba 3.0"),
        ("Phi_linhas", "mangueiras (P e T)"),
        ("Phi_valvulas", "comando 5.0 + manifold 6.0"),
        ("Phi_motor", "motor 7.0"),
        ("Phi_retorno", "trocador 8.0 + filtro 9.0"),
    ]
    fig, ax = plt.subplots(figsize=(9.2, 3.4))
    base = [0.0] * len(nomes)
    for (ch, lbl), cor in zip(partes, SERIES):
        v = [RES[k][ch] for k in nomes]
        ax.barh(range(len(nomes)), v, left=base, color=cor, label=lbl)
        base = [a + b for a, b in zip(base, v)]
    ax.plot([RES[k]["P_eixo"] for k in nomes], range(len(nomes)), "|", color=COR["tinta"], ms=13, mew=2.2,
            label="potência no eixo da bomba")
    ax.set_yticks(range(len(nomes)))
    ax.set_yticklabels(rot, fontsize=8.5)
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.3)
    ax.set_xlabel("potência [kW]")
    ax.set_title("Decomposição do calor rejeitado ao óleo por caso (soma = Φ)", loc="left", fontsize=9)
    ax.legend(loc="lower right", fontsize=7.2)
    plt.tight_layout()
    return _png(fig)


def _fig_linhas_termica():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 3.4))
    nomes = [l["curto"] for l in LINHAS_RES]
    vs = [l["v_ms"] for l in LINHAS_RES]
    vlims = [l["v_lim"] for l in LINHAS_RES]
    y = range(len(nomes))
    a1.barh([i - 0.18 for i in y], vs, height=0.34, color=SERIES[1], label="velocidade real")
    a1.barh([i + 0.18 for i in y], vlims, height=0.34, color="#cbd5e1", edgecolor=COR["muda"], label="limite Rexroth")
    a1.set_yticks(list(y))
    a1.set_yticklabels(nomes, fontsize=8)
    a1.invert_yaxis()
    a1.set_xlabel("velocidade [m/s]")
    a1.set_title("Velocidade nas mangueiras × limite", loc="left", fontsize=9)
    a1.grid(axis="x", alpha=0.3)
    a1.legend(fontsize=7.2, loc="lower right")

    t_ambs = [20 + 2 * i for i in range(14)]
    P01_real = TERMICO["P01_cat_kWK"]
    t_eq_eng = [ta + RES["corte continuo"]["calor"] / (P01_real + TERMICO["UA_tanque_kWK"]) for ta in t_ambs]
    t_eq_pist = [ta + ARQS[2]["calor"] / (P01_real + TERMICO["UA_tanque_kWK"]) for ta in t_ambs]
    a2.plot(t_ambs, t_eq_eng, color=SERIES[0], lw=2.0, label="engrenagens 14 cm³ (%s kW)" % f(RES["corte continuo"]["calor"], 2))
    a2.plot(t_ambs, t_eq_pist, color=SERIES[1], lw=2.0, ls="--", label="pistões 14 cm³ (%s kW)" % f(ARQS[2]["calor"], 2))
    a2.axhline(TERMICO["T_oil_max_C"], color=COR["critico"], lw=1.1, ls=":", label="limite contínuo (%s °C)" % f(TERMICO["T_oil_max_C"], 0))
    a2.axvline(TERMICO["T_amb_C"], color=COR["muda"], lw=0.9, ls="--")
    a2.set_xlabel("temperatura ambiente T_amb [°C]")
    a2.set_ylabel("temperatura de equilíbrio do óleo [°C]")
    a2.set_title("Equilíbrio térmico (trocador %s W/K)" % f(P01_real * 1000, 0), loc="left", fontsize=9)
    a2.grid(alpha=0.3)
    a2.legend(fontsize=7.0, loc="upper left")
    plt.tight_layout()
    return _png(fig)


def _fig_sensibilidade():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 3.3))
    vms = [s["Vm"] for s in SENS_VM]
    a1.plot(vms, [s["v_ponta"] for s in SENS_VM], color=SERIES[0], lw=2.0, label="v ponta do dente [m/s]")
    a1.axhspan(35, 45, color="#c6e0b4", alpha=0.4)
    a1.axvline(MOTOR_HID["VD_cm3"], color=COR["muda"], lw=1.0, ls="--")
    a1.set_xlabel("deslocamento do motor V_m [cm³/rev]")
    a1.set_ylabel("velocidade de ponta [m/s]")
    a1.set_title("Velocidade de corte × deslocamento do motor", loc="left", fontsize=9)
    a1.grid(alpha=0.3)
    a1b = a1.twinx()
    a1b.plot(vms, [s["T_rolo"] for s in SENS_VM], color=SERIES[2], lw=1.8, ls="--", label="torque no rolo [N·m]")
    a1b.set_ylabel("torque no rolo [N·m]")
    h1, l1 = a1.get_legend_handles_labels()
    h2, l2 = a1b.get_legend_handles_labels()
    a1.legend(h1 + h2, l1 + l2, fontsize=7.0, loc="upper right")

    ps = [s["p_trab"] for s in SENS_P]
    a2.plot(ps, [s["P_rolo"] for s in SENS_P], color=SERIES[1], lw=2.0, label="potência útil no rolo [kW]")
    a2.plot(ps, [s["P_motor"] for s in SENS_P], color=SERIES[0], lw=2.0, label="potência no motor térmico [kW]")
    a2.axhline(P_cont, color=COR["critico"], lw=1.1, ls=":", label="motor contínuo (%s kW)" % f(P_cont, 1))
    a2.axvline(BOMBA["p_trab_bar"], color=COR["muda"], lw=1.0, ls="--")
    a2.set_xlabel("pressão de trabalho p_P [bar]")
    a2.set_ylabel("potência [kW]")
    a2.set_title("Potência útil e demanda térmica × pressão", loc="left", fontsize=9)
    a2.grid(alpha=0.3)
    a2.legend(fontsize=7.0, loc="upper left")
    plt.tight_layout()
    return _png(fig)


# =====================================================================================================================
# gerador principal
# =====================================================================================================================
def gerar_memorial(ns, caminho):
    """ns: globals() do notebook projeto_hidraulico_desbastador.ipynb após todas as seções de cálculo."""
    g = globals()
    g.update({k: v for k, v in ns.items() if not k.startswith("__") and k not in _PROPRIOS})
    rel = _carregar_relatorio()
    for k in ("Relatorio", "N", "frac", "sub", "sup", "subsup", "raiz", "par", "func", "soma", "QUEBRA"):
        g[k] = rel[k]
    from componentes_desbastador import carregar, componentes
    J = carregar()

    Rp = Relatorio(TEMPLATE, TITULO, TITULO)
    Rp.doc.core_properties.author = "Fabrício Martins"
    Rp.doc.core_properties.title = TITULO
    agora = datetime.datetime.now()
    rev = J["revisao"]

    _capa(Rp, agora, rev)
    Rp.sumario()
    _esquema(Rp)
    _como_usar(Rp)
    _sequencia(Rp)
    _resumo(Rp)
    _folha0(Rp)
    _folha1(Rp)
    _folha2(Rp)
    _folha3(Rp)
    _folha4(Rp)
    _folha5(Rp)
    _folha6(Rp)
    _folha7(Rp)
    _folha8(Rp)
    _folha9(Rp)
    _folha10(Rp, J)
    _fecho(Rp, componentes(J))
    return Rp.salvar(Path(caminho))


def _capa(Rp, agora, rev):
    Rp.capa(
        "Memorial de Cálculo",
        "Sistema Hidráulico — Desbastador Florestal de Tambor 70 cm",
        "Que vazão, pressão, rotação de corte, proteção inercial, mangueiras e resfriamento resultam da unidade de potência "
        "de %s hp (%s cm³ a %s rpm) acionando o tambor florestal de 70 cm via motor de %s cm³ e polias Ø%s → Ø%s mm, e se ela "
        "atende os requisitos." % (f(MOTOR_COMB["P_bruta_hp"], 0), f(BOMBA["VD_cm3"], 1), f(BOMBA["n_rpm"], 0),
                                   f(MOTOR_HID["VD_cm3"], 0), f(TRANS["D_motora_mm"], 0), f(TRANS["D_movida_mm"], 0)),
        "Equações: VACCA & FRANZONI (2021), BOSCH REXROTH Hydraulic Trainer Vol. 3, FIALHO (6ª ed.), FOX et al. (8ª ed.) e "
        "SHIGLEY (10ª ed.). Gerado automaticamente pelo notebook projeto_hidraulico_desbastador.ipynb.",
        [("Projeto", "Desbastador florestal de tambor horizontal 70 cm (13 dentes fixos) — sistema hidráulico completo"),
         ("Arquivo de origem", "projeto_hidraulico_desbastador.ipynb e memorial_desbastador.py"),
         ("Fundamentação", "Vacca & Franzoni (2021); Bosch Rexroth Hydraulic Trainer Vol. 3; Fialho (6ª ed.); "
          "Fox, McDonald & Pritchard (8ª ed.); Budynas & Nisbett — Shigley (10ª ed., Cap. 17)"),
         ("Documentos relacionados", "Esquema hidraulico - Desbastador florestal 70 cm (.pdf/.svg/.png); "
          "Lista de componentes - Projeto hidraulico Desbastador florestal.xlsx; projeto_hidraulico_desbastador_resultados.json"),
         ("Revisão", rev),
         ("Gerado em", agora.strftime("%d/%m/%Y %H:%M")),
         ("Situação", "Recriado a cada execução do notebook: não edite este arquivo diretamente.")],
    )


def _esquema(Rp):
    Rp.h1("Esquema hidráulico", paisagem=True)
    Rp.par("Esquema ISO 1219-1 da revisão (esquema_hidraulico_desbastador_iso.py). Os números coincidem com a lista de "
           "componentes (Anexo A e planilha Excel); cada folha traz o recorte com os componentes que dimensiona.")
    if ESQUEMA_PNG.exists():
        Rp.figura(ESQUEMA_PNG.read_bytes(), "Esquema hidráulico ISO 1219-1 (%s)" % ESQUEMA_PNG.name, largura_cm=19.5)


def _como_usar(Rp):
    Rp.h1("Como usar este memorial")
    Rp.lista([
        "Cada folha corresponde a um bloco do notebook projeto_hidraulico_desbastador.ipynb: título, identificação das fontes, "
        "equações nativas numeradas [n.m] com legenda de símbolos e folha de resultados com a coluna Origem.",
        "As entradas ficam centralizadas na Seção 1 do notebook e listadas na Folha 0 com marcador explícito de procedência "
        "([usuário], [CAD], [cat], [adotado] ou [req.]).",
        "Os valores são os da última execução do notebook. Para alterar qualquer premissa, edite a Seção 1 e reexecute tudo: "
        "o JSON, o esquema ISO 1219-1, a lista de componentes em Excel e este memorial são regenerados juntos.",
        "A Folha 10 confere automaticamente as verificações de projeto, o balanço de energia por caso, a continuidade de vazão, "
        "a conferência analítica independente (Hagen-Poiseuille e trabalho-energia) e os números deste documento contra o JSON.",
    ])
    Rp.h2("Marcadores")
    Rp.tabela(
        ["Marcador", "Significado"],
        [["[n.m]", "Número da equação nesta folha (n = número da folha)."],
         ["ADAPTADA", "Equação de livro rearranjada para este circuito ou unidade prática (explicado no texto)."],
         ["COMPLEMENTAR", "Complementa o livro-base para fechar a verificação (fonte indicada)."],
         ["[usuário]", "Parâmetro ou restrição definida pelo usuário."],
         ["[CAD]", "Geometria extraída dos desenhos de produção e listas do conjunto CAD V4."],
         ["[cat]", "Dado típico ou nominal de catálogo (a confirmar no datasheet final; ver Pendências)."],
         ["[adotado]", "Hipótese de engenharia adotada no dimensionamento."],
         ["[req.]", "Critério ou limite normativo/técnico exigido."]],
        [3.2, 13.8], status=False,
    )


FOLHAS = [
    ("0", "Dados de entrada", "—", "1"),
    ("1", "Caracterização física e inercial do tambor", "mecânica de corpos rígidos; CAD V4", "2"),
    ("2", "Unidade de potência: motor térmico e bomba", "Vacca Eqs. 6.10a, 6.13a, 6.40, 6.44", "3"),
    ("3", "Motor de corte e comparação de arquiteturas", "Vacca Eqs. 6.10b, 6.11b, 6.41, 6.43", "4"),
    ("4", "Transmissão por correias e carga radial no motor", "Shigley Cap. 17", "5"),
    ("5", "Proteção inercial, partida, parada e escada de pressões", "Vacca §14; Rexroth Vol. 3", "6"),
    ("6", "Linhas hidráulicas e perdas de carga (Darcy-Weisbach)", "Fox Cap. 8; Fialho Cap. 6; Rexroth Vol. 3", "7"),
    ("7", "Casos de operação, balanço de potência e calor", "Vacca §4.3, Eqs. 6.13a, 6.44", "8"),
    ("8", "Balanço térmico, trocador, reservatório e filtragem", "Rexroth Vol. 3; ISO 4406", "9"),
    ("9", "Sensibilidade: deslocamento do motor e pressão", "—", "10"),
    ("10", "Verificações e conferência do modelo", "balanço de energia; Hagen-Poiseuille", "11"),
]


def _sequencia(Rp):
    Rp.h1("Sequência de cálculo")
    Rp.tabela(["Folha", "Assunto", "Livro / fonte", "Seção do notebook"], [list(x) for x in FOLHAS],
              [1.4, 7.6, 5.2, 2.8], status=False)
    Rp.h2("Encadeamento")
    Rp.lista([
        "Geometria do tambor no CAD → massa rotativa e momento de inércia polar J (Folha 1).",
        "Motor a combustão 24,0 hp (B&S) + bomba 11,3 cm³ → vazão real, potência hidráulica e reserva de torque (Folha 2).",
        "Comparação do orbital OMS 80 (CAD antigo) com motor de alta rotação 14 cm³ → velocidade de ponta e energia cinética (Folha 3).",
        "Polias Ø140 → Ø160 mm → força tangencial, carga radial no eixo do motor e verificação de norma das correias (Folha 4).",
        "Inércia J + energia cinética → manifold anti-cavitação e choque cross-port, tempos de partida/parada e escada de pressões (Folha 5).",
        "Vazão real + fluido ISO VG 46 → bitolas das 4 mangueiras, velocidades e perdas por Darcy-Weisbach (Folha 6).",
        "Perdas + rendimentos nos 7 casos de operação → potência útil no rolo e decomposição do calor gerado (Folha 7).",
        "Calor contínuo → trocador ar-óleo, equilíbrio térmico, volume do reservatório e filtragem ISO 4406 (Folha 8).",
        "Sensibilidade paramétrica (Folha 9) → verificações de projeto e conferência independente do modelo (Folha 10).",
    ])


def _resumo(Rp):
    Rp.h1("Resumo do projeto")
    Rp.par(
        "Desbastador florestal de tambor horizontal com largura útil de 717 mm, diâmetro de corte Ø %s mm, 13 dentes fixos, "
        "massa rotativa de %s kg e inércia polar J = %s kg·m². Unidade de potência com motor a combustão de %s hp (%s kW "
        "contínuos a %s rpm) acoplado direto (i = 1,00) a uma bomba de engrenagens Grupo 2 de %s cm³/rev (%s L/min reais). "
        "Comando proporcional 4/3 de centro motor (Danfoss PVG 32) alimenta o motor de engrenagens de %s cm³/rev (dreno "
        "externo L direto ao tanque) com manifold de proteção anti-cavitação (0,07 bar) e choque (215 bar) junto ao motor. "
        "Transmissão redutora por correias Ø%s → Ø%s mm (i = %s) entrega %s rpm no tambor (v_ponta = %s m/s, E_k = %s kJ)."
        % (f(ROTOR["D_corte_mm"], 0), f(M_ROTOR, 1), f(J_ROTOR, 4), f(MOTOR_COMB["P_bruta_hp"], 0), f(P_cont, 2),
           f(MOTOR_COMB["n_rpm"], 0), f(BOMBA["VD_cm3"], 1), f(Q_P, 2), f(MOTOR_HID["VD_cm3"], 0),
           f(TRANS["D_motora_mm"], 0), f(TRANS["D_movida_mm"], 0), f(i_red, 3), f(n_rolo, 0), f(v_ponta, 1), f(E_kin_kJ, 2))
    )
    n_ok = sum(1 for v in CHK_DET if v[4])
    n = len(CHK_DET)
    Rp.nota(
        "**%d de %d verificações atendidas** (Folha 10)." % (n_ok, n) if n_ok == n else
        "**%d de %d verificações atendidas.** Não atende: %s." % (n_ok, n, "; ".join(v[0] for v in CHK_DET if not v[4])),
        "ok" if n_ok == n else "nok",
    )
    lin = [
        ["Classe de unidade de potência", "15–24,0 hp (B&S) · 25–40 L/min @ 160–180 bar",
         "%s hp · %s L/min @ %s bar contínuos" % (f(MOTOR_COMB["P_bruta_hp"], 0), f(Q_P, 1), f(BOMBA["p_trab_bar"], 0)), "2"],
        ["Reserva do motor térmico", "P_eixo ≤ %s kW contínuos" % f(P_cont, 2),
         "%s kW contínuos (%s %% de reserva); %s kW no alívio" % (f(RES["corte continuo"]["P_motor"], 2), f(reserva_pct, 1), f(RES["pico alivio"]["P_motor"], 2)), "2, 7"],
        ["Velocidade na ponta do dente", "35 a 45 m/s (corte florestal)",
         "%s m/s (%s rpm; %s kJ de inércia)" % (f(v_ponta, 1), f(n_rolo, 0), f(E_kin_kJ, 2)), "3"],
        ["Polia mínima (correia B/BX)", "Ø ≥ 125 mm",
         "Ø%s → Ø%s mm (substitui Ø160→Ø80 do CAD antigo)" % (f(TRANS["D_motora_mm"], 0), f(TRANS["D_movida_mm"], 0)), "4"],
        ["Proteção inercial e dreno", "Roda-livre sem cavitar; p_dreno ≤ 2,0 bar",
         "Retenção B→A 0,07 bar + choque 215 bar (Sun RPEC) + backup PVLP 230 bar; dreno %s bar" % f(dp_dreno, 2), "5, 6"],
        ["Velocidades nas linhas", "Suc ≤ 1,2; P ≤ 5,0; T ≤ 2,5; L ≤ 1,0 m/s",
         "Suc %s; P %s; T %s; L %s m/s" % tuple(f(l["v_ms"], 2) for l in LINHAS_RES), "6"],
        ["Regime térmico (T_amb 35 °C)", "T_óleo ≤ 60 °C contínuo",
         "Trocador ≥ %s kW (%s W/K); T_eq ≈ %s °C com 280 W/K (ASA 0177 12V)" % (f(Q_cooler_spec, 2), f(P01_spec * 1000, 0), f(T_eq_cat, 1)), "8"],
    ]
    Rp.tabela(["Requisito", "Exigido", "Obtido", "Folha"], lin, [4.2, 4.8, 6.8, 1.2],
              legenda="Atendimento aos requisitos de projeto", status=False)
    Rp.tabela(
        ["Caso", "p_P [bar]", "Δp_m [bar]", "Q [L/min]", "n_rolo [rpm]", "T_rolo [N·m]", "P_eixo [kW]", "P_rolo [kW]", "Φ [kW]"],
        [[rot, RES[k]["p_P"], RES[k]["dp_m"], RES[k]["Q"], RES[k]["n_rolo"], RES[k]["T_rolo"],
          RES[k]["P_eixo"], RES[k]["P_rolo"], RES[k]["calor"]] for k, rot in CASOS_ORD],
        [3.1, 1.7, 1.7, 1.7, 1.8, 1.7, 1.8, 1.8, 1.7], legenda="Resumo por caso de operação", tam=15, status=False,
    )
    Rp.h2("Decisões de projeto")
    Rp.lista(DECISOES)
    Rp.h2("Pendências principais")
    Rp.lista(PENDENCIAS[:4])


GRUPOS = [
    ("Tambor de corte (CAD V4)", ("ROTOR",)),
    ("Motor a combustão e bomba", ("MOTOR_COMB", "BOMBA", "PVG32")),
    ("Motor hidráulico e transmissão por correias", ("MOTOR_HID", "TRANS")),
    ("Fluido, perdas singulares e linhas", ("FLUIDO", "PERDAS_COMP")),
    ("Térmica, reservatório e filtragem", ("TERMICO", "FILTRO")),
]


def _ns_val(gr, ch):
    obj = globals()[gr]
    return obj if ch is None else obj[ch]


def _folha0(Rp):
    Rp.folha(0, "Dados de entrada", "Dados de entrada",
             "Notebook: Seção 1 (ROTOR, MOTOR_COMB, BOMBA, MOTOR_HID, TRANS, FLUIDO, PERDAS_COMP, TERMICO, FILTRO)",
             "Todas as entradas desta execução. A coluna Origem distingue o que veio do usuário ou do CAD daquilo que é dado "
             "de catálogo ou hipótese adotada (itens a confirmar em Pendências).")
    for tit, grupos in GRUPOS:
        linhas = []
        for (gr, ch), (nome, simb, uni, org) in ORIGEM.items():
            if gr not in grupos:
                continue
            linhas.append((nome, _s(simb), [_ns_val(gr, ch)], uni, MARCA[org]))
        Rp.resultados(["Valor"], linhas, titulo="Folha de resultados — %s" % tit.lower())


def _folha1(Rp):
    Rp.folha(1, "Caracterização física e inercial do tambor", "Inércia do tambor",
             "Desenhos de produção e listas do conjunto CAD V4 · Notebook: Seção 2",
             "A massa rotativa e o momento de inércia polar J em torno do eixo de rotação determinam o torque necessário para "
             "acelerar o tambor e a energia cinética que precisa ser dissipada com segurança na parada.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Massa e inércia de cilindro oco",
        [["m", "=", "ρ", "π", par([sup(_s("r_e"), "2"), "−", sup(_s("r_i"), "2")]), "L", QUEBRA,
          "J", "=", frac("1", "2"), "m", par([sup(_s("r_e"), "2"), "+", sup(_s("r_i"), "2")])]],
        legenda=[("ρ", "massa específica do aço carbono", "kg/m³"),
                 (_s("r_e"), "raio externo da peça", "m"),
                 (_s("r_i"), "raio interno da peça", "m")],
        fonte="Mecânica de corpos rígidos (cilindro vazado axial)",
    )
    e2 = Rp.equacao(
        "Inércia de massas excêntricas (coquinhos e dentes)",
        [[_s("J_k"), "=", _s("m_k"), sup(_s("r_CG,k"), "2"), ",", "  ",
          _s("J_tot"), "=", soma("k", _s("J_k"))]],
        legenda=[(_s("r_CG,k"), "distância radial do centro de massa ao eixo", "m")],
        texto="Aproximação pelo teorema dos eixos paralelos desprezando o termo local pequeno frente a m·r².",
        tipo="COMPLEMENTAR", fonte="Dinâmica de rotação",
    )
    Rp.tabela(
        ["Subconjunto rotativo", "Geometria principal", "Qtd", "Massa [kg]", "Inércia J [kg·m²]", "Origem"],
        [[p["nome"], p["geo"], p["qtd"], p["m"], p["J"], e1 if p["tipo"] == "cil" else e2] for p in PECAS_ROTOR]
        + [["TOTAL DO CONJUNTO ROTATIVO", "L = 717 mm · Ø corte = 390 mm", sum(p["qtd"] for p in PECAS_ROTOR),
            M_ROTOR, J_ROTOR, e2]],
        [4.8, 4.9, 1.0, 1.8, 2.5, 2.0], legenda="Decomposição de massa e momento de inércia do tambor (CAD V4)",
        tam=15, status=False,
    )


def _folha2(Rp):
    Rp.folha(2, "Unidade de potência: motor térmico e bomba", "Unidade de potência",
             "Vacca & Franzoni (2021): Eqs. 6.10a, 6.13a, 6.40 e 6.44 · Bosch Rexroth Vol. 3 · Notebook: Seção 3",
             "Motor industrial de %s hp a %s rpm acoplado diretamente (i = 1,00) a uma bomba de engrenagens externas Grupo 2 "
             "de %s cm³/rev. A reserva de potência contínua impede o apagamento do motor térmico em cortes severos e na partida."
             % (f(MOTOR_COMB["P_bruta_hp"], 0), f(MOTOR_COMB["n_rpm"], 0), f(BOMBA["VD_cm3"], 1)))
    _fig_recorte(Rp, "bomba", "Reservatório 1.0, tela 1.4, motor 2.0, acoplamento 2.1, bomba 3.0, alívio 4.0 e M1")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Potência contínua do motor térmico",
        [[_s("P_E,cont"), "=", _s("k_cont"), _s("P_E,bruta")]],
        legenda=[(_s("k_cont"), "fator de regime contínuo (calor e altitude)", "–")],
        texto="Aplica-se derating de 0,85 conforme prática da Bosch Rexroth Vol. 3 para motores estacionários a gasolina.",
        tipo="COMPLEMENTAR", fonte="Bosch Rexroth, Hydraulic Trainer Vol. 3",
    )
    e2 = Rp.equacao(
        "Vazão real da bomba",
        [[_s("Q_P"), "=", frac([_s("V_D,P"), _s("n_P"), _s("η_v,P")], "1000")]],
        legenda=[(_s("V_D,P"), "deslocamento volumétrico da bomba", "cm³/rev"),
                 (_s("n_P"), "rotação da bomba", "rpm"),
                 (_s("η_v,P"), "rendimento volumétrico da bomba", "–")],
        fonte="Vacca & Franzoni (2021), Eqs. 6.10a e 6.40",
    )
    e3 = Rp.equacao(
        "Potência hidráulica e potência no eixo da bomba",
        [[_s("P_hid"), "=", frac([_s("Q_P"), _s("p_P")], "600"), ",", "  ",
          _s("P_eixo"), "=", frac(_s("P_hid"), [_s("η_v,P"), _s("η_hm,P")]), ",", "  ",
          _s("P_E"), "=", frac(_s("P_eixo"), _s("η_ac"))]],
        legenda=[(_s("p_P"), "pressão na saída da bomba", "bar"),
                 (_s("η_hm,P"), "rendimento hidromecânico da bomba", "–"),
                 (_s("η_ac"), "rendimento do acoplamento elástico", "–")],
        texto="A pressão na sucção é tomada como zero (referência atmosférica).",
        fonte="Vacca & Franzoni (2021), Eqs. 6.13a e 6.44",
    )
    Rp.resultados(["Valor"], [
        ("Potência bruta do motor a combustão", _s("P_E,bruta"), [MOTOR_COMB["P_bruta_kW"]], "kW", "[usuário]"),
        ("Potência contínua disponível", _s("P_E,cont"), [P_cont], "kW", e1),
        ("Vazão real da bomba", _s("Q_P"), [Q_P], "L/min", e2),
        ("Vazão piloto consumida no PVG 32 (PVP + PVEH)", _s("Q_pil"), [Q_pil_tot], "L/min", "[cat]"),
        ("Vazão útil efetiva entregue ao motor", _s("Q_mot"), [Q_mot], "L/min", "Q_P − Q_pil"),
        ("Potência hidráulica nominal (170 bar)", _s("P_hid"), [P_hid_nom], "kW", e3),
        ("Potência no eixo da bomba (170 bar)", _s("P_eixo"), [P_eixo_nom], "kW", e3),
        ("Potência pedida ao motor térmico (170 bar)", _s("P_E"), [P_mot_nom], "kW", e3),
        ("Reserva de potência contínua (170 bar)", None, [reserva_pct], "%", "(1 − P_E / P_E,cont)"),
        ("Potência no motor térmico — alívio início (190 bar)", _s("P_E,aliv"), [P_mot_aliv], "kW", e3),
        ("Potência no motor térmico — abertura plena PVP (200 bar)", _s("P_E,plena"), [P_mot_plena], "kW", e3),
    ])
    Rp.nota("Decisão de projeto (Rev. 2): reduziu-se a pressão contínua para 170 bar e o alívio PVP para 190 bar (+11,8 %) "
            "porque o catálogo Danfoss PVG 32 (p. 36, gráf. 157-83.10) mostra sobrepressão de +10 bar em abertura plena a "
            "35 L/min (200 bar). Com 190/200 bar, a demanda máxima fica em 14,20 kW ≤ 14,79 kW, evitando stall do motor Briggs & Stratton 24,0 HP (14,79 kW contínuos @ 3.400 rpm).", "ok")


def _folha3(Rp):
    Rp.folha(3, "Motor de corte e comparação de arquiteturas", "Motor de corte",
             "Vacca & Franzoni (2021): Eqs. 6.10b, 6.11b, 6.41 e 6.43 · Notebook: Seção 4",
             "Na faixa de 33,65 L/min úteis @ 170 bar (descontados 1,70 L/min de óleo piloto do PVG 32), o motor orbital OMS 80 do CAD antigo (com multiplicação 2:1 por polias Ø160→Ø80) "
             "gira o tambor a apenas 808 rpm (16,5 m/s, Cat. Hybel p. 32), menos da metade da velocidade de corte florestal (35–45 m/s). "
             "Compara-se o orbital original com motores de alta rotação de 14 cm³/rev acoplados a polias redutoras Ø140→Ø160 mm.")
    _fig_recorte(Rp, "corte", "Manifold de proteção 6.0 (6.1/6.2), motor 7.0 com dreno L, polias 7.1 e tambor 7.2")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Rotação do motor, rotação do tambor e velocidade na ponta do dente",
        [[_s("n_m"), "=", frac(["1000", _s("Q_mot"), _s("η_v,m")], _s("V_D,m")), ",", "  ",
          _s("n_rolo"), "=", frac(_s("n_m"), "i"), ",", "  ",
          _s("v_ponta"), "=", frac(["π", _s("D_corte"), _s("n_rolo")], "60")]],
        legenda=[(_s("V_D,m"), "deslocamento do motor hidráulico", "cm³/rev"),
                 ("i", "razão de transmissão D_movida / D_motora", "–"),
                 (_s("D_corte"), "diâmetro efetivo nas pontas dos dentes", "m")],
        fonte="Vacca & Franzoni (2021), Eqs. 6.10b e 6.41",
    )
    e2 = Rp.equacao(
        "Torque, potência útil no tambor e energia cinética",
        [[_s("T_m"), "=", frac([_s("Δp_m"), _s("V_D,m"), _s("η_hm,m")], "20π"), ",", "  ",
          _s("T_rolo"), "=", _s("T_m"), "i", _s("η_corr"), QUEBRA,
          _s("P_rolo"), "=", frac([_s("T_rolo"), _s("ω_rolo")], "1000"), ",", "  ",
          _s("E_k"), "=", frac(["1", _s("J_tot"), sup(_s("ω_rolo"), "2")], "2000")]],
        legenda=[(_s("Δp_m"), "queda de pressão efetiva no motor (Folha 6)", "bar"),
                 (_s("η_corr"), "rendimento da transmissão por correias", "–"),
                 (_s("ω_rolo"), "velocidade angular do tambor, 2π·n_rolo/60", "rad/s")],
        fonte="Vacca & Franzoni (2021), Eqs. 6.11b e 6.43",
    )
    Rp.resultados(
        [a["curto"] for a in ARQS],
        [("Deslocamento do motor", _s("V_D,m"), [a["Vm"] for a in ARQS], "cm³/rev", "[cat]"),
         ("Relação de polias (mov./mot.)", "i", [a["i"] for a in ARQS], "–", "[adotado]"),
         ("Rotação do motor", _s("n_m"), [a["n_m"] for a in ARQS], "rpm", e1),
         ("Rotação do tambor", _s("n_rolo"), [a["n_rolo"] for a in ARQS], "rpm", e1),
         ("Velocidade na ponta do dente", _s("v_ponta"), [a["v_ponta"] for a in ARQS], "m/s", e1),
         ("Energia cinética do rotor", _s("E_k"), [a["E_kin"] for a in ARQS], "kJ", e2),
         ("Torque contínuo no motor", _s("T_m"), [a["T_m"] for a in ARQS], "N·m", e2),
         ("Torque contínuo no tambor", _s("T_rolo"), [a["T_rolo"] for a in ARQS], "N·m", e2),
         ("Potência útil no tambor", _s("P_rolo"), [a["P_rolo"] for a in ARQS], "kW", e2),
         ("Rendimento global (P_rolo / P_eixo)", _s("η_glob"), [a["eta_glob_pct"] for a in ARQS], "%", e2),
         ("Calor rejeitado ao óleo", "Φ", [a["calor"] for a in ARQS], "kW", "[7.2]")],
        titulo="Folha de resultados — comparação de arquiteturas (@ 33,65 L/min úteis, 170 bar)",
    )
    Rp.figura(_fig_arquiteturas(), "Comparação quantitativa das três arquiteturas de motor e polias", largura_cm=16.5)
    Rp.nota("Decisão de projeto (Rev. 2): pelo catálogo Hybel (p. 32), o H-OMS 80 (80,5 cm³/rot, máx. 810 rpm) entrega apenas 16,5 m/s na ponta do dente. O motor de engrenagens Gr. 2 de 14 cm³ (Casappa PLM20.14 / Rexroth AZMF-014) atinge 39,5 m/s mesmo descontando 1,7 L/min de óleo piloto do PVG 32, com custo muito inferior ao circuito fechado hidrostático.", "ok")


def _folha4(Rp):
    Rp.folha(4, "Transmissão por correias e carga radial no motor", "Correias e carga radial",
             "Budynas & Nisbett — Shigley 10ª ed., Cap. 17 · Notebook: Seção 5",
             "A troca das polias multiplicadoras Ø160→Ø80 mm (que violavam o diâmetro mínimo de 125 mm da correia perfil B) "
             "pelas polias redutoras Ø140→Ø160 mm resolve a fadiga por flexão da correia e ajusta a rotação do tambor para "
             "1.935 rpm (39,5 m/s na ponta). Calcula-se a carga radial imposta ao eixo do motor hidráulico.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Velocidade da correia e força tangencial",
        [[_s("v_c"), "=", frac(["π", _s("D_1"), _s("n_m")], "60000"), ",", "  ",
          _s("F_t"), "=", frac(["2000", _s("T_m")], _s("D_1"))]],
        legenda=[(_s("D_1"), "diâmetro primitivo da polia motora", "mm"),
                 (_s("T_m"), "torque no eixo do motor hidráulico", "N·m")],
        fonte="Shigley 10ª ed., Cap. 17",
    )
    e2 = Rp.equacao(
        "Carga radial resultante no eixo do motor",
        [[_s("F_r"), "=", _s("F_t"), frac([_s("k_T"), "+", "1"], [_s("k_T"), "−", "1"])]],
        legenda=[(_s("k_T"), "razão de tração F_1 / F_2 em correias em V (5:1)", "–")],
        texto="Com k_T = 5 (prática de projeto para correias em V bem tensionadas), F_r = 1,5 · F_t.",
        tipo="COMPLEMENTAR", fonte="Shigley 10ª ed., §17-2",
    )
    Rp.resultados(["Contínuo (170 bar)", "Alívio (190 bar)"], [
        ("Torque no eixo do motor", _s("T_m"), [T_m_cont, T_m_pico], "N·m", "[3.2]"),
        ("Velocidade linear da correia", _s("v_c"), [v_correia, v_correia], "m/s", e1),
        ("Força tangencial na polia motora", _s("F_t"), [F_t_cont, F_t_pico], "N", e1),
        ("Carga radial no eixo do motor", _s("F_r"), [F_r_cont, F_r_pico], "N", e2),
        ("Diâmetro mínimo de norma (perfil B)", _s("D_min"), [125.0, 125.0], "mm", "[req.]"),
    ])
    Rp.nota("Especificar o motor 7.0 com **rolamento frontal reforçado (outboard bearing)** ou manter mancal de apoio junto "
            "ao eixo extensor: motores de engrenagens padrão Grupo 2 sem mancal frontal não toleram %s N radiais contínuos."
            % f(F_r_cont, 0))


def _folha5(Rp):
    Rp.folha(5, "Proteção inercial, partida, parada e escada de pressões", "Proteção e ajustes",
             "Vacca & Franzoni (2021), §14 · Bosch Rexroth Vol. 3 · Notebook: Seção 6",
             "Um tambor com %s kJ a %s rpm se comporta como volante de inércia. Se o comando fechar bruscamente sem caminho de "
             "recirculação, o motor vira bomba, gera picos destrutivos na saída e cavita na entrada. O circuito combina centro "
             "motor (5.0), retenção anti-cavitação B→A (6.1), choque cross-port A→B (6.2) e dreno externo L."
             % (f(E_kin_kJ, 2), f(n_rolo, 0)))
    _fig_recorte(Rp, "comando", "Comando 4/3 centro motor proporcional 5.0 (Danfoss PVG 32)")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Tempo de partida inercial (torque constante no alívio)",
        [[_s("t_part"), "=", frac([_s("J_tot"), _s("ω_rolo")], [_s("T_rolo,pico"), "−", _s("T_res")])]],
        legenda=[(_s("T_rolo,pico"), "torque disponível no tambor no alívio (190 bar), subtraído do arrasto T_res = 6,5 N·m", "N·m")],
        texto="Representa o limite inferior físico; a rampa eletrônica do comando proporcional (Y1) estende a aceleração para "
              "5,0 s (≥ 1,2 × 3,91 s) para suavizar o tranco mecânico e térmico mesmo sob arrasto total.",
        tipo="COMPLEMENTAR", fonte="Dinâmica de rotação",
    )
    e2 = Rp.equacao(
        "Tempo estimado de parada em roda-livre",
        [[_s("t_roda"), "=", frac([_s("J_tot"), _s("ω_rolo")], _s("T_res"))]],
        legenda=[(_s("T_res"), "torque resistivo em vazio (mancais + ventilação + retenção 6.1)", "N·m")],
        texto="Na parada em roda-livre o óleo recircula por 6.1 (Sun CXFA-XBN, 0,07 bar) sem picos e garantindo p_suc = 0,89 bar abs mesmo com motor desligado (Q_P = 0) de pressão; a desaceleração é suave "
              "(estimativa dependente do torque de arrasto real, a medir em campo).",
        tipo="COMPLEMENTAR", fonte="Dinâmica de rotação",
    )
    Rp.resultados(["Valor"], [
        ("Velocidade angular do tambor", _s("ω_rolo"), [w_rolo], "rad/s", "[3.1]"),
        ("Energia cinética armazenada", _s("E_k"), [E_kin_kJ], "kJ", "[3.2]"),
        ("Torque líquido de aceleração (190 bar − T_res)", _s("T_liq"), [T_liq_pico], "N·m", "T_rolo,pico − T_res"),
        ("Tempo mínimo físico de partida", _s("t_part"), [t_partida], "s", e1),
        ("Rampa do comando proporcional Y1", _s("t_rampa"), [DINAMICA["t_rampa_cmd_s"]], "s", "[adotado]"),
        ("Tempo estimado de parada em roda-livre", _s("t_roda"), [t_parada_livre], "s", e2),
    ], titulo="Folha de resultados — dinâmica de partida e parada")
    from componentes_desbastador import pvg32_modulos
    Rp.h2("Seleção detalhada do comando Danfoss PVG 32 + PVE Series 4 (Conceito B2)", antes=180)
    Rp.par("Cada módulo abaixo foi selecionado diretamente dos catálogos Danfoss PVG 32 (520L0344) e PVE Series 4 "
           "(BC152886484010). Destacam-se quatro decisões críticas: (i) PVP 157B5012 open-centre com cavidade PVPX para "
           "parada de emergência fail-safe; (ii) PVB 157B6238 com compensador amortecido (rampa independente de carga e "
           "expansão modular) vs PVB 157B6130; (iii) Carretel D 157B7123 (65 L/min) em vez do C (40 L/min), reduzindo Δp "
           "B→T de 4,5 para 2,2 bar (Cat. p. 43); e (iv) PVEH 157B4092 (Deutsch IP67, monitoramento ativo em 500 ms) em vez "
           "do PVEO-R, cuja rampa hidráulica dura apenas 0,35 s e não possui supervisão de falha (Cat. PVE p. 16, 34). "
           "Como o carretel aberto PVBS é estrangulado (~110 bar @ 35 L/min, Cat. p. 43) e a PVLP perde ~3,5 bar a 4,5 m do "
           "motor, o manifold local no motor (Sun CXFA-XBN 0,07 bar + Sun RPEC 215 bar) permanece obrigatório.")
    Rp.tabela(
        ["Pos.", "Módulo Danfoss", "Código", "Fonte", "Justificativa técnica"],
        [[m["pos"], m["modulo"], m["codigo"], m["cat"], m["justificativa"]] for m in pvg32_modulos()],
        [1.1, 4.4, 2.7, 2.6, 6.2], legenda="Configuração de compra do comando proporcional Danfoss PVG 32 + PVE",
        tam=13, status=False,
    )
    criterio = [
        ("Retenção anti-cavitação 6.1 (Sun CXFA)", AJ["anticavitacao"], "bar", "recirculação local p/ 12,47 kJ (p_suc=0,89 bar abs c/ Q_P=0)"),
        ("By-pass do filtro de retorno 9.0", FILTRO["bypass"], "bar", "proteção elemento 10 µm abs [cat]"),
        ("Limite de contrapressão no dreno L", AJ["dreno_max"], "bar", "limite retentor eixo motor [cat]"),
        ("By-pass do trocador 8.1", AJ["bypass_cooler"], "bar", "proteção colmeia partida a frio [adotado]"),
        ("Pressão nominal de corte contínuo", BOMBA["p_trab_bar"], "bar", "18,4 % reserva no motor térmico [adotado]"),
        ("Alívio principal PVP 157B5012 (início)", AJ["alivio_principal"], "bar", "p_trab + 20 bar (+11,8 %)"),
        ("Alívio principal PVP (abertura plena)", AJ["alivio_plena"], "bar", "+10 bar override @ 35 L/min (Cat. p.36)"),
        ("Alívio choque cross-port 6.2 (Sun RPEC)", AJ["choque_cross"], "bar", "+15 bar sobre plena PVP; 35 bar abaixo de 250"),
        ("Backup choque/sucção PVLP (157B2230)", AJ["pvlp_backup"], "bar", "redundância no bloco PVB < 250 bar"),
        ("Pressão máxima de pico do motor 7.0", MOTOR_HID["p_pico_bar"], "bar", "limite catálogo motor Gr. 2 [cat]"),
        ("Pressão máxima contínua PVG 32 (PVS)", PVG32["p_lim_PVS_bar"], "bar", "Cat. PVG 32 p. 14 c/ placa PVS 157B2000"),
    ]
    Rp.resultados(["Valor"], [(n, None, [v], u, c) for n, v, u, c in criterio], titulo="Folha de resultados — escada de pressões coordenada (Rev. 2)")
    Rp.figura(_fig_escada(), "Escada de pressões do circuito (incluindo sobrepressão PVP e backup PVLP)", largura_cm=15.0)


def _folha6(Rp):
    Rp.folha(6, "Linhas hidráulicas e perdas de carga", "Linhas e perdas",
             "Fox, McDonald & Pritchard 8ª ed., Cap. 8 · Fialho 6ª ed., Cap. 6 · Bosch Rexroth Vol. 3 · Notebook: Seção 7",
             "Bitolas padronizadas em mangueiras SAE/EN com conexões elastoméricas Parker Seal-Lok ORFS / BSPP-ED (ISO 8434-3 / ISO 1179, zero rosca cônica NPT/BSPT), verificadas pelos limites de velocidade da "
             "Bosch Rexroth e perdas calculadas pela equação de Darcy-Weisbach para óleo ISO VG 46 a %s °C (ρ = %s kg/m³, "
             "ν = %s cSt)." % (f(FLUIDO["T_ref_C"], 0), f(FLUIDO["rho_kgm3"], 0), f(FLUIDO["nu_cSt"], 0)))
    Rp.equacoes()
    e1 = Rp.equacao(
        "Velocidade média e número de Reynolds",
        [["v", "=", frac(["4", "Q"], ["60000", "π", sup("d", "2")]), ",", "  ",
          "Re", "=", frac(["v", "d"], "ν")]],
        legenda=[("Q", "vazão na linha", "L/min"),
                 ("d", "diâmetro interno da mangueira", "m"),
                 ("ν", "viscosidade cinemática do óleo", "m²/s")],
        fonte="Fox et al. 8ª ed., Cap. 8",
    )
    e2 = Rp.equacao(
        "Perda de carga distribuída e localizada (Darcy-Weisbach)",
        [["Δp", "=", par(["f", frac("L", "d"), "+", soma("", "K")]), frac(["ρ", sup("v", "2")], ["2", "·", sup("10", "5")])]],
        legenda=[("f", "fator de atrito (64/Re laminar; 0,3164/Re^0,25 Blasius)", "–"),
                 ("K", "soma de coeficientes de perdas singulares (conexões/curvas)", "–")],
        fonte="Fox et al. 8ª ed., Eq. 8.34; Fialho 6ª ed., Cap. 6",
    )
    Rp.tabela(
        ["Linha", "Q [L/min]", "L [m]", "Mangueira", "d [mm]", "v [m/s]", "v lim [m/s]", "Re", "Δp [bar]"],
        [[l["linha"], l["Q"], l["L_m"], "%s (%s)" % (l["espec"], l["traco"]), l["d_mm"], l["v_ms"], l["v_lim"], l["Re"], l["dp_bar"]]
         for l in LINHAS_RES],
        [4.0, 1.4, 1.0, 3.6, 1.2, 1.3, 1.4, 1.3, 1.8], legenda="Dimensionamento e perda de carga nas mangueiras (Eqs. %s e %s)" % (e1, e2),
        tam=14, status=False,
    )
    Rp.resultados(["Valor"], [
        ("Perda na mangueira de pressão (5/8\")", _s("Δp_mP"), [dp_mang_P], "bar", e2),
        ("Perda em comando 5.0 + manifold 6.0 (lado P)", _s("Δp_val"), [PERDAS_COMP["dp_cmd_man_P_bar"]], "bar", "[adotado]"),
        ("Perda total na linha de pressão", _s("Δp_P"), [dp_P_tot], "bar", "soma"),
        ("Perda na mangueira de retorno (3/4\")", _s("Δp_mT"), [dp_mang_T], "bar", e2),
        ("Perda em retorno comando + trocador 8.0 + filtro 9.0", _s("Δp_ret"), [PERDAS_COMP["dp_ret_comp_bar"]], "bar", "[adotado]"),
        ("Contrapressão total na linha de retorno", _s("p_B"), [dp_T_tot], "bar", "soma"),
        ("Perda total no circuito (P + T)", _s("Δp_tot"), [dp_circ_tot], "bar", "Δp_P + p_B"),
        ("Queda útil no motor (170 bar)", _s("Δp_m"), [dp_m_cont], "bar", "p_P − Δp_tot"),
        ("Contrapressão no dreno L — quente (55 °C)", _s("p_L"), [dp_dreno], "bar", e2),
        ("Contrapressão no dreno L — frio (10 °C, 230 cSt)", _s("p_L,frio"), [dp_dreno_frio], "bar", "λ = 75/Re"),
        ("Pressão absoluta sucção bomba — frio (10 °C)", _s("p_in,frio"), [p_in_bomba_frio], "bar abs", "≥ 0,80 bar abs"),
    ], titulo="Folha de resultados — balanço de perdas de carga (quente e partida a frio)")
    from componentes_desbastador import conexoes_parker
    Rp.tabela(
        ["Aplicação", "Código Parker", "Tipo (ORFS / BSPP-ED)", "p din. [bar]", "Qtd"],
        [[c["local"], c["codigo"], c["tipo"], c["p_din_bar"], c["qtd"]] for c in conexoes_parker()],
        [5.8, 3.4, 4.8, 1.8, 1.2], legenda="Conexões elastoméricas Parker Seal-Lok e diagnóstico SensoControl (Cat. 4300 p. A15, L5)",
        tam=13, status=False,
    )


def _folha7(Rp):
    Rp.folha(7, "Casos de operação, balanço de potência e calor", "Casos e calor",
             "Vacca & Franzoni (2021): Eqs. 6.13a e 6.44; §4.3 · Notebook: Seção 8",
             "Balanço completo de potência e decomposição do calor rejeitado ao óleo nos sete regimes de operação (incluindo standby neutro PVG 32 e stall travado a 190 bar) do "
             "desbastador. A soma das parcelas por componente fecha exatamente com Φ = P_eixo − P_eixo,motor (Folha 10).",
             paisagem=True)
    Rp.equacoes()
    e1 = Rp.equacao(
        "Potência útil no eixo do motor hidráulico e calor total no óleo",
        [[_s("P_m,eixo"), "=", frac([_s("T_m"), _s("ω_m")], "1000"), ",", "  ",
          "Φ", "=", _s("P_eixo"), "−", _s("P_m,eixo")]],
        legenda=[(_s("P_eixo"), "potência mecânica no eixo da bomba", "kW"),
                 (_s("P_m,eixo"), "potência mecânica no eixo do motor hidráulico", "kW")],
        texto="As perdas das correias (1 − η_corr) vão direto para o ar ambiente, não entram no óleo.",
        fonte="Vacca & Franzoni (2021), Eqs. 6.13a e 6.44; §4.3",
    )
    e2 = Rp.equacao(
        "Decomposição do calor por componente",
        [["Φ", "=", _s("Φ_bomba"), "+", _s("Φ_lin"), "+", _s("Φ_val"), "+", _s("Φ_mot"), "+", _s("Φ_ret"), QUEBRA,
          _s("Φ_bomba"), "=", _s("P_eixo"), "−", frac([_s("Q_P"), _s("p_P")], "600"), ",", "  ",
          _s("Φ_mot"), "=", frac([_s("Q_mot"), _s("Δp_m")], "600"), "−", _s("P_m,eixo")]],
        texto="Cada perda de carga Δp rejeita Q·Δp/600 em calor no óleo. A soma fecha com Φ a menos de 10⁻⁶ kW (Folha 10).",
        tipo="COMPLEMENTAR", fonte="Vacca & Franzoni (2021), §4.3",
    )
    Rp.resultados([r for _, r in CASOS_ORD], [
        ("Pressão na saída da bomba", _s("p_P"), _por_caso("p_P"), "bar", "[usuário]"),
        ("Queda útil no motor", _s("Δp_m"), _por_caso("dp_m"), "bar", "[6.2]"),
        ("Vazão entregue", _s("Q_P"), _por_caso("Q"), "L/min", "[2.2]"),
        ("Rotação do tambor", _s("n_rolo"), _por_caso("n_rolo"), "rpm", "[3.1]"),
        ("Torque no tambor", _s("T_rolo"), _por_caso("T_rolo"), "N·m", "[3.2]"),
        ("Potência no eixo da bomba", _s("P_eixo"), _por_caso("P_eixo"), "kW", "[2.3]"),
        ("Potência no motor térmico", _s("P_E"), _por_caso("P_motor"), "kW", "[2.3]"),
        ("Potência no eixo do motor hid.", _s("P_m,eixo"), _por_caso("P_m_eixo"), "kW", e1),
        ("Potência útil no tambor", _s("P_rolo"), _por_caso("P_rolo"), "kW", "[3.2]"),
        ("Calor total rejeitado ao óleo", "Φ", _por_caso("calor"), "kW", e1),
    ], titulo="Folha de resultados — desempenho por caso")
    Rp.resultados([r for _, r in CASOS_ORD], [
        ("Bomba 3.0", _s("Φ_bomba"), _por_caso("Phi_bomba"), "kW", e2),
        ("Mangueiras (P e T)", _s("Φ_lin"), _por_caso("Phi_linhas"), "kW", e2),
        ("Comando 5.0 + manifold 6.0", _s("Φ_val"), _por_caso("Phi_valvulas"), "kW", e2),
        ("Motor hidráulico 7.0", _s("Φ_mot"), _por_caso("Phi_motor"), "kW", e2),
        ("Retorno (trocador + filtro + comando)", _s("Φ_ret"), _por_caso("Phi_retorno"), "kW", e2),
    ], titulo="Folha de resultados — origem do calor por componente")
    Rp.figura(_fig_perdas(), "Calor rejeitado ao óleo por componente e potência no eixo da bomba", largura_cm=19.5)


def _folha8(Rp):
    Rp.folha(8, "Balanço térmico, trocador, reservatório e filtragem", "Térmica e filtragem",
             "Bosch Rexroth Vol. 3 · ISO 4406 · Notebook: Seção 9",
             "Em corte contínuo pesado (170 bar, com perdas reais PVG 32), o óleo recebe %s kW de calor. O reservatório móvel de %s L úteis dissipa "
             "menos de 10 %% disso por convecção natural, tornando o trocador ar-óleo obrigatório."
             % (f(RES["corte continuo"]["calor"], 2), f(TERMICO["V_tanque_util_L"], 0)))
    _fig_recorte(Rp, "retorno", "Trocador ar-óleo 8.0, by-pass 8.1, filtro de retorno 9.0 e retorno mergulhado em 1.0")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Dissipação natural do reservatório e capacidade pedida ao trocador",
        [[_s("Φ_tq"), "=", "k", _s("A_tq"), par([_s("T_óleo"), "−", _s("T_ar")]), QUEBRA,
          _s("Φ_troc"), "=", _s("f_suj"), par(["Φ", "−", _s("Φ_tq")]), ",", "  ",
          _s("P_01"), "=", frac(_s("Φ_troc"), [_s("T_óleo"), "−", _s("T_ar")])]],
        legenda=[("k", "coeficiente global tanque-ar (~14 W/m²K)", "W/(m²·K)"),
                 (_s("f_suj"), "fator de margem para poeira florestal (1,25)", "–"),
                 (_s("P_01"), "dissipação específica de catálogo do trocador", "kW/K")],
        tipo="COMPLEMENTAR", fonte="Bosch Rexroth, Hydraulic Trainer Vol. 3; catálogos de trocadores",
    )
    e2 = Rp.equacao(
        "Temperatura de equilíbrio do óleo e tempo de residência do tanque",
        [[_s("T_eq"), "=", _s("T_ar"), "+", frac("Φ", [_s("P_01,cat"), "+", "k", _s("A_tq")]), ",", "  ",
          "τ", "=", frac(_s("V_tq"), _s("Q_P"))]],
        legenda=[(_s("P_01,cat"), "dissipação específica do trocador selecionado", "kW/K"),
                 ("τ", "tempo médio de residência no reservatório", "min")],
        tipo="COMPLEMENTAR", fonte="Balanço térmico em regime permanente; prática móbil",
    )
    Rp.resultados(["Valor"], [
        ("Calor contínuo no óleo (170 bar)", "Φ", [RES["corte continuo"]["calor"]], "kW", "[7.1]"),
        ("Dissipação natural do tanque (ΔT = 25 K)", _s("Φ_tq"), [Q_tanque_kW], "kW", e1),
        ("Capacidade mínima do trocador (1,25×)", _s("Φ_troc"), [Q_cooler_spec], "kW", e1),
        ("Capacidade específica mínima (P_01)", _s("P_01"), [P01_spec], "kW/K", e1),
        ("Temperatura equilíbrio — ASA 0177 (280 W/K) limpo", _s("T_eq,limp"), [T_eq_cat], "°C", e2),
        ("Temperatura equilíbrio — c/ poeira florestal 1,25×", _s("T_eq,suj"), [T_eq_sujo], "°C", e2),
        ("Tempo até 65 °C em stall contínuo (190 bar)", _s("t_stall"), [t_stall_65_s], "s", "corte via TT1→PVPX"),
        ("Volume útil / total do reservatório", _s("V_tq"), [TERMICO["V_tanque_util_L"]], "L", "[adotado]"),
        ("Tempo de residência (V_tq / Q_P)", "τ", [tau_tq], "min", e2),
        ("Vazão nominal do filtro de retorno (≥ 2·Q_P)", _s("Q_F"), [FILTRO["Q_nom"]], "L/min", "2 × [2.2]"),
        ("Limpeza alvo do fluido", None, [FILTRO["iso_4406"]], "ISO 4406", "[req.]"),
    ])
    Rp.figura(_fig_linhas_termica(), "Velocidades nas mangueiras (esquerda) e equilíbrio térmico do óleo em função de T_amb (direita)", largura_cm=16.5)


def _folha9(Rp):
    Rp.folha(9, "Sensibilidade: deslocamento do motor e pressão", "Sensibilidade",
             "Notebook: Seção 10",
             "Mostra quanto mudam a velocidade de ponta, o torque no tambor e a demanda do motor térmico ao variar o "
             "deslocamento comercial do motor hidráulico (mantendo bomba e polias) ou a pressão contínua de trabalho.")
    Rp.tabela(
        ["V_m [cm³/rev]", "n_motor [rpm]", "n_rolo [rpm]", "v_ponta [m/s]", "T_rolo [N·m]", "E_k [kJ]"],
        [[s["Vm"], s["n_m"], s["n_rolo"], s["v_ponta"], s["T_rolo"], s["E_kin"]] for s in SENS_VM],
        [2.8, 2.8, 2.8, 2.9, 2.9, 2.8], legenda="Sensibilidade ao deslocamento do motor (Q_mot = 33,65 L/min úteis, polias Ø140→Ø160)",
        status=False,
    )
    Rp.tabela(
        ["p_P [bar]", "Δp_m [bar]", "P_eixo [kW]", "P_motor comb. [kW]", "P_rolo [kW]", "Calor Φ [kW]"],
        [[s["p_trab"], s["dp_m"], s["P_eixo"], s["P_motor"], s["P_rolo"], s["calor"]] for s in SENS_P],
        [2.7, 2.7, 2.9, 3.2, 2.8, 2.7], legenda="Sensibilidade à pressão de trabalho (motor 14 cm³, Q_P = 35,35 L/min / Q_mot = 33,65 L/min)",
        status=False,
    )
    Rp.figura(_fig_sensibilidade(), "Sensibilidade da velocidade/torque ao motor e da potência/demanda à pressão", largura_cm=16.5)


def _folha10(Rp, J):
    Rp.folha(10, "Verificações e conferência do modelo", "Verificações",
             "Notebook: Seção 11 (CHK_DET e CONF) · JSON exportado",
             "Verificações contra os requisitos de projeto, conferência física independente das equações (balanço de energia, "
             "Hagen-Poiseuille exato, trabalho-energia na partida) e conferência automática dos valores do memorial contra o JSON.")
    Rp.h2("Folha de resultados — verificações de projeto", antes=220)
    Rp.tabela(
        ["Verificação", "Obtido", "Referência", "Unidade", "Situação"],
        [[n, o, r_, u, "OK" if ok else "!!"] for n, o, r_, u, ok in CHK_DET],
        [8.4, 2.0, 2.6, 1.6, 1.4], legenda="Verificações de projeto (CHK_DET)", tam=15,
    )
    Rp.h2("Folha de resultados — conferência do modelo", antes=220)
    Rp.tabela(
        ["Conferência", "Obtido", "Referência", "Unidade", "Situação"],
        [[n, o, r_, u, "OK" if ok else "!!"] for n, o, r_, u, ok in CONF],
        [8.4, 2.0, 2.6, 1.6, 1.4], legenda="Conferência independente das contas (CONF)", tam=14,
    )
    pares = [
        ("Massa do tambor [kg]", M_ROTOR, J["rotor"]["massa_kg"], 2),
        ("Inércia polar J [kg·m²]", J_ROTOR, J["rotor"]["J_kgm2"], 5),
        ("Vazão real da bomba [L/min]", Q_P, J["bomba"]["Q"], 2),
        ("Potência contínua motor comb. [kW]", P_cont, J["motor_comb"]["P_cont_kW"], 2),
        ("Rotação do tambor [rpm]", n_rolo, J["rotor"]["n_rolo"], 1),
        ("Velocidade de ponta [m/s]", v_ponta, J["rotor"]["v_ponta_ms"], 2),
        ("Energia cinética [kJ]", E_kin_kJ, J["rotor"]["E_kin_kJ"], 2),
        ("Queda útil no motor [bar]", dp_m_cont, J["motor_hid"]["dp_util"], 2),
        ("Contrapressão no dreno L [bar]", dp_dreno, J["linhas"][3]["dp_bar"], 3),
        ("Calor contínuo no óleo [kW]", RES["corte continuo"]["calor"], J["casos"]["corte continuo"]["calor"], 2),
        ("Capacidade específica trocador [kW/K]", P01_spec, J["termico"]["P01_spec"], 4),
    ]
    lin = [[n, round(a, c), b, "OK" if abs(round(a, c) - b) < 1e-9 else "!!"] for n, a, b, c in pares]
    Rp.h2("Folha de resultados — memorial × JSON", antes=220)
    Rp.tabela(["Valor", "Memorial", "JSON", "Situação"], lin, [8.2, 3.0, 3.0, 1.8],
              legenda="Valores deste memorial conferidos contra projeto_hidraulico_desbastador_resultados.json")
    n_ok = sum(1 for v in CHK_DET if v[4]) + sum(1 for v in CONF if v[4]) + sum(1 for l in lin if l[-1] == "OK")
    n = len(CHK_DET) + len(CONF) + len(lin)
    Rp.nota("**%d de %d** verificações e conferências atendidas." % (n_ok, n), "ok" if n_ok == n else "nok")


def _fecho(Rp, comp):
    Rp.h1("Pendências e valores a confirmar")
    Rp.lista(PENDENCIAS)
    Rp.h1("Limitações")
    Rp.lista([
        "Modelo hidráulico e térmico em regime permanente: não simula transitório de pico de pressão em impacto súbito "
        "(a atuação da válvula de choque 6.2 e a partida inercial são avaliadas por balanço de torque constante).",
        "Rendimentos volumétricos e hidromecânicos constantes de catálogo (bomba e motor); em campo variam com viscosidade, "
        "pressão e rotação.",
        "As perdas nas mangueiras usam Darcy-Weisbach para ISO VG 46 a 55 °C; na partida a frio (≤ 15 °C) a viscosidade sobe "
        "e a retenção de by-pass 8.1 (3,0 bar) protege o trocador.",
        "Massa e momento de inércia do tambor (%s kg; %s kg·m²) foram calculados analiticamente a partir das cotas dos "
        "desenhos de produção V4; confirmar os valores exatos nas propriedades de massa do modelo CAD montado."
        % (f(M_ROTOR, 1), f(J_ROTOR, 3)),
        "Torque resistivo em vazio (para o tempo de parada em roda-livre) é adotado e depende do arrasto aerodinâmico dos "
        "dentes e dos mancais SKF 32008 X; medir no primeiro ensaio de bancada.",
    ])
    Rp.h1("Referências")
    Rp.lista([
        "VACCA, A.; FRANZONI, G. Hydraulic Fluid Power: Fundamentals, Applications, and Circuit Design. Wiley, 2021.",
        "BOSCH REXROTH. The Hydraulic Trainer, Vol. 3: Planning and Design of Hydraulic Power Systems.",
        "FIALHO, A. B. Automação Hidráulica: Projetos, Dimensionamento e Análise de Circuitos. 6ª ed. São Paulo: Érica.",
        "FOX, R. W.; McDONALD, A. T.; PRITCHARD, P. J. Introdução à Mecânica dos Fluidos. 8ª ed. LTC.",
        "BUDYNAS, R. G.; NISBETT, J. K. Shigley's Mechanical Engineering Design. 10th ed. McGraw-Hill (Cap. 17 — Correias).",
        "DANFOSS. PVG 32 Proportional Valve — Technical Information 520L0344 (Rev GB, Apr 2010); PVE Series 4 — BC152886484010en (Apr 2020).",
        "HYBEL. Catálogo Técnico de Motores Orbitais (Série H-OMS, p. 32). PARKER HANNIFIN. Catalog 4300 Seal-Lok ORFS & Diagnostic (p. A15, L5).",
        "ISO 4413 (segurança de sistemas hidráulicos), ISO 13850 (parada de emergência), ISO 8434-3 (ORFS), ISO 1219-1 e ISO 4406.",
    ])
    Rp.h1("Anexo A — Lista de componentes", paisagem=True)
    Rp.tabela(
        ["Item", "Descrição", "Dado", "Especificação", "Qtd"],
        [[c["item"], c["descricao"], c["dado"], c["espec"] or "—", c["qtd"]] for c in comp],
        [1.6, 5.2, 3.2, 13.2, 1.0],
        legenda="Lista de componentes (componentes_desbastador.py; mesma numeração do esquema ISO 1219-1)",
        tam=14, status=False,
    )


_PROPRIOS = {k for k in globals() if not k.startswith("__")} - {"PASTA"}
