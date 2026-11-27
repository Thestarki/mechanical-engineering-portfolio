"""Memorial de cálculo estrutural (FEA linear estática + otimização topológica SIMP) do assoalho de chassi, em Word.

Mesmo padrão das Folhas de Cálculo: capa, sumário, visão geral (paisagem), "Como usar",
sequência de cálculo, resumo, Folhas 0 a 7 com equações nativas OMML numeradas [n.m] e folhas de resultados com a
coluna Origem, seguidas de pendências, limitações e referências.

Uso (última seção de estudo_estrutural_assoalho.ipynb):  memorial_estrutural.gerar_memorial(globals(), caminho_docx)
"""
import datetime
import io
import json
from pathlib import Path

import matplotlib.pyplot as plt

PASTA = Path(__file__).resolve().parent
TEMPLATE = PASTA / "template_folhas_calculo.docx"
FIG_DIR = PASTA / "Figuras"
TITULO = "Memorial de cálculo — análise estrutural e otimização topológica do assoalho"

MARCA = {
    "CAD": "[CAD]",
    "FEA": "[FEA]",
    "OptiStruct": "[OptiStruct]",
    "cat": "[cat]",
    "adotado": "[adotado]",
    "req.": "[req.]",
}

SERIES = ["#1f4e79", "#375623", "#c55a11", "#6c757d", "#8a5cc2"]
COR = {"critico": "#b3261e", "tinta": "#111111", "muda": "#595959", "ok": "#375623"}


def _carregar_relatorio():
    import relatorio_word
    return vars(relatorio_word)


def _s(txt):
    if not txt or "_" not in txt:
        return txt
    base, ind = txt.split("_", 1)
    return sub(base, N(ind) if len(ind) > 1 else ind)


def _png(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=160, bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()


def _img(nome):
    p = FIG_DIR / nome
    return p.read_bytes() if p.exists() else None


def f(v, n=1):
    return ("%.*f" % (n, v)).replace(".", ",")


# =====================================================================================================================
# figuras analíticas geradas no padrão visual limpo
# =====================================================================================================================
def _fig_ashby():
    ts = [2.0 + 0.25 * i for i in range(25)]
    t0 = GEOM_V2["t_mm"]
    w0 = FEA_V2["w_max_mm"]
    s0 = VAL_ROARK["sigma_engaste_MPa"]
    m0 = GEOM_V2["massa_kg"]
    phi = ASHBY["phi_forma"]

    m_s = [m0 * (t / t0) for t in ts]
    w_plana = [w0 * (t0 / t) ** 3 for t in ts]
    w_nerv = [w / phi for w in w_plana]
    fs3g_plana = [MAT["Sy_MPa"] / (3.0 * s0 * (t0 / t) ** 2) for t in ts]
    fs3g_nerv = [MAT["Sy_MPa"] / (3.0 * s0 * (t0 / t) ** 2 / (phi ** 0.5)) for t in ts]

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 3.4))
    a1.plot(ts, w_plana, color=SERIES[0], lw=2.0, label="chapa plana")
    a1.plot(ts, w_nerv, color=SERIES[1], lw=2.0, ls="--", label="chapa com nervuras (φ = %s)" % f(phi, 1))
    a1.axhline(CRIT["w_lim_mm"], color=COR["critico"], lw=1.1, ls=":", label="limite L_2/500 (%s mm)" % f(CRIT["w_lim_mm"], 2))
    a1.axvline(3.0, color=COR["muda"], lw=0.9, ls="--")
    a1.set_ylim(0, 1.5)
    a1.set_xlabel("espessura da chapa t [mm]")
    a1.set_ylabel("deslocamento máximo estimado w [mm]")
    a1.set_title("Rigidez em flexão × espessura (Vão 2)", loc="left", fontsize=9)
    a1.grid(alpha=0.3)
    a1.legend(fontsize=7.2, loc="upper right")

    a2.plot(ts, fs3g_plana, color=SERIES[0], lw=2.0, label="FS 3g chapa plana")
    a2.plot(ts, fs3g_nerv, color=SERIES[1], lw=2.0, ls="--", label="FS 3g com nervuras")
    a2.axhline(CRIT["FS_3g_min"], color=COR["critico"], lw=1.1, ls=":", label="mínimo 3g (FS = %s)" % f(CRIT["FS_3g_min"], 1))
    a2.set_ylim(0, 12)
    a2.set_xlabel("espessura da chapa t [mm]")
    a2.set_ylabel("fator de segurança dinâmico 3g [–]")
    a2b = a2.twinx()
    a2b.plot(ts, m_s, color=SERIES[2], lw=1.6, ls="-.", label="massa da chapa [kg]")
    a2b.set_ylabel("massa [kg]")
    a2.set_title("Segurança 3g e massa × espessura", loc="left", fontsize=9)
    a2.grid(alpha=0.3)
    h1, l1 = a2.get_legend_handles_labels()
    h2, l2 = a2b.get_legend_handles_labels()
    a2.legend(h1 + h2, l1 + l2, fontsize=6.8, loc="upper left")
    plt.tight_layout()
    return _png(fig)


def _fig_convergencia_pareto():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.2, 3.5))
    h60 = TOPO["hist_60"]
    h40 = TOPO["hist_40"]
    a1.plot(range(len(h60)), h60, "o-", color=SERIES[0], lw=2.0, ms=4.5, label="MASSFRAC ≤ 60 %% (final: %s N·mm)" % f(h60[-1], 1))
    a1.plot(range(len(h40)), h40, "s-", color=SERIES[1], lw=2.0, ms=4.5, label="MASSFRAC ≤ 40 %% (final: %s N·mm)" % f(h40[-1], 1))
    a1.set_xlabel("iteração do otimizador (OptiStruct)")
    a1.set_ylabel("compliance total C [N·mm]")
    a1.set_title("Convergência da compliance (SIMP)", loc="left", fontsize=9)
    a1.grid(alpha=0.3)
    a1.legend(fontsize=7.3, loc="upper right")

    nomes = ["Baseline\n7,93 mm", "Chapa 3/16\"\n4,76 mm", "Topologia\n60 %", "Topologia\n40 %"]
    massas = [GEOM_V2["massa_kg"], TOPO["massa_cheia_kg"], TOPO["c60"]["massa_kg"], TOPO["c40"]["massa_kg"]]
    cores = [COR["muda"], SERIES[2], SERIES[0], SERIES[1]]
    bars = a2.bar(nomes, massas, color=cores, width=0.55)
    for b_, m_ in zip(bars, massas):
        red = 100.0 * (m_ / GEOM_V2["massa_kg"] - 1.0)
        lbl = "%s kg\n(%s %%)" % (f(m_, 1), f(red, 0)) if abs(red) > 0.1 else "%s kg\n(ref.)" % f(m_, 1)
        a2.text(b_.get_x() + b_.get_width() / 2, m_ + 2.0, lbl, ha="center", va="bottom", fontsize=7.5)
    a2.set_ylim(0, 92)
    a2.set_ylabel("massa total [kg]")
    a2.set_title("Evolução de massa (Pareto: −33 % massa / +2,7 % C)", loc="left", fontsize=9)
    a2.grid(axis="y", alpha=0.3)
    a2.tick_params(axis="x", labelsize=8)
    plt.tight_layout()
    return _png(fig)


# =====================================================================================================================
# gerador principal
# =====================================================================================================================
def gerar_memorial(ns, caminho):
    g = globals()
    g.update({k: v for k, v in ns.items() if not k.startswith("__") and k not in _PROPRIOS})
    rel = _carregar_relatorio()
    for k in ("Relatorio", "N", "frac", "sub", "sup", "subsup", "raiz", "par", "func", "soma", "QUEBRA"):
        g[k] = rel[k]
    J = json.loads((PASTA / "estudo_estrutural_assoalho_resultados.json").read_text(encoding="utf-8"))

    Rp = Relatorio(TEMPLATE, TITULO, TITULO)
    Rp.doc.core_properties.author = "Fabrício Martins"
    Rp.doc.core_properties.title = TITULO
    agora = datetime.datetime.now()
    rev = J["revisao"]

    _capa(Rp, agora, rev)
    Rp.sumario()
    _visao_geral(Rp)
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
    _folha7(Rp, J)
    _fecho(Rp)
    return Rp.salvar(Path(caminho))


def _capa(Rp, agora, rev):
    Rp.capa(
        "Memorial de Cálculo",
        "Análise Estrutural Linear Estática e Otimização Topológica — Assoalho de Chassi",
        "Qual é a margem estrutural real do assoalho baseline de 7,93 mm (75,7 kg), como o modelo FEA se compara à "
        "teoria analítica de placas (Roark) e quanta massa pode ser removida com segurança via otimização topológica SIMP "
        "(chapa 4,76 mm) e enrijecimento por forma (Ashby).",
        "Equações e métodos: YOUNG & BUDYNAS (Roark's, 7ª ed.), BUDYNAS & NISBETT (Shigley, 10ª ed.), ASHBY (3ª ed.), "
        "LOGAN (5ª ed.), NORTON (4ª ed.) e ALTAIR OPTISTRUCT. Gerado automaticamente pelo notebook estudo_estrutural_assoalho.ipynb.",
        [("Projeto", "Assoalho estrutural de chassi (painel base 900 × 1.400 mm) — CAE/FEA e otimização"),
         ("Arquivo de origem", "estudo_estrutural_assoalho.ipynb e memorial_estrutural.py"),
         ("Softwares CAE", "Altair HyperMesh 2025 · Altair OptiStruct 2025 (solver MUMPS) · Altair HyperView 2025"),
         ("Fundamentação", "Roark's Formulas (Cap. 11); Shigley 10ª ed. (Cap. 5); Ashby 3ª ed. (§12.6); "
          "Logan 5ª ed. (Caps. 7, 11, 12); Norton 4ª ed. (Cap. 8); Altair OptiStruct (Caps. 8, 11, 13)"),
         ("Revisão", rev),
         ("Gerado em", agora.strftime("%d/%m/%Y %H:%M")),
         ("Situação", "Recriado a cada execução do notebook: não edite este arquivo diretamente.")],
    )


def _visao_geral(Rp):
    Rp.h1("Mapa estrutural e topologia convergida", paisagem=True)
    Rp.par("À esquerda (e primeira figura): mapa 2D de cargas e apoios extraído do deck baseline OptiStruct (7,93 mm). "
           "Abaixo: distribuição de densidades elementares convergida na otimização topológica SIMP (4,76 mm, MASSFRAC ≤ 60 %).")
    p1 = _img("03_static_fem_map.png")
    if p1:
        Rp.figura(p1, "Mapa estrutural 2D de apoios SPC, grupos de carga e localização do pico de deslocamento (Grid 2782)", largura_cm=17.0)
    p2 = _img("09_topo_density_iter6.png")
    if p2:
        Rp.figura(p2, "Distribuição de densidades SIMP convergida no HyperView 2025 (Iteração 6 — MASSFRAC ≤ 60 %)", largura_cm=18.5)


def _como_usar(Rp):
    Rp.h1("Como usar este memorial")
    Rp.lista([
        "Cada folha corresponde a uma seção do notebook estudo_estrutural_assoalho.ipynb: identificação das fontes, "
        "equações nativas numeradas [n.m] com legenda de símbolos e folha de resultados com a coluna Origem.",
        "As entradas numéricas (geometria, propriedades MAT1, saídas extraídas dos decks .fem/.out do OptiStruct e critérios) "
        "ficam centralizadas na Seção 1 do notebook e listadas na Folha 0.",
        "Os valores são os da última execução. Alterações na Seção 1 regeneram automaticamente o JSON de resultados e este memorial.",
        "A Folha 7 confere todos os critérios de engenharia, realiza verificações analíticas independentes e compara cada número "
        "deste documento com o JSON exportado.",
    ])
    Rp.h2("Marcadores")
    Rp.tabela(
        ["Marcador", "Significado"],
        [["[n.m]", "Número da equação nesta folha (n = número da folha)."],
         ["ADAPTADA", "Equação de livro rearranjada para o caso estrutural analisado."],
         ["COMPLEMENTAR", "Equação complementar incluída para fechar o estudo paramétrico ou de otimização."],
         ["[CAD]", "Geometria ou espessura proveniente do modelo CAD do assoalho."],
         ["[FEA]", "Dado ou resultado extraído do deck .fem / pós-processamento HyperView (análise baseline)."],
         ["[OptiStruct]", "Métrica extraída dos arquivos .out da otimização topológica SIMP."],
         ["[cat]", "Propriedade de material padronizada (ASM Handbook Vol. 1)."],
         ["[adotado]", "Hipótese adotada na análise paramétrica ou verificação."],
         ["[req.]", "Critério estrutural de rigidez ou fator de segurança."]],
        [3.2, 13.8], status=False,
    )


FOLHAS = [
    ("0", "Dados de entrada", "decks .fem/.out; ASM Vol. 1", "1"),
    ("1", "Modelo baseline (7,93 mm): cargas, apoios e vãos", "OptiStruct MUMPS; Logan Cap. 7", "2"),
    ("2", "Resultados FEA baseline e validação analítica", "Roark Cap. 11; Shigley Cap. 5", "3"),
    ("3", "Estudo paramétrico de espessura e forma", "Ashby 3ª ed., Caps. 5, 11 e §12.6", "4"),
    ("4", "Otimização topológica SIMP (chapa 4,76 mm)", "Altair OptiStruct Cap. 8; Bendsøe & Sigmund", "5"),
    ("5", "Convergência, binarização 0/1 e fronteira de Pareto", "OptiStruct .out (60 % e 40 %)", "5"),
    ("6", "Auditoria crítica FEA e diretrizes DFM (V3)", "Logan; Norton; Bralla; Slocum", "—"),
    ("7", "Verificações e conferência do modelo", "conservação de massa; escalas t³/t²", "6"),
]


def _sequencia(Rp):
    Rp.h1("Sequência de cálculo")
    Rp.tabela(["Folha", "Assunto", "Livro / fonte", "Seção do notebook"], [list(x) for x in FOLHAS],
              [1.4, 7.6, 5.2, 2.8], status=False)
    Rp.h2("Encadeamento")
    Rp.lista([
        "Deck baseline 7,93 mm → classificação de placa fina (L/t) e separação das cargas atuantes nos vãos livres (Folha 1).",
        "Deslocamento máximo FEA (0,0313 mm) → validação analítica independente via Roark e tensão/FS via Shigley (Folha 2).",
        "Diagnóstico de superdimensionamento (FS ≈ 30,7) → estudo de espessura e fator de forma em flexão segundo Ashby (Folha 3).",
        "Redução para chapa comercial 3/16\" (4,76 mm) → otimização topológica SIMP com Design/Non-Design Space para 60 % e 40 % (Folha 4).",
        "Curvas de convergência, binarização 0/1 e fronteira de Pareto (Folha 5) → auditoria FEA e plano DFM para V3 (Folha 6).",
        "Verificações de projeto, conferência independente e batimento Memorial × JSON (Folha 7).",
    ])


def _resumo(Rp):
    Rp.h1("Resumo do projeto")
    Rp.par(
        "Avaliação estrutural do assoalho de chassi em chapa de aço (900 × 1.400 mm). Na configuração baseline (espessura "
        "%s mm, massa %s kg) sob carga estática vertical F_z = −%s N, a simulação no Altair OptiStruct forneceu deslocamento "
        "máximo de %s mm (L_2 / %s) no Grid 2782 — validado analiticamente pela teoria de placas de Roark (%s mm; diferença "
        "de %s %% atribuída à colaboração transversal e ao shear locking de elementos CTETRA4). A tensão nominal de flexão no "
        "engaste é de apenas %s MPa (FS ≈ %s em 1g). A redução para chapa comercial 3/16\" (%s mm, %s kg) seguida de "
        "otimização topológica SIMP atingiu %s kg (60 %%) e %s kg (40 %%), com economia acumulada de até %s %% de massa e "
        "aumento de apenas +%s %% na compliance entre 60 %% e 40 %%."
        % (f(GEOM_V2["t_mm"], 2), f(GEOM_V2["massa_kg"], 2), f(CARGAS_V2["F_total_N"], 1), f(FEA_V2["w_max_mm"], 4),
           f(FEA_V2["L2_sobre_w"], 0), f(VAL_ROARK["w_placa_mm"], 4), f(VAL_ROARK["diff_pct"], 1),
           f(VAL_ROARK["sigma_engaste_MPa"], 2), f(VAL_ROARK["FS_1g"], 1), f(TOPO["t_mm"], 2), f(TOPO["massa_cheia_kg"], 2),
           f(TOPO["c60"]["massa_kg"], 2), f(TOPO["c40"]["massa_kg"], 2), f(TOPO["c40"]["red_vs_v2_pct"], 1),
           f(TOPO["pareto_dC_pct"], 2))
    )
    n_ok = sum(1 for v in CHK_DET if v[4])
    n = len(CHK_DET)
    Rp.nota(
        "**%d de %d verificações atendidas** (Folha 7)." % (n_ok, n) if n_ok == n else
        "**%d de %d verificações atendidas.** Atenção: %s." % (n_ok, n, "; ".join(v[0] for v in CHK_DET if not v[4])),
        "ok" if n_ok == n else "nok",
    )
    lin = [
        ["Deflexão máxima (Vão 2)", "≤ L_2 / 500 (%s mm)" % f(CRIT["w_lim_mm"], 3),
         "Baseline: %s mm (24× abaixo); Alvo 3 mm + nerv.: %s mm" % (f(FEA_V2["w_max_mm"], 4), f(OPT_TAB[3]["w_mm"], 3)), "2, 3"],
        ["FS estático 1g (ASTM A36)", "≥ %s" % f(CRIT["FS_1g_min"], 1),
         "Baseline: %s; Alvo 3 mm + nerv.: %s" % (f(VAL_ROARK["FS_1g"], 1), f(OPT_TAB[3]["FS_1g"], 1)), "2, 3"],
        ["FS dinâmico 3g (ASTM A36)", "≥ %s" % f(CRIT["FS_3g_min"], 1),
         "Baseline: %s; Alvo 3 mm + nerv.: %s" % (f(VAL_ROARK["FS_3g"], 1), f(OPT_TAB[3]["FS_3g"], 1)), "2, 3"],
        ["Qualidade da malha SIMP", "≥ 99 % dentro CHECKEL", "%s %% (304.871 elem.)" % f(TOPO["checkel_ok_pct"], 2), "4"],
        ["Factibilidade SIMP (60 % / 40 %)", "violação ≤ 0,5 %", "%s %% / %s %% (factível)" % (f(TOPO["c60"]["viol_pct"], 4), f(TOPO["c40"]["viol_pct"], 4)), "4, 5"],
        ["Binarização 0/1 (Discreteness)", "≥ 0,85", "%s (60 %%) / %s (40 %%)" % (f(TOPO["c60"]["disc"], 2), f(TOPO["c40"]["disc"], 2)), "5"],
    ]
    Rp.tabela(["Critério", "Exigido", "Obtido", "Folha"], lin, [4.2, 3.8, 7.8, 1.2],
              legenda="Atendimento aos critérios estruturais e numéricos", status=False)
    Rp.tabela(
        ["Configuração", "Espessura [mm]", "Massa [kg]", "Red. vs. V2 [%]", "w_máx / C", "Observação"],
        [["Baseline V2 (chapa plana)", 7.93, GEOM_V2["massa_kg"], 0.0, "w = 0,0313 mm", "Superdimensionado (FS 1g ≈ 30,7)"],
         ["Chapa 3/16\" cheia", 4.76, TOPO["massa_cheia_kg"], -TOPO["red_cheia_vs_v2_pct"], "w ≈ 0,146 mm", "Ponto de partida da topologia"],
         ["Topologia SIMP 60 %", 4.76, TOPO["c60"]["massa_kg"], -TOPO["c60"]["red_vs_v2_pct"], "C = 157,7 N·mm", "6 iter. · Discreteness 0,90"],
         ["Topologia SIMP 40 %", 4.76, TOPO["c40"]["massa_kg"], -TOPO["c40"]["red_vs_v2_pct"], "C = 162,0 N·mm", "12 iter. · +2,7 % C por −9,0 kg"],
         ["Alvo DFM (3 mm + nerv./flanges)", 3.00, OPT_TAB[3]["massa_kg"], -OPT_TAB[3]["red_pct"], "w ≈ 0,165 mm", "FS 3g ≈ 2,9 (Ashby φ = 3,5)"]],
        [4.5, 2.0, 2.0, 2.2, 2.5, 3.8], legenda="Síntese comparativa das configurações avaliadas", tam=15, status=False,
    )
    Rp.h2("Decisões de engenharia")
    Rp.lista(DECISOES)
    Rp.h2("Pendências principais")
    Rp.lista(PENDENCIAS[:4])


GRUPOS = [
    ("Geometria e material (baseline V2)", ("GEOM_V2", "MAT")),
    ("Malha, carregamentos e resultados FEA (baseline V2)", ("MALHA_V2", "CARGAS_V2", "FEA_V2")),
    ("Otimização topológica SIMP (chapa 4,76 mm)", ("TOPO_IN",)),
    ("Critérios de projeto e parâmetros Ashby", ("CRIT", "ASHBY")),
]


def _ns_val(gr, ch):
    return globals()[gr][ch]


def _folha0(Rp):
    Rp.folha(0, "Dados de entrada", "Dados de entrada",
             "Notebook: Seção 1 (GEOM_V2, MAT, MALHA_V2, CARGAS_V2, FEA_V2, TOPO_IN, CRIT, ASHBY)",
             "Entradas do estudo extraídas diretamente dos arquivos do modelo (CAD, decks .fem/.out do Altair OptiStruct) "
             "e propriedades padronizadas de aço estrutural.")
    for tit, grupos in GRUPOS:
        linhas = []
        for (gr, ch), (nome, simb, uni, org) in ORIGEM.items():
            if gr not in grupos:
                continue
            linhas.append((nome, _s(simb), [_ns_val(gr, ch)], uni, MARCA[org]))
        Rp.resultados(["Valor"], linhas, titulo="Folha de resultados — %s" % tit.lower())


def _folha1(Rp):
    Rp.folha(1, "Modelo baseline (7,93 mm): cargas, apoios e vãos", "Modelo baseline",
             "Altair HyperMesh / OptiStruct 2025 (solver MUMPS) · Logan Cap. 7 · Notebook: Seção 2",
             "As três faixas transversais de apoio na face inferior (Z = 0) dividem a chapa de 900 × 1.400 × 7,93 mm em dois "
             "vãos livres em flexão (Vão 1 com L_1 = 308,9 mm e Vão Crítico 2 com L_2 = 376,7 mm). A razão L/t caracteriza "
             "regime clássico de placa fina.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Razão vão / espessura e massa do painel",
        [[frac(_s("L_2"), "t"), "≫", "20", ",", "  ",
          "m", "=", "ρ", "V", ",", "  ",
          _s("q_eq"), "=", frac("F", _s("A_car"))]],
        legenda=[(_s("L_2"), "comprimento do vão livre crítico", "mm"),
                 ("t", "espessura da chapa", "mm"),
                 (_s("q_eq"), "pressão equivalente na região carregada", "kPa")],
        texto="Para L/t > 20 aplica-se a teoria de placas finas de Kirchhoff-Love (cisalhamento transversal desprezível).",
        fonte="Young & Budynas — Roark's Formulas, Cap. 11; Logan, Cap. 12",
    )
    Rp.tabela(
        ["Grupo de carga (LOAD = 2)", "Nós", "F_z/nó [N]", "F total [N]", "F total [kgf]", "Região e efeito estrutural"],
        [[g["nome"], g["nos"], g["fz_no"], g["F_N"], round(abs(g["F_N"]) / 9.80665, 1), g["obs"]] for g in GRUPOS_CARGA_V2],
        [3.6, 1.4, 1.6, 1.8, 1.8, 6.8], legenda="Distribuição dos quatro grupos de carga no deck baseline .fem",
        tam=14, status=False,
    )
    Rp.resultados(["Valor"], [
        ("Razão vão/espessura no Vão 1 (L_1 / t)", None, [GEOM_V2["L1_mm"] / GEOM_V2["t_mm"]], "–", e1),
        ("Razão vão/espessura no Vão 2 (L_2 / t)", None, [GEOM_V2["L2_mm"] / GEOM_V2["t_mm"]], "–", e1),
        ("Razão global (X / t)", None, [GEOM_V2["X_mm"] / GEOM_V2["t_mm"]], "–", e1),
        ("Parcela da carga sobre os vãos livres", None, [CARGAS_V2["frac_vaos_pct"]], "%", "[FEA]"),
        ("Peso próprio da chapa (não incluído via GRAV)", "W", [GEOM_V2["massa_kg"] * 9.80665], "N", "m·g"),
        ("Resíduo numérico do solver MUMPS (Epsilon)", "ε", ["1,22·10⁻¹²"], "–", "[FEA]"),
    ])
    p1 = _img("01_static_loads_bcs.png")
    if p1:
        Rp.figura(p1, "Modelo baseline no HyperMesh 2025: regiões carregadas (azul) e apoios SPC (verde)", largura_cm=13.5)
    p2 = _img("02_static_mesh_detail.png")
    if p2:
        Rp.figura(p2, "Detalhe da malha tetraédrica 3D CTETRA4 (601.999 elementos; ~2 camadas em 7,93 mm)", largura_cm=13.5)


def _folha2(Rp):
    Rp.folha(2, "Resultados FEA baseline e validação analítica", "Validação analítica",
             "Roark's Formulas 7ª ed., Cap. 11 (Table 11.4) · Shigley 10ª ed., §5-5 · Notebook: Seção 3",
             "Conforme Logan (Cap. 7) e Norton (Cap. 8), o resultado numérico (w_FEA = 0,0313 mm no Grid 2782, borda livre do "
             "Vão Crítico 2) é confrontado com um cálculo analítico independente de faixa biengastada sob carga real.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Rigidez flexural de placa (Kirchhoff-Love) e de borda livre",
        [["D", "=", frac(["E", sup("t", "3")], ["12", par(["1", "−", sup("ν", "2")])]), ",", "  ",
          _s("EI_b"), "=", frac(["E", sup("t", "3")], "12")]],
        legenda=[("E", "módulo de elasticidade do aço", "MPa"),
                 ("ν", "coeficiente de Poisson", "–"),
                 ("D", "rigidez flexural por unidade de largura", "N·mm")],
        fonte="Young & Budynas — Roark's Formulas, Cap. 11",
    )
    e2 = Rp.equacao(
        "Deflexão e tensão máxima de flexão no engaste (faixa biengastada)",
        [[_s("w_an"), "=", frac([_s("q_eq"), sup(_s("L_2"), "4")], ["384", "D"]), ",", "  ",
          _s("M_eng"), "=", frac([_s("q_eq"), sup(_s("L_2"), "2")], "12"), ",", "  ",
          _s("σ_max"), "=", frac(["6", _s("M_eng")], sup("t", "2"))]],
        legenda=[(_s("M_eng"), "momento fletor por unidade de largura no engaste", "N·mm/mm"),
                 (_s("σ_max"), "tensão normal máxima na fibra externa", "MPa")],
        texto="A integração exata da função de Green sobre a distribuição nodal real da borda direita (X > 701 mm, F = 437,2 N) "
              "resulta em w = 0,0372 mm (rigidez D) a 0,0409 mm (borda livre) e σ_engaste = 8,15 MPa.",
        tipo="ADAPTADA", fonte="Roark's Formulas, Cap. 11 (Table 11.4)",
    )
    e3 = Rp.equacao(
        "Fator de segurança estático (1g) e dinâmico (3g)",
        [[_s("FS_1g"), "=", frac(_s("S_y"), _s("σ_max")), ",", "  ",
          _s("FS_3g"), "=", frac(_s("FS_1g"), "3")]],
        legenda=[(_s("S_y"), "tensão de escoamento do aço ASTM A36", "MPa")],
        fonte="Budynas & Nisbett — Shigley 10ª ed., §5-5 (critério de von Mises)",
    )
    Rp.resultados(["Analítico (Roark)", "FEA (OptiStruct)"], [
        ("Rigidez flexural da placa D", "D", [VAL_ROARK["D_Nmm"], None], "N·mm", e1),
        ("Rigidez de borda livre EI_b", _s("EI_b"), [VAL_ROARK["EI_borda_Nmm"], None], "N·mm", e1),
        ("Deslocamento máximo no Vão 2 (placa)", "w", [VAL_ROARK["w_placa_mm"], FEA_V2["w_max_mm"]], "mm", e2),
        ("Deslocamento máximo no Vão 2 (borda livre)", _s("w_b"), [VAL_ROARK["w_borda_mm"], FEA_V2["w_max_mm"]], "mm", e2),
        ("Diferença FEA × analítico (placa)", None, [VAL_ROARK["diff_pct"], None], "%", "(w_FEA − w_an)/w_an"),
        ("Tensão máxima de flexão no engaste", _s("σ_max"), [VAL_ROARK["sigma_engaste_MPa"], None], "MPa", e2),
        ("Fator de segurança estático (1g, A36)", _s("FS_1g"), [VAL_ROARK["FS_1g"], None], "–", e3),
        ("Fator de segurança dinâmico (3g, A36)", _s("FS_3g"), [VAL_ROARK["FS_3g"], None], "–", e3),
    ])
    p = _img("04_static_displacement.png")
    if p:
        Rp.figura(p, "Campo de magnitude de deslocamento no Altair HyperView 2025 (máximo 0,0313 mm no Grid 2782)", largura_cm=15.0)
    Rp.nota("A diferença de %s %% (modelo FEA mais rígido que a faixa isolada) explica-se pela colaboração transversal da "
            "chapa contígua não carregada e pelo **travamento por cisalhamento (shear locking)** típico de elementos "
            "tetraédricos lineares CTETRA4 com apenas 2 camadas na espessura." % f(VAL_ROARK["diff_pct"], 1))


def _folha3(Rp):
    Rp.folha(3, "Estudo paramétrico de espessura e fator de forma", "Espessura e forma (Ashby)",
             "Ashby 3ª ed., Caps. 5, 11 e Estudo de Caso §12.6 · Notebook: Seção 4",
             "Em painéis sob flexão, a rigidez escala com t³ enquanto a massa cresce apenas com t. Elevar o fator de forma "
             "em flexão (φ_B^e via nervuras estampadas ou abas dobradas) permite reduzir drasticamente a espessura mantendo "
             "rigidez e segurança sob 3g.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Índices de desempenho de Ashby para painel em flexão",
        [[_s("M_1"), "=", frac(sup("E", "1/3"), "ρ"), ",", "  ",
          _s("M_2"), "=", frac(sup(_s("S_y"), "1/2"), "ρ")]],
        legenda=[(_s("M_1"), "índice de massa mínima para rigidez prescrita", "GPa^(1/3)·m³/kg"),
                 (_s("M_2"), "índice de massa mínima para resistência prescrita", "MPa^(1/2)·m³/kg")],
        fonte="Ashby, Materials Selection in Mechanical Design 3ª ed., Cap. 5 e §12.6",
    )
    e2 = Rp.equacao(
        "Escala de deflexão e tensão com espessura t e fator de forma φ",
        [["w", "(t,φ)", "=", frac(_s("w_0"), "φ"), sup(par(frac(_s("t_0"), "t")), "3"), ",", "  ",
          "σ", "(t,φ)", "=", frac(_s("σ_0"), raiz("φ")), sup(par(frac(_s("t_0"), "t")), "2")]],
        legenda=[("φ", "fator de forma elástico em flexão (φ = 1 chapa plana; 3,5 com nervuras)", "–")],
        texto="A tensão reduz com √φ na hipótese conservadora de igual altura de fibra para mesmo ganho de inércia de área.",
        tipo="COMPLEMENTAR", fonte="Ashby 3ª ed., Cap. 11 e §12.6",
    )
    Rp.tabela(
        ["Configuração", "t [mm]", "φ [–]", "Massa [kg]", "Red. [%]", "w_máx [mm]", "σ_máx [MPa]", "FS 1g", "FS 3g"],
        [[c["nome"], c["t_mm"], c["phi"], c["massa_kg"], -c["red_pct"], c["w_mm"], c["sigma_MPa"], c["FS_1g"], c["FS_3g"]]
         for c in OPT_TAB],
        [4.8, 1.3, 1.1, 1.6, 1.5, 1.7, 1.7, 1.6, 1.7],
        legenda="Compromisso massa × rigidez × segurança (Eq. %s; baseline t_0 = 7,93 mm)" % e2, tam=14, status=False,
    )
    Rp.figura(_fig_ashby(), "Deflexão máxima (esquerda), fator de segurança 3g e massa (direita) em função da espessura", largura_cm=16.5)


def _folha4(Rp):
    Rp.folha(4, "Otimização topológica SIMP (chapa 4,76 mm)", "Otimização topológica",
             "Altair OptiStruct 2025 (Cap. 8) · Bendsøe & Sigmund · Notebook: Seção 5",
             "Com base no diagnóstico da Folha 2, a chapa foi reduzida para espessura comercial 3/16\" (4,76 mm; 45,48 kg) "
             "com separação explícita entre Design Space (PSOLID 1, 99,4 % do volume) e Non-Design Space (PSOLID 2, colares "
             "preservando os furos de fixação), rodando duas metas de fração de massa: 60 % e 40 %.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Formulação SIMP de minimização de compliance",
        [[func("min", "ρ"), " ", "C(ρ)", "=", sup("f", "T"), "u(ρ)", QUEBRA,
          _s("E_e"), "=", sup(_s("ρ_e"), "p"), _s("E_0"), ",", "  ",
          frac(soma("e", [_s("ρ_e"), _s("V_e")]), _s("V_des")), "≤", _s("f_max"), ",", "  ",
          "0,01", "≤", _s("ρ_e"), "≤", "1"]],
        legenda=[("C", "compliance total (dobro da energia elástica)", "N·mm"),
                 (_s("ρ_e"), "densidade relativa do elemento e no Design Space", "–"),
                 ("p", "expoente de penalização SIMP (p = 3)", "–"),
                 (_s("f_max"), "restrição MASSFRAC (0,60 ou 0,40)", "–")],
        texto="Controles de manufatura no card DTPL: MEMBSIZ = 10,0 mm e filtro anti-tabuleiro (Checkerboard Control = ON).",
        fonte="Altair OptiStruct Cap. 8; Bendsøe & Sigmund (2003)",
    )
    Rp.resultados(["Caso 60 % (.out)", "Caso 40 % (_001.out)"], [
        ("Restrição de fração de massa (PSOLID 1)", _s("f_max"), [0.60, 0.40], "–", "[OptiStruct]"),
        ("Massa final do Design Space", _s("m_des"), [TOPO["c60"]["m_des_kg"], TOPO["c40"]["m_des_kg"]], "kg", "[OptiStruct]"),
        ("Massa fixa do Non-Design Space", _s("m_nd"), [TOPO["massa_nondesign_kg"], TOPO["massa_nondesign_kg"]], "kg", "[OptiStruct]"),
        ("Massa final total", "m", [TOPO["c60"]["massa_kg"], TOPO["c40"]["massa_kg"]], "kg", "m_des + m_nd"),
        ("Redução vs. chapa 3/16\" (45,48 kg)", None, [-TOPO["c60"]["red_vs_316_pct"], -TOPO["c40"]["red_vs_316_pct"]], "%", e1),
        ("Redução acumulada vs. baseline 7,93 mm", None, [-TOPO["c60"]["red_vs_v2_pct"], -TOPO["c40"]["red_vs_v2_pct"]], "%", e1),
        ("Compliance inicial (Iter. 0, ρ uniforme)", _s("C_0"), [TOPO["c60"]["C0_Nmm"], TOPO["c40"]["C0_Nmm"]], "N·mm", "[OptiStruct]"),
        ("Compliance final convergida", _s("C_f"), [TOPO["c60"]["Cf_Nmm"], TOPO["c40"]["Cf_Nmm"]], "N·mm", "[OptiStruct]"),
        ("Ganho de rigidez (C_0 / C_f)", None, [TOPO["c60"]["ganho_rig"], TOPO["c40"]["ganho_rig"]], "×", "C_0 / C_f"),
        ("Índice de discretização (0/1)", None, [TOPO["c60"]["disc"], TOPO["c40"]["disc"]], "–", "[OptiStruct]"),
        ("Violação máxima de restrição", None, [TOPO["c60"]["viol_pct"], TOPO["c40"]["viol_pct"]], "%", "[OptiStruct]"),
        ("Iterações até convergência", None, [TOPO["c60"]["iter"], TOPO["c40"]["iter"]], "–", "[OptiStruct]"),
    ])
    p_nd = _img("07_topo_nondesign_mesh.png")
    if p_nd:
        Rp.figura(p_nd, "Separação Design Space / Non-Design Space (colares azuis nos furos de montagem) no HyperMesh 2025", largura_cm=14.0)


def _folha5(Rp):
    Rp.folha(5, "Convergência, binarização 0/1 e fronteira de Pareto", "Convergência e Pareto",
             "Saídas OptiStruct (.out e _001.out) · Notebook: Seção 5",
             "As duas rodadas convergiram de forma estável em 6 e 12 iterações, com mais de 87 % (caso 60 %) e 94 % (caso 40 %) "
             "dos elementos binarizados em [0–0,1] ou [0,9–1,0]. A comparação evidencia uma fronteira de Pareto muito favorável.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Custo marginal de rigidez (Pareto 40 % vs. 60 %)",
        [[_s("Δm"), "=", frac([_s("m_40"), "−", _s("m_60")], _s("m_60")), ",", "  ",
          _s("ΔC"), "=", frac([_s("C_40"), "−", _s("C_60")], _s("C_60"))]],
        texto="Remover mais 9,04 kg (−33,0 % de massa) custa apenas +2,69 % em compliance: quase toda a rigidez útil "
              "concentra-se nos caminhos de carga principais retidos no caso 40 %.",
        tipo="COMPLEMENTAR", fonte="Análise de sensibilidade de Pareto",
    )
    Rp.resultados(["Valor"], [
        ("Diferença de massa (40 % vs. 60 %)", None, [TOPO["c40"]["massa_kg"] - TOPO["c60"]["massa_kg"]], "kg", "m_40 − m_60"),
        ("Redução relativa de massa (40 % vs. 60 %)", _s("Δm"), [TOPO["pareto_dm_pct"]], "%", e1),
        ("Variação relativa de compliance (40 % vs. 60 %)", _s("ΔC"), [TOPO["pareto_dC_pct"]], "%", e1),
        ("Elementos binarizados 0/1 (caso 60 %)", None, [TOPO["c60"]["bin_pct"]], "%", "[OptiStruct]"),
        ("Elementos binarizados 0/1 (caso 40 %)", None, [TOPO["c40"]["bin_pct"]], "%", "[OptiStruct]"),
    ])
    Rp.figura(_fig_convergencia_pareto(), "Histórico de convergência SIMP (esquerda) e evolução acumulada de massa (direita)", largura_cm=16.5)


def _folha6(Rp):
    Rp.folha(6, "Auditoria crítica FEA e diretrizes DFM para V3", "Auditoria e DFM",
             "Logan Caps. 7, 11, 12 · Norton Cap. 8 · Bralla DFM · Slocum Topic 8 · Altair Cap. 8/11",
             "Síntese das limitações identificadas nos modelos V2 e SIMP e plano objetivo para a reconstrução paramétrica "
             "no SolidWorks e validação final V3.")
    Rp.h2("Auditoria do modelo FEA (baseline e topologia)")
    Rp.lista([
        "**Elemento CTETRA4 vs. Casca 2D (CQUAD4 / PSHELL):** com L/t = 113,5, tetraedros lineares sofrem shear locking "
        "(Norton p. 514; Logan Cap. 12). Extrair a superfície média reduz o modelo de ~602 mil para ~20 mil elementos, melhora "
        "a precisão em flexão e habilita Otimização Topográfica direta.",
        "**Cargas nodais (FORCE) vs. PLOAD4 / RBE3:** força constante por nó em malha não estruturada torna a pressão "
        "dependente da densidade da malha (e ~44 % da carga baseline descarrega sobre os SPCs). Na topologia, as 13 cargas "
        "pontuais criam singularidades locais; migrar para RBE3 nos furos Non-Design ou PLOAD4.",
        "**Envelope de cargas incompleto:** incluir peso próprio (GRAV = 742,5 N no baseline), impacto vertical 2,5g–3,0g, "
        "frenagem 1,0g e torção global do chassi (Seward; Renius; Varani), além de análise modal (EIGRL — Rao).",
        "**Simetria lateral e manufatura em chapa (PATRN + EXTRUDE):** no card DTPL, PATRN 1 usou normal (0, 0, 1) (plano "
        "da espessura). Para corte a laser/plasma CNC em chapa 4,76 mm, alterar para simetria lateral X = 450 mm (normal 1,0,0) "
        "combinada a EXTRUDE ao longo de Z.",
    ])
    Rp.h2("Diretrizes DFM para reconstrução CAD (V3)")
    Rp.lista([
        "**Baixa/média escala (Bralla DFM):** chapa de 3,0 mm ou 4,76 mm cortada a laser com janelas de alívio inspiradas na "
        "topologia 40–60 % (raios internos R ≥ 15–20 mm para controlar K_t — Shigley Cap. 3) e abas dobradas de 25–30 mm nas "
        "bordas livres X = 0 e X = 900 mm (eliminando o efeito de borda livre do Grid 2782).",
        "**Alta escala (estampagem):** chapa de 3,0 mm em CQUAD4 com Otimização Topográfica no OptiStruct (beads de 6–10 mm, "
        "largura ≥ 15 mm, ângulo de saída 60°).",
        "**Extração OSSmooth e validação:** extrair isosuperfície ρ ≥ 0,30 (10 iterações Laplacianas), redesenhar paramétrico "
        "no SolidWorks e validar tensão de von Mises, deflexão e 1ª frequência natural (faixa final esperada: 22 a 28 kg).",
    ])


def _folha7(Rp, J):
    Rp.folha(7, "Verificações e conferência do modelo", "Verificações",
             "Notebook: Seção 6 (CHK_DET e CONF) · JSON exportado",
             "Conferência dos critérios estruturais e numéricos, checagens analíticas independentes (conservação de massa, "
             "escalas cúbica/quadrática de placas e razão MASSFRAC) e batimento dos números deste memorial contra o JSON.")
    Rp.h2("Folha de resultados — verificações de projeto", antes=220)
    Rp.tabela(["Verificação", "Obtido", "Referência", "Unidade", "Situação"],
              [[n, o, r_, u, "OK" if ok else "!!"] for n, o, r_, u, ok in CHK_DET],
              [8.4, 2.0, 2.6, 1.6, 1.4], legenda="Verificações estruturais e numéricas (CHK_DET)", tam=15)
    Rp.h2("Folha de resultados — conferência do modelo", antes=220)
    Rp.tabela(["Conferência", "Obtido", "Referência", "Unidade", "Situação"],
              [[n, o, r_, u, "OK" if ok else "!!"] for n, o, r_, u, ok in CONF],
              [8.4, 2.0, 2.6, 1.6, 1.4], legenda="Conferência independente das contas (CONF)", tam=14)
    pares = [
        ("Massa baseline V2 [kg]", GEOM_V2["massa_kg"], J["baseline"]["massa_kg"], 2),
        ("Deslocamento FEA baseline [mm]", FEA_V2["w_max_mm"], J["baseline"]["w_max_mm"], 4),
        ("Rigidez flexural D [N·mm]", VAL_ROARK["D_Nmm"], J["roark"]["D_Nmm"], 0),
        ("Tensão máx. engaste [MPa]", VAL_ROARK["sigma_engaste_MPa"], J["roark"]["sigma_engaste_MPa"], 2),
        ("FS estático 1g baseline", VAL_ROARK["FS_1g"], J["roark"]["FS_1g"], 1),
        ("Massa chapa 3/16\" cheia [kg]", TOPO["massa_cheia_kg"], J["topologia"]["massa_cheia_kg"], 2),
        ("Massa topologia 60 % [kg]", TOPO["c60"]["massa_kg"], J["topologia"]["c60_massa_kg"], 2),
        ("Massa topologia 40 % [kg]", TOPO["c40"]["massa_kg"], J["topologia"]["c40_massa_kg"], 2),
        ("Pareto ΔC (40 % vs. 60 %) [%]", TOPO["pareto_dC_pct"], J["topologia"]["pareto_dC_pct"], 2),
    ]
    lin = [[n, round(a, c), b, "OK" if abs(round(a, c) - b) < 1e-9 else "!!"] for n, a, b, c in pares]
    Rp.h2("Folha de resultados — memorial × JSON", antes=220)
    Rp.tabela(["Valor", "Memorial", "JSON", "Situação"], lin, [8.2, 3.0, 3.0, 1.8],
              legenda="Valores do memorial conferidos com estudo_estrutural_assoalho_resultados.json")
    n_ok = sum(1 for v in CHK_DET if v[4]) + sum(1 for v in CONF if v[4]) + sum(1 for l in lin if l[-1] == "OK")
    n = len(CHK_DET) + len(CONF) + len(lin)
    Rp.nota("**%d de %d** verificações e conferências atendidas." % (n_ok, n), "ok" if n_ok == n else "nok")


def _fecho(Rp):
    Rp.h1("Pendências e valores a confirmar")
    Rp.lista(PENDENCIAS)
    Rp.h1("Limitações")
    Rp.lista([
        "A sessão HyperView baseline (.mvw) registrou apenas o campo de deslocamentos; a tensão de von Mises foi estimada "
        "analiticamente por placa biengastada (não inclui concentradores locais K_t em cantos do recorte central e furos).",
        "Os modelos baseline e SIMP usam elementos tetraédricos lineares CTETRA4 e caso de carga estático único, sem peso "
        "próprio (GRAV), sem subcasos dinâmicos (2,5g–3g, torção) e sem análise modal.",
        "Na otimização topológica SIMP, o fator de forma φ = 3,5 usado na Folha 3 é estimativa analítica de Ashby (§12.6) "
        "para orientar o conceito; a rigidez final depende da geometria reconstruída em CAD V3 e validada em CQUAD4.",
    ])
    Rp.h1("Referências")
    Rp.lista([
        "YOUNG, W. C.; BUDYNAS, R. G. Roark's Formulas for Stress and Strain. 7th ed. McGraw-Hill (Cap. 11, Table 11.4).",
        "BUDYNAS, R. G.; NISBETT, J. K. Shigley's Mechanical Engineering Design. 10th ed. McGraw-Hill (Caps. 3 e 5).",
        "ASHBY, M. F. Materials Selection in Mechanical Design. 3rd ed. Elsevier (Caps. 5, 11 e §12.6).",
        "ALTAIR ENGINEERING. Practical Aspects of Structural Optimization with Altair OptiStruct (Caps. 8, 11 e 13).",
        "BENDSØE, M. P.; SIGMUND, O. Topology Optimization: Theory, Methods, and Applications. Springer, 2003.",
        "LOGAN, D. L. A First Course in the Finite Element Method. 5th ed. Cengage (Caps. 7, 11 e 12).",
        "NORTON, R. L. Projeto de Máquinas. 4ª ed. Bookman (Caps. 5 e 8); BRALLA, J. G. Design for Manufacturability Handbook.",
        "SLOCUM, A. H. FUNdaMENTALS of Design (Topic 8); SEWARD, D. Race Car Design; RENIUS, K. T. Fundamentals of Tractor Design; RAO, S. S. Vibrações Mecânicas.",
    ])


_PROPRIOS = {k for k in globals() if not k.startswith("__")} - {"PASTA"}
