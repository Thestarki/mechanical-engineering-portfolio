"""Memorial de cálculo estrutural e de elementos de máquinas do desbastador florestal 70 cm, em Word.

Mesmo formato das Folhas de Cálculo: capa, sumário, esquema estrutural A3 (paisagem),
"Como usar", sequência de cálculo, resumo, Folhas 0 a 10 com equações nativas OMML numeradas [n.m] e folhas de
resultados com a coluna Origem, seguidas de pendências, limitações, referências e Anexo A (especificação de peças e torques).

Uso (última seção de projeto_estrutural_desbastador.ipynb):  memorial_estrutural_desbastador.gerar_memorial(globals(), caminho_docx)
"""
import datetime
import io
import json
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

PASTA = Path(__file__).resolve().parent
TEMPLATE = PASTA / "template_folhas_calculo.docx"
ESQUEMA_PNG = PASTA / "Esquema estrutural - Desbastador florestal 70 cm.png"
TITULO = "Memorial de cálculo — estrutura e elementos de máquinas do desbastador florestal"

RECORTES = {
    "eixo_E": (12, 160, 100, 275),
    "tubo": (65, 148, 240, 265),
    "eixo_D": (212, 160, 290, 265),
    "dcl": (14, 10, 290, 130),
}

MARCA = {
    "CAD": "[CAD]",
    "hid.": "[hid.]",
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


def _recorte(nome):
    if not ESQUEMA_PNG.exists():
        return None, 0
    x0, y0, x1, y1 = RECORTES[nome]
    im = Image.open(ESQUEMA_PNG)
    kx, ky = im.width / 420.0, im.height / 297.0
    caixa = (int(x0 * kx), int((297 - y1) * ky), int(x1 * kx), int((297 - y0) * ky))
    buf = io.BytesIO()
    im.crop(caixa).save(buf, format="PNG")
    return buf.getvalue(), (x1 - x0) / 10.0 * 1.05


def _fig_recorte(Rp, nome, legenda):
    png, larg = _recorte(nome)
    if png is None:
        return
    Rp.figura(png, legenda, largura_cm=min(larg, Rp.larg / 567.0, 15.5))


def f(v, n=1):
    return ("%.*f" % (n, v)).replace(".", ",")


# =====================================================================================================================
# figuras de engenharia
# =====================================================================================================================
def _fig_diagramas_vmt():
    """Diagramas de momento fletor e cortante nos casos contínuo e impacto."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 3.3))
    Lm = GEOM["L_manc_mm"]
    ap = GEOM["a_polia_mm"]
    xs = [-ap, 0.0, 0.35 * Lm, 0.5 * Lm, Lm]

    # Caso 2 (pico operacional): M(x) no balanço + centro
    m_pico = [0.0, -CASOS["pico"]["M_eixo_E_Nm"],
              0.7 * CASOS["pico"]["M_centro_Nm"], CASOS["pico"]["M_centro_Nm"], 0.0]
    m_cont = [0.0, -CASOS["continuo"]["M_eixo_E_Nm"],
              0.7 * CASOS["continuo"]["M_centro_Nm"], CASOS["continuo"]["M_centro_Nm"], 0.0]
    a1.plot(xs, m_cont, "o-", color=SERIES[1], lw=2.0, label="Caso 1 — contínuo (175 bar)")
    a1.plot(xs, m_pico, "s--", color=SERIES[0], lw=1.8, label="Caso 2 — pico alívio (195 bar)")
    a1.axhline(0, color=COR["tinta"], lw=0.6)
    a1.axvline(0, color=COR["muda"], lw=0.8, ls=":")
    a1.axvline(Lm, color=COR["muda"], lw=0.8, ls=":")
    a1.set_xlabel("posição axial x a partir do cubo esquerdo [mm]")
    a1.set_ylabel("momento fletor M [N·m]")
    a1.set_title("Momento fletor operacional (Casos 1 e 2)", loc="left", fontsize=9)
    a1.grid(alpha=0.3)
    a1.legend(fontsize=7.2)

    m_imp = [0.0, -CASOS["impacto"]["M_eixo_E_Nm"], CASOS["impacto"]["M_centro_Nm"],
             0.77 * CASOS["impacto"]["M_centro_Nm"], 0.0]
    a2.fill_between(xs, m_imp, 0, color=COR["critico"], alpha=0.15)
    a2.plot(xs, m_imp, "o-", color=COR["critico"], lw=2.0, label="Caso 3 — impacto em 1 dente (16,6 kN)")
    a2.axhline(0, color=COR["tinta"], lw=0.6)
    a2.set_xlabel("posição axial x [mm]")
    a2.set_ylabel("momento fletor M [N·m]")
    a2.set_title("Momento fletor no impacto inercial (Caso 3)", loc="left", fontsize=9)
    a2.grid(alpha=0.3)
    a2.legend(fontsize=7.2)
    plt.tight_layout()
    return _png(fig)


def _fig_sensibilidades():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.2, 3.3))
    rs = [s["r_mm"] for s in SENS_RAIO]
    a1.plot(rs, [s["nf"] for s in SENS_RAIO], "o-", color=SERIES[1], lw=2.0, label="n_f DE-Goodman (Seção C)")
    a1.axhline(CRIT["nf_eixo_min"], color=COR["critico"], lw=1.1, ls=":", label="mínimo (n_f = %s)" % f(CRIT["nf_eixo_min"], 1))
    a1.axvline(GEOM["r_concord_mm"], color=COR["muda"], lw=0.9, ls="--")
    a1.set_xlabel("raio de concordância no ressalto r [mm]")
    a1.set_ylabel("fator de segurança à fadiga n_f [–]")
    a1.set_title("Fadiga do eixo E × raio do ressalto Ø54→Ø40", loc="left", fontsize=9)
    a1.grid(alpha=0.3)
    a1.legend(fontsize=7.2, loc="lower right")

    dts = [s["dt_s"] * 1000.0 for s in SENS_IMP]
    a2.plot(dts, [s["tau_coq_MPa"] for s in SENS_IMP], "o-", color=SERIES[0], lw=2.0, label="τ solda coquinho [MPa]")
    a2.axhline(SOLDA["tau_adm_MPa"], color=COR["critico"], lw=1.1, ls=":", label="admissível AWS (%s MPa)" % f(SOLDA["tau_adm_MPa"], 0))
    a2.axvline(OPER["dt_impacto_s"] * 1000.0, color=COR["muda"], lw=0.9, ls="--")
    a2.set_xlabel("duração do impacto de travamento Δt [ms]")
    a2.set_ylabel("tensão na garganta da solda [MPa]")
    a2.set_title("Solda do coquinho (h = 6 mm) × severidade do choque", loc="left", fontsize=9)
    a2.grid(alpha=0.3)
    a2.legend(fontsize=7.2, loc="upper right")
    plt.tight_layout()
    return _png(fig)


def _fig_frequencias():
    fig, ax = plt.subplots(figsize=(8.4, 3.0))
    itens = [
        ("1× rotação do tambor (2.032 rpm)", DINAMICA["f_1x_Hz"], SERIES[0]),
        ("Motor térmico (3.400 rpm)", 3400.0 / 60.0, SERIES[2]),
        ("2× rotação do tambor", 2.0 * DINAMICA["f_1x_Hz"], SERIES[0]),
        ("1ª crítica Dunkerley (limite inf.)", DINAMICA["f_cr_Hz"], SERIES[1]),
        ("1ª crítica Rayleigh", DINAMICA["n_cr_rpm"] / 60.0, SERIES[1]),
        ("Passagem de dentes (13×)", DINAMICA["f_dentes_Hz"], COR["muda"]),
    ]
    ax.barh(range(len(itens)), [v for _, v, _ in itens], color=[c for _, _, c in itens], height=0.55)
    for i, (_, v, _) in enumerate(itens):
        ax.text(v + 6, i, "%s Hz" % f(v, 1), va="center", fontsize=7.5)
    ax.set_yticks(range(len(itens)))
    ax.set_yticklabels([n for n, _, _ in itens], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("frequência [Hz]")
    ax.set_title("Mapa de frequências de excitação × 1ª frequência natural de flexão", loc="left", fontsize=9)
    ax.grid(axis="x", alpha=0.3)
    ax.set_xlim(0, max(v for _, v, _ in itens) * 1.18)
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
    J = json.loads((PASTA / "projeto_estrutural_desbastador_resultados.json").read_text(encoding="utf-8"))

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
    _fecho(Rp)
    return Rp.salvar(Path(caminho))


def _capa(Rp, agora, rev):
    Rp.capa(
        "Memorial de Cálculo",
        "Estrutura e Elementos de Máquinas — Desbastador Florestal 70 cm",
        "Se os eixos (AISI 1045), os quatro rolamentos cônicos SKF 32008 X, o tubo central Ø203,2×3 mm, as soldas dos "
        "dentes e flanges, a chaveta, as uniões parafusadas e a dinâmica rotacional suportam a operação contínua a 2.032 rpm "
        "(41,5 m/s) e o impacto inercial em toco ou pedra.",
        "Equações e normas: SHIGLEY 10ª ed. (Caps. 5–11), ROARK'S FORMULAS 7ª ed. (Cap. 15), RAO 4ª ed., ISO 281, ISO 898-1, "
        "ISO 21940-11, DIN 6885, AWS D1.1 e IIW (Hobbacher). Gerado automaticamente por projeto_estrutural_desbastador.ipynb.",
        [("Projeto", "Desbastador florestal de tambor horizontal 70 cm (13 dentes fixos) — dimensionamento estrutural"),
         ("Arquivo de origem", "projeto_estrutural_desbastador.ipynb e memorial_estrutural_desbastador.py"),
         ("Base geométrica e cargas", "Desenhos de produção CAD V4 e Memorial Hidráulico (23 hp, 2.032 rpm, 13,76 kJ)"),
         ("Fundamentação", "Budynas & Nisbett — Shigley 10ª ed.; Norton 4ª ed.; Young & Budynas — Roark 7ª ed.; "
          "Rao 4ª ed.; Catálogo SKF 32008 X; AWS D1.1; IIW; ISO 281; ISO 898-1; ISO 21940-11"),
         ("Documentos relacionados", "Esquema estrutural - Desbastador florestal 70 cm (.pdf/.svg/.png); "
          "Memorial de calculo - Sistema hidraulico Desbastador florestal.docx; projeto_estrutural_desbastador_resultados.json"),
         ("Revisão", rev),
         ("Gerado em", agora.strftime("%d/%m/%Y %H:%M")),
         ("Situação", "Recriado a cada execução do notebook: não edite este arquivo diretamente.")],
    )


def _esquema(Rp):
    Rp.h1("Esquema estrutural e diagrama de corpo livre", paisagem=True)
    Rp.par("Arranjo mecânico em corte longitudinal com as cotas dos desenhos de produção CAD V4, seções críticas A/B/C do "
           "eixo de acionamento, diagrama de corpo livre e resumo de verificações (esquema_estrutural_desbastador.py).")
    if ESQUEMA_PNG.exists():
        Rp.figura(ESQUEMA_PNG.read_bytes(), "Esquema estrutural e diagrama de corpo livre (%s)" % ESQUEMA_PNG.name, largura_cm=19.5)


def _como_usar(Rp):
    Rp.h1("Como usar este memorial")
    Rp.lista([
        "Cada folha corresponde a uma seção do notebook projeto_estrutural_desbastador.ipynb: identificação das fontes, "
        "equações nativas OMML numeradas [n.m] com legenda de símbolos e folha de resultados com a coluna Origem.",
        "As cotas geométricas vieram diretamente dos desenhos de produção CAD V4; as cargas operacionais vieram do Memorial "
        "Hidráulico da mesma máquina (marcador [hid.]).",
        "Para alterar qualquer cota, material ou hipótese de choque, edite a Seção 1 do notebook e reexecute tudo: o JSON, "
        "o esquema estrutural A3 e este memorial são recriados juntos.",
        "A Folha 10 confere automaticamente as 17 verificações de projeto, o equilíbrio estático ΣF=0, a energia de impacto, "
        "o teorema de Dunkerley e o batimento deste memorial contra o JSON exportado.",
    ])
    Rp.h2("Marcadores")
    Rp.tabela(
        ["Marcador", "Significado"],
        [["[n.m]", "Número da equação nesta folha (n = número da folha)."],
         ["ADAPTADA", "Equação de livro rearranjada para o caso analisado."],
         ["COMPLEMENTAR", "Equação complementar de norma ou mecânica para fechar a verificação."],
         ["[CAD]", "Cota geométrica ou material extraído dos desenhos e listas de produção V4."],
         ["[hid.]", "Carga, rotação ou inércia proveniente do Memorial Hidráulico do desbastador."],
         ["[cat]", "Propriedade de material (Shigley Tab. A-20) ou dado de catálogo (SKF 32008 X)."],
         ["[adotado]", "Hipótese conservadora adotada no cálculo (itens a confirmar em Pendências)."],
         ["[req.]", "Critério ou limite normativo exigido."]],
        [3.2, 13.8], status=False,
    )


FOLHAS = [
    ("0", "Dados de entrada", "CAD V4; Memorial Hidráulico; SKF; Shigley", "1"),
    ("1", "Casos de carga, impacto inercial e reações", "estática; ISO 21940-11", "2"),
    ("2", "Eixo esquerdo — estática e fadiga DE-Goodman", "Shigley Caps. 6 e 7 (Tabs. 6-2, 7-1)", "3"),
    ("3", "Eixo direito e rigidez angular nos mancais", "Shigley Tab. 7-2", "3"),
    ("4", "Rolamentos cônicos SKF 32008 X (L10h e s0)", "ISO 281; Shigley Cap. 11; catálogo SKF", "4"),
    ("5", "Tambor tubular Ø203,2×3: tensões e flambagem", "von Mises; Roark Cap. 15", "5"),
    ("6", "Soldas críticas: coquinho e eixo–flange", "AWS D1.1; Shigley Cap. 9; IIW FAT 36", "6"),
    ("7", "Chaveta, parafusos (flanges/cubos) e pino Ø30", "DIN 6885; ISO 898-1; Shigley Cap. 8", "7"),
    ("8", "Dinâmica rotacional: velocidade crítica e G 16", "Rayleigh; Dunkerley; Rao; ISO 21940-11", "8"),
    ("9", "Sensibilidade: raio r, balanceamento e choque", "—", "9"),
    ("10", "Verificações e conferência do modelo", "ΣF=0; trabalho-energia; Dunkerley", "10"),
]


def _sequencia(Rp):
    Rp.h1("Sequência de cálculo")
    Rp.tabela(["Folha", "Assunto", "Livro / norma", "Seção do notebook"], [list(x) for x in FOLHAS],
              [1.4, 7.4, 5.4, 2.8], status=False)
    Rp.h2("Encadeamento")
    Rp.lista([
        "Cargas hidráulicas + inércia (13,76 kJ) + desbalanceamento G 16 → reações nos cubos e diagramas V/M (Folha 1).",
        "Reações + balanço da polia (80 mm) → fadiga DE-Goodman nas 3 seções do eixo esquerdo (Folha 2) e eixo direito/inclinação (Folha 3).",
        "Reações nos mancais → vida L10h e fator estático s0 dos 4× SKF 32008 X + alerta de dilatação axial (Folha 4).",
        "Momento no vão + torque de impacto (3.231 N·m) → tensões e flambagem do tubo Ø203,2×3 mm (Folha 5) e soldas (Folha 6).",
        "Torque de pico e reações de impacto → chaveta, 8× M12 dos flanges, 7× M16 dos cubos e pino Ø30 mm (Folha 7).",
        "Rigidez do conjunto + massa → 1ª velocidade crítica e balanceamento G 16 (Folha 8) → sensibilidades (Folha 9) → verificações (Folha 10).",
    ])


def _resumo(Rp):
    Rp.h1("Resumo do projeto")
    Rp.par(
        "Verificação estrutural completa do conjunto rotativo e das uniões do desbastador florestal de 70 cm (eixos em AISI "
        "1045 trefilado, 4 rolamentos cônicos SKF 32008 X em dois cubos, tubo central Ø203,2 × 3,0 mm × L = 717 mm, 13 dentes "
        "fixos e carcaça em chapa AISI 1020 de 7,93 mm) operando a %s rpm (%s m/s) sob a unidade hidráulica de 23 hp. "
        "O estudo demonstra que o dimensionamento é governado pelo **impacto inercial em toco ou pedra** (13,76 kJ frenados em "
        "0,04 s → F_imp = %s kN e T_imp = %s N·m), e não pelo torque contínuo do motor hidráulico (36,6 N·m)."
        % (f(HID["n_rolo_rpm"], 0), f(41.5, 1), f(F_imp / 1000.0, 2), f(T_imp, 0))
    )
    n_ok = sum(1 for v in CHK_DET if v[4])
    n = len(CHK_DET)
    Rp.nota(
        "**%d de %d verificações atendidas** (Folha 10) — condicionadas às ações de detalhamento listadas em Pendências "
        "(raio r ≥ 1,5 mm nos ressaltos, filete contínuo h = 6 mm nos coquinhos, cubo direito flutuante e balanceamento G 16)."
        % (n_ok, n), "ok" if n_ok == n else "nok",
    )
    lin = [
        ["Eixo esquerdo (AISI 1045 CD)", "n_f ≥ 1,5 · n_y ≥ 1,5 · θ ≤ 1,2 mrad",
         "n_f = %s · n_y(imp) = %s · θ = %s mrad" % (f(EIXO_E_SUM["n_f_min"], 2), f(EIXO_E_SUM["ny_imp"], 2), f(EIXO_E_SUM["theta_mrad"], 3)), "2, 3"],
        ["Rolamentos 4× SKF 32008 X", "L_10h ≥ 4.000 h · s_0 ≥ 2,0",
         "L_10h = %s h (cons.) / %s h (Expl.) · s_0 = %s" % (f(ROL["L10h_cont_E"], 0), f(ROL["L10h_explorer_E"], 0), f(ROL["s0_impacto"], 2)), "4"],
        ["Tubo central Ø203,2 × 3,0 mm", "n_y ≥ 1,5 · n_flamb ≥ 2,5",
         "n_y(imp) = %s · n_flamb = %s" % (f(TUBO["n_y_impacto"], 2), f(TUBO["n_flamb_torc"], 1)), "5"],
        ["Solda coquinho (h = 6 mm)", "τ_imp ≤ 145 MPa · Δτ ≤ 21,1 MPa (FAT 36)",
         "τ_imp = %s MPa · Δτ = %s MPa" % (f(SOLDAS["tau_coq_imp_MPa"], 1), f(SOLDAS["d_tau_coq_cic_MPa"], 1)), "6"],
        ["Chaveta, parafusos e pino Ø30", "n ≥ 2,0 em todos os modos",
         "Chaveta %s · Flanges %s · Cubos %s · Pino %s" % (f(min(UNIOES["n_chav_cis"], UNIOES["n_chav_esm"]), 1),
         f(UNIOES["n_flange_atrito"], 1), f(UNIOES["n_cubo_imp"], 1), f(UNIOES["n_pino_cis"], 1)), "7"],
        ["Velocidade crítica e balanceamento", "n_cr ≥ 2× n_rolo · G 16",
         "n_cr(Dunk.) = %s rpm (%s× n_rolo)" % (f(DINAMICA["n_cr_dunk_rpm"], 0), f(DINAMICA["razao_ncr"], 1)), "8"],
    ]
    Rp.tabela(["Subconjunto", "Critério", "Obtido", "Folha"], lin, [4.3, 4.7, 6.8, 1.2],
              legenda="Síntese de verificações estruturais", status=False)
    Rp.h2("Decisões de engenharia")
    Rp.lista(DECISOES)
    Rp.h2("Pendências principais")
    Rp.lista(PENDENCIAS[:4])


GRUPOS = [
    ("Cargas e dinâmica do Memorial Hidráulico", ("HID",)),
    ("Geometria real extraída dos desenhos CAD V4", ("GEOM",)),
    ("Propriedades de materiais e catálogo SKF 32008 X", ("MAT_1045", "MAT_1020", "SKF")),
    ("Parâmetros operacionais e critérios estruturais", ("OPER", "CRIT")),
]


def _ns_val(gr, ch):
    return globals()[gr][ch]


def _folha0(Rp):
    Rp.folha(0, "Dados de entrada", "Dados de entrada",
             "Notebook: Seção 1 (HID, GEOM, MAT_1045, MAT_1020, SKF, OPER, CRIT)",
             "Entradas centralizadas desta execução, com procedência explícita ([CAD], [hid.], [cat], [adotado] ou [req.]).")
    for tit, grupos in GRUPOS:
        linhas = []
        for (gr, ch), (nome, simb, uni, org) in ORIGEM.items():
            if gr not in grupos:
                continue
            linhas.append((nome, _s(simb), [_ns_val(gr, ch)], uni, MARCA[org]))
        Rp.resultados(["Valor"], linhas, titulo="Folha de resultados — %s" % tit.lower())


def _folha1(Rp):
    Rp.folha(1, "Casos de carga, impacto inercial e reações", "Cargas e reações",
             "Estática de vigas · ISO 21940-11 (G 16) · Notebook: Seção 2",
             "A carga contínua do motor hidráulico é pequena (T = 36,6 N·m), mas o tambor de 56,7 kg a 2.032 rpm armazena "
             "13,76 kJ. Em um travamento brusco em toco ou pedra (Δt = 0,04 s), a desaceleração inercial impõe 3.231 N·m e "
             "16,6 kN sobre um único dente — governando o dimensionamento estático do tubo, das soldas e dos mancais.")
    _fig_recorte(Rp, "dcl", "Diagrama de corpo livre do conjunto rotativo com cargas operacionais e de impacto")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Desbalanceamento residual (ISO 21940-11) e força centrífuga",
        [[_s("U_per"), "=", frac(["9549", "G", _s("m_r")], _s("n_rolo")), ",", "  ",
          _s("F_desb"), "=", _s("U_per"), "·", sup("10", "−6"), "·", sup("ω", "2")]],
        legenda=[("G", "grau de balanceamento (16 mm/s para implemento florestal)", "mm/s"),
                 (_s("U_per"), "desbalanceamento residual admissível", "g·mm")],
        fonte="ISO 21940-11 (antiga ISO 1940-1); metodos-estruturas.md §15",
    )
    e2 = Rp.equacao(
        "Torque e força de impacto inercial em travamento súbito",
        [[_s("T_imp"), "=", frac([_s("J_r"), "ω"], _s("Δt_imp")), ",", "  ",
          _s("F_imp"), "=", frac(_s("T_imp"), _s("R_corte"))]],
        legenda=[(_s("Δt_imp"), "duração estimada do travamento súbito (0,04 s)", "s"),
                 (_s("R_corte"), "raio da ponta do dente (0,195 m)", "m")],
        texto="A correia em V patina antes de transmitir esse pico ao motor hidráulico, atuando como fusível mecânico para a "
              "transmissão; o tubo, o coquinho e os mancais absorvem integralmente o choque.",
        tipo="COMPLEMENTAR", fonte="Impulso angular (dinâmica de rotação)",
    )
    Rp.tabela(
        ["Caso de carga", "F_corr [N]", "F_tambor [N]", "R_E (cubo E) [N]", "R_D (cubo D) [N]", "M_eixo E [N·m]", "M_centro [N·m]"],
        [[c["nome"], c["F_corr"], c["F_tambor"], c["R_E_N"], c["R_D_N"], c["M_eixo_E_Nm"], c["M_centro_Nm"]]
         for c in CASOS.values()],
        [4.5, 1.8, 2.2, 2.2, 2.2, 2.0, 2.1], legenda="Reações nos mancais e momentos fletores nos três casos de carga",
        tam=14, status=False,
    )
    Rp.figura(_fig_diagramas_vmt(), "Diagramas de momento fletor operacional (esquerda) e de impacto inercial (direita)", largura_cm=16.5)


def _folha2(Rp):
    Rp.folha(2, "Eixo esquerdo — estática e fadiga DE-Goodman", "Eixo esquerdo (fadiga)",
             "Shigley 10ª ed., Caps. 6 e 7 (Tabs. 6-2, 6-5, 7-1; Eq. 7-8) · Notebook: Seção 3",
             "Eixo de acionamento em AISI 1045 trefilado (S_ut = 630 MPa, S_y = 530 MPa). Avaliam-se as três seções críticas "
             "do desenho CAD sob flexão girante alternada (M_a = M) e torção constante (T_m = T_pico) com confiabilidade de 99 %.")
    _fig_recorte(Rp, "eixo_E", "Eixo esquerdo (Ø38,10 / Ø40,00 / Ø53,98 mm), polia movida, cubo E e seções críticas A, B e C")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Limite de fadiga corrigido (fatores de Marin)",
        [[_s("S_e"), "=", _s("k_a"), _s("k_b"), _s("k_c"), _s("k_d"), _s("k_e"), _s("S_e'"), ",", "  ",
          _s("S_e'"), "=", "0,5", _s("S_ut")]],
        legenda=[(_s("k_a"), "acabamento usinado/trefilado (4,51·S_ut^−0,265)", "–"),
                 (_s("k_b"), "fator de tamanho (1,24·d^−0,107)", "–"),
                 (_s("k_e"), "confiabilidade 99 % (0,814)", "–")],
        fonte="Shigley 10ª ed., §6-9 e Tab. 6-2 (PDF p319)",
    )
    e2 = Rp.equacao(
        "Fator de entalhe em fadiga e critério DE-Goodman",
        [[_s("K_f"), "=", "1", "+", "q", par([_s("K_t"), "−", "1"]), QUEBRA,
          frac("1", _s("n_f")), "=", frac(_s("σ_a'"), _s("S_e")), "+", frac(_s("σ_m'"), _s("S_ut")), ",", "  ",
          _s("σ_a'"), "=", _s("K_f"), frac(["32", _s("M_a")], ["π", sup("d", "3")]), ",", "  ",
          _s("σ_m'"), "=", raiz("3"), _s("K_fs"), frac(["16", _s("T_m")], ["π", sup("d", "3")])]],
        legenda=[("q", "sensibilidade ao entalhe de Neuber", "–"),
                 (_s("n_f"), "fator de segurança à fadiga para vida infinita", "–")],
        fonte="Shigley 10ª ed., Cap. 7, Eq. 7-8 (PDF p383)",
    )
    Rp.tabela(
        ["Seção crítica", "d [mm]", "M_a [N·m]", "K_t / K_ts", "K_f / K_fs", "S_e [MPa]", "σ_a' [MPa]", "σ_m' [MPa]", "n_f", "n_y"],
        [[s["secao"], s["d_mm"], s["M_a"], "%s / %s" % (f(s["Kt"], 2), f(s["Kts"], 2)),
          "%s / %s" % (f(s["Kf"], 2), f(s["Kfs"], 2)), s["Se"], s["sig_a"], s["sig_m"], s["nf"], s["ny"]]
         for s in SECOES_E],
        [4.2, 1.3, 1.4, 1.8, 1.8, 1.4, 1.4, 1.4, 1.1, 1.2],
        legenda="Verificação à fadiga DE-Goodman nas três seções críticas do eixo esquerdo (Eqs. %s e %s)" % (e1, e2),
        tam=13, status=False,
    )
    Rp.resultados(["Valor"], [
        ("Tensão von Mises no eixo E sob impacto (Caso 3, sem K_t)", "σ'", [EIXO_E_SUM["sig_imp_MPa"]], "MPa", "von Mises"),
        ("Fator de segurança ao escoamento no impacto", _s("n_y,imp"), [EIXO_E_SUM["ny_imp"]], "–", "S_y / σ'"),
    ], titulo="Folha de resultados — verificação estática de impacto no eixo esquerdo")


def _folha3(Rp):
    Rp.folha(3, "Eixo direito e rigidez angular nos mancais", "Eixo direito e rigidez",
             "Shigley 10ª ed., Tab. 7-2 · Notebook: Seção 3",
             "O eixo direito (AISI 1045, Ø40,00 / Ø53,98 mm, L = 102 mm) não transmite torque externo de polia e trabalha "
             "em flexão girante pura. Verifica-se também a inclinação angular nos dois mancais de rolos cônicos.")
    _fig_recorte(Rp, "eixo_D", "Eixo direito, cubo D (flutuante) e ligação ao flange direito")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Inclinação angular nos mancais (tubo + balanço da polia)",
        [[_s("θ_tubo"), "=", frac([_s("F_t"), sup(_s("L_m"), "2")], ["16", "E", _s("I_t")]), ",", "  ",
          _s("θ_pol"), "=", frac([_s("F_corr"), sup("a", "2")], ["2", "E", _s("I_40")]), ",", "  ",
          _s("θ_E"), "=", _s("θ_tubo"), "+", _s("θ_pol")]],
        legenda=[(_s("I_t"), "momento de inércia da seção do tubo central", "mm⁴"),
                 (_s("I_40"), "momento de inércia do eixo Ø40 mm", "mm⁴")],
        texto="Limite de Shigley Tab. 7-2 para rolamentos de rolos cônicos: θ ≤ 0,0005 a 0,0012 rad (1,2 mrad).",
        tipo="COMPLEMENTAR", fonte="Shigley 10ª ed., Tab. 7-2; tabelas de vigas Tab. A-9",
    )
    Rp.resultados(["Valor"], [
        ("Momento fletor no ressalto do eixo direito (Caso 2)", _s("M_D"), [EIXO_D["M_a"]], "N·m", "[1.1]"),
        ("Fator de segurança à fadiga do eixo direito (DE-Goodman)", _s("n_f,D"), [EIXO_D["nf"]], "–", "[2.2]"),
        ("Inclinação angular no mancal esquerdo (θ_E)", _s("θ_E"), [EIXO_E_SUM["theta_mrad"]], "mrad", e1),
        ("Inclinação angular no mancal direito (θ_D)", _s("θ_D"), [EIXO_D["theta_mrad"]], "mrad", e1),
        ("Limite admissível em rolos cônicos", _s("θ_lim"), [CRIT["theta_rol_max_rad"] * 1000.0], "mrad", "[req.]"),
    ])


def _folha4(Rp):
    Rp.folha(4, "Rolamentos cônicos SKF 32008 X (vida L10h e s0)", "Rolamentos SKF 32008 X",
             "ISO 281 · ISO 76 · Shigley 10ª ed., Cap. 11 · Catálogo SKF · Notebook: Seção 4",
             "Cada cubo aloja dois rolamentos SKF 32008 X (Ø40 × Ø68 × 19 mm) em arranjo back-to-back (\"O\"). Conservadoramente, "
             "atribui-se 65 % da reação R_E ao rolamento mais próximo da polia, com fator de aplicação florestal f_d = 1,8.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Carga dinâmica equivalente e vida nominal L_10h (rolos, p = 10/3)",
        [["P", "=", _s("f_d"), par(["0,4", _s("F_r"), "+", "Y", _s("F_a")]), "  (se ", frac(_s("F_a"), _s("F_r")), "> e)", QUEBRA,
          _s("L_10h"), "=", frac(sup("10", "6"), ["60", _s("n_rolo")]), sup(par(frac("C", "P")), "10/3")]],
        legenda=[("C", "capacidade dinâmica básica (52,8 kN cons. / 64,7 kN Explorer)", "kN"),
                 (_s("f_d"), "fator de aplicação com impacto moderado (1,8)", "–")],
        fonte="ISO 281; Shigley 10ª ed., Cap. 11 (Tabs. 11-4 e 11-5)",
    )
    e2 = Rp.equacao(
        "Segurança estática sob impacto (ISO 76) e dilatação térmica do tubo",
        [[_s("s_0"), "=", frac(_s("C_0"), _s("P_0")), ",", "  ",
          "ΔL", "=", "α", _s("L_tubo"), "ΔT"]],
        legenda=[(_s("C_0"), "capacidade estática básica SKF 32008 X (71,0 kN)", "kN"),
                 ("α", "coeficiente de dilatação térmica do aço (11,7·10⁻⁶ K⁻¹)", "1/K")],
        fonte="ISO 76; Shigley §7-3",
    )
    Rp.resultados(["Valor"], [
        ("Carga radial no rolamento crítico (cubo E, contínuo)", _s("F_r,E"), [ROL["Fr_E_cont"]], "N", "[1.1] × 0,65"),
        ("Carga equivalente de projeto P (f_d = 1,8)", "P", [ROL["P_eq_E_kN"]], "kN", e1),
        ("Vida L_10h no cubo E (C = 52,8 kN conservador)", _s("L_10h"), [ROL["L10h_cont_E"]], "h", e1),
        ("Vida L_10h no cubo E (C = 64,7 kN SKF Explorer)", _s("L_10h,Exp"), [ROL["L10h_explorer_E"]], "h", e1),
        ("Vida L_10h no cubo D (C = 52,8 kN conservador)", _s("L_10h,D"), [ROL["L10h_cont_D"]], "h", e1),
        ("Carga estática equivalente P_0 no impacto (Caso 3)", _s("P_0"), [ROL["P0_imp_kN"]], "kN", e2),
        ("Fator de segurança estático no impacto (s_0)", _s("s_0"), [ROL["s0_impacto"]], "–", e2),
        ("Dilatação térmica diferencial do tubo (ΔT = 40 °C)", "ΔL", [ROL["dL_term_mm"]], "mm", e2),
    ])
    Rp.nota("Com dois pares de rolamentos cônicos (4 rolamentos no total), travar axialmente os dois cubos cria sistema "
            "hiperestático sensível à dilatação de %s mm. **Fixar axialmente o cubo esquerdo e deixar o cubo direito flutuante**."
            % f(ROL["dL_term_mm"], 2))


def _folha5(Rp):
    Rp.folha(5, "Tambor tubular Ø203,2 × 3,0 mm: tensões e flambagem", "Tubo central",
             "Shigley Cap. 5 (von Mises) · Roark's Formulas Cap. 15 (Tab. 15.2) · Notebook: Seção 5",
             "Verifica-se o tubo central estrutural (8\" × 3,0 mm, AISI 1020, S_y = 210 MPa) sem contar o reforço adicional "
             "dos 14 anéis externos (hipótese conservadora) tanto em flexo-torção quanto em flambagem local de parede fina.")
    _fig_recorte(Rp, "tubo", "Tubo central Ø203,2 × 3,0 mm, 14 anéis externos, 13 dentes e flanges de extremidade")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Tensão equivalente de von Mises em flexo-torção",
        [["σ", "=", frac("M", "W"), ",", "  ", "τ", "=", frac("T", _s("W_t")), ",", "  ",
          "σ'", "=", raiz([sup("σ", "2"), "+", "3", sup("τ", "2")])]],
        legenda=[("W", "módulo de resistência à flexão do tubo", "mm³"),
                 (_s("W_t"), "módulo de resistência à torção (2·W)", "mm³")],
        fonte="Shigley 10ª ed., Cap. 5 (§5-5)",
    )
    e2 = Rp.equacao(
        "Flambagem local de casca cilíndrica sob torção e tensão centrífuga",
        [[_s("τ_cr"), "=", frac(["0,747", "E"], [sup(par(["1", "−", sup("ν", "2")]), "3/4"), sup(par(frac(_s("r_m"), "t")), "5/4"), raiz(frac("L", _s("r_m")))]),
          QUEBRA, _s("σ_θ"), "=", "ρ", sup(_s("v_anel"), "2")]],
        legenda=[(_s("r_m"), "raio médio da parede do tubo (100,1 mm)", "mm"),
                 (_s("v_anel"), "velocidade periférica dos anéis Ø257,2 mm", "m/s")],
        fonte="Roark's Formulas 7ª ed., Cap. 15 (Tab. 15.2); mecânica dos sólidos",
    )
    Rp.resultados(["Valor"], [
        ("Razão diâmetro / espessura do tubo (D / t)", None, [TUBO["D_sobre_t"]], "–", "[CAD]"),
        ("Módulo resistente à flexão (W)", "W", [TUBO["W_mm3"]], "mm³", "I / (D/2)"),
        ("Tensão von Mises em regime contínuo (Caso 1)", "σ'", [TUBO["vm_cont_MPa"]], "MPa", e1),
        ("Tensão normal de flexão no impacto (Caso 3)", "σ", [TUBO["sig_imp_MPa"]], "MPa", e1),
        ("Tensão cisalhante de torção no impacto (Caso 3)", "τ", [TUBO["tau_imp_MPa"]], "MPa", e1),
        ("Tensão equivalente von Mises no impacto (Caso 3)", "σ'", [TUBO["vm_imp_MPa"]], "MPa", e1),
        ("Fator de segurança ao escoamento no impacto (AISI 1020)", _s("n_y"), [TUBO["n_y_impacto"]], "–", "S_y / σ'"),
        ("Tensão crítica de flambagem local sob torção", _s("τ_cr"), [TUBO["tau_cr_flamb_MPa"]], "MPa", e2),
        ("Fator de segurança à flambagem local no impacto", _s("n_fl"), [TUBO["n_flamb_torc"]], "–", "τ_cr / τ"),
        ("Tensão circunferencial centrífuga nos anéis (2.032 rpm)", _s("σ_θ"), [TUBO["sig_cent_MPa"]], "MPa", e2),
    ])


def _folha6(Rp):
    Rp.folha(6, "Soldas críticas: coquinho/dente e eixo–flange", "Soldas (AWS e IIW)",
             "AWS D1.1 · Shigley 10ª ed., Cap. 9 (Tabs. 9-1 a 9-3) · IIW (Hobbacher) · Notebook: Seção 6",
             "As soldas dos 13 coquinhos sobre o tubo e da ligação eixo–flange (Ø53,98 mm) são os pontos mais solicitados no "
             "impacto. Verificam-se pelo método da linha de solda (estática AWS D1.1) e pela classe FAT 36 da IIW em fadiga.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Tensão combinada na garganta do filete (coquinho 50 × 50 mm)",
        [["a", "=", "0,707", "h", ",", "  ",
          _s("τ_dir"), "=", frac("F", ["a", _s("L_w")]), ",", "  ",
          _s("τ_flex"), "=", frac(["M", par(frac("b", "2"))], ["a", _s("I_u")]), ",", "  ",
          "τ", "=", raiz([sup(_s("τ_dir"), "2"), "+", sup(_s("τ_flex"), "2")])]],
        legenda=[("h", "perna do filete contínuo ER70S-6 (6 mm)", "mm"),
                 (_s("I_u"), "momento de inércia unitário do cordão fechado (2b³/3)", "mm³")],
        fonte="Shigley 10ª ed., Cap. 9 (Tab. 9-2); AWS D1.1 (τ_adm = 0,30·F_EXX = 145 MPa)",
    )
    e2 = Rp.equacao(
        "Fadiga na raiz do filete (IIW FAT 36) e solda circular eixo–flange",
        [[_s("Δτ_adm"), "=", "FAT", sup(par(frac(["2·", sup("10", "6")], "N")), "1/3"), QUEBRA,
          _s("τ_fl"), "=", raiz([sup(par(frac(["T", "r"], _s("J_w"))), "2"), "+", sup(par(frac(["M", "r"], _s("I_w"))), "2")])]],
        legenda=[("FAT", "classe IIW na raiz do filete (36 MPa a 2·10⁶ ciclos)", "MPa"),
                 ("N", "número de ciclos (limite 10⁷ ciclos → 21,1 MPa)", "–")],
        fonte="IIW (Hobbacher); Shigley Tab. 9-1 e 9-2 (solda circular)",
    )
    Rp.resultados(["Valor"], [
        ("Garganta efetiva do filete (h = 6 mm)", "a", [SOLDAS["a_coq_mm"]], "mm", e1),
        ("Área de garganta do coquinho (L_w = 200 mm)", _s("A_w"), [SOLDAS["A_w_coq_mm2"]], "mm²", e1),
        ("Tensão na solda do coquinho no impacto (Caso 3)", "τ", [SOLDAS["tau_coq_imp_MPa"]], "MPa", e1),
        ("Fator de segurança estático AWS (vs. 145 MPa)", _s("n_AWS"), [SOLDAS["n_coq_imp"]], "–", "145 / τ"),
        ("Variação cíclica na solda do coquinho (corte contínuo)", "Δτ", [SOLDAS["d_tau_coq_cic_MPa"]], "MPa", e1),
        ("Limite IIW FAT 36 em 10⁷ ciclos", _s("Δτ_adm"), [SOLDAS["FAT_1e7_MPa"]], "MPa", e2),
        ("Fator de segurança à fadiga IIW (coquinho)", _s("n_IIW"), [SOLDAS["n_coq_fad"]], "–", "Δτ_adm / Δτ"),
        ("Tensão na solda eixo–flange Ø53,98 no impacto (1 lado)", _s("τ_fl"), [SOLDAS["tau_flange_imp_MPa"]], "MPa", e2),
        ("Fator de segurança estático AWS (eixo–flange)", _s("n_fl"), [SOLDAS["n_flange_imp"]], "–", "145 / τ_fl"),
    ])


def _folha7(Rp):
    Rp.folha(7, "Chaveta, uniões parafusadas e pino de conexão", "Uniões mecânicas",
             "DIN 6885 · ISO 898-1 · Shigley 10ª ed., Cap. 8 · Notebook: Seção 7",
             "Verificação da chaveta da polia movida (7,93 × 7,93 × 50 mm), dos 8 parafusos M12 cl. 8.8 nos flanges do tambor, "
             "dos 7 parafusos M16 cl. 8.8 de fixação de cada cubo na lateral de 7,93 mm e do pino de conexão Ø30 mm.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "Chaveta: cisalhamento e esmagamento lateral",
        [["τ", "=", frac(_s("F_ch"), ["b", "L"]), ",", "  ",
          _s("p_esm"), "=", frac(["2", _s("F_ch")], ["h", "L"]), ",", "  ",
          _s("F_ch"), "=", frac(["2000", "T"], _s("d_p"))]],
        fonte="DIN 6885; Shigley §7-7",
    )
    e2 = Rp.equacao(
        "Pré-carga, torque de aperto e transmissão por atrito nos parafusos",
        [[_s("F_i"), "=", "0,75", _s("A_t"), _s("S_p"), ",", "  ",
          _s("T_ap"), "=", "K", _s("F_i"), "d", ",", "  ",
          _s("T_atr"), "=", _s("n_p"), "μ", _s("F_i"), _s("R_pcf")]],
        legenda=[(_s("A_t"), "área resistente à tração (84,3 mm² M12; 157 mm² M16)", "mm²"),
                 ("K", "coeficiente de torque (0,20 a seco)", "–"),
                 ("μ", "coeficiente de atrito chapa–chapa (0,20)", "–")],
        fonte="ISO 898-1; Shigley Cap. 8 (§8-7 e §8-8)",
    )
    Rp.resultados(["Valor"], [
        ("Tensão de cisalhamento na chaveta (pico 41 N·m)", "τ", [UNIOES["tau_chav_MPa"]], "MPa", e1),
        ("Pressão de esmagamento na chaveta", _s("p_esm"), [UNIOES["p_esm_chav_MPa"]], "MPa", e1),
        ("Fator de segurança da chaveta (cisalh. / esmag.)", "n", [min(UNIOES["n_chav_cis"], UNIOES["n_chav_esm"])], "–", e1),
        ("Pré-carga por parafuso M12 cl. 8.8 (flange)", _s("F_i,12"), [UNIOES["Fi_M12_kN"]], "kN", e2),
        ("Torque de aperto recomendado — M12 cl. 8.8", _s("T_ap,12"), [UNIOES["T_aperto_M12"]], "N·m", e2),
        ("Torque transmitido por atrito (8× M12 no flange)", _s("T_atr"), [UNIOES["T_atrito_flange_Nm"]], "N·m", e2),
        ("Fator de segurança contra escorregamento (pico)", _s("n_atr"), [UNIOES["n_flange_atrito"]], "–", "T_atr / T_pico"),
        ("Torque de aperto recomendado — M16 cl. 8.8 (cubo)", _s("T_ap,16"), [UNIOES["T_aperto_M16"]], "N·m", e2),
        ("Fator de segurança ao cisalhamento 7× M16 (impacto)", _s("n_M16"), [UNIOES["n_cubo_imp"]], "–", "0,577·S_y / τ"),
        ("Cisalhamento duplo no pino Ø30 mm (3g)", _s("τ_pino"), [UNIOES["tau_pino_MPa"]], "MPa", "F / (2·A)"),
        ("Fator de segurança do pino Ø30 mm (AISI 1020)", _s("n_pino"), [UNIOES["n_pino_cis"]], "–", "0,577·S_y / τ"),
    ])


def _folha8(Rp):
    Rp.folha(8, "Dinâmica rotacional: velocidade crítica e balanceamento", "Dinâmica e vibração",
             "Rao 4ª ed. · Shigley §7-6 · ISO 21940-11 · Notebook: Seção 8",
             "Verifica-se que o tambor de 56,7 kg opera em regime subcrítico seguro a 2.032 rpm, combinando a flexibilidade "
             "do tubo central, das pontas de eixo Ø40 mm e dos mancais SKF 32008 X pelos métodos de Rayleigh e Dunkerley.")
    Rp.equacoes()
    e1 = Rp.equacao(
        "1ª velocidade crítica por Rayleigh e limite inferior de Dunkerley",
        [[_s("ω_Ray"), "=", raiz(frac("g", _s("δ_tot"))), ",", "  ",
          frac("1", sup(_s("ω_Dunk"), "2")), "=", frac("1", sup(_s("ω_tubo"), "2")), "+", frac("1", sup(_s("ω_pont"), "2")), "+", frac("1", sup(_s("ω_rol"), "2"))]],
        legenda=[(_s("δ_tot"), "soma das flechas estáticas (tubo + pontas Ø40 + mancais)", "mm")],
        fonte="Shigley 10ª ed., §7-6; Rao, Vibrações Mecânicas 4ª ed.",
    )
    Rp.resultados(["Valor"], [
        ("Flecha estática no tubo central (Ø203,2 × 3 mm)", _s("δ_tubo"), [DINAMICA["delta_tubo_mm"]], "mm", "5WL³/(384EI)"),
        ("Flecha estática nas pontas de eixo Ø40 mm", _s("δ_pont"), [DINAMICA["delta_pontas_mm"]], "mm", "WL_p³/(6EI)"),
        ("Deflexão radial nos mancais SKF 32008 X", _s("δ_rol"), [DINAMICA["delta_rol_mm"]], "mm", "W / (2·k_rol)"),
        ("Flecha estática equivalente total", _s("δ_tot"), [DINAMICA["delta_tot_mm"]], "mm", "soma"),
        ("1ª velocidade crítica — Rayleigh", _s("n_cr,R"), [DINAMICA["n_cr_rpm"]], "rpm", e1),
        ("1ª velocidade crítica — Dunkerley (conservador)", _s("n_cr,D"), [DINAMICA["n_cr_dunk_rpm"]], "rpm", e1),
        ("Razão n_cr,Dunkerley / n_rolo (meta ≥ 2,0)", None, [DINAMICA["razao_ncr"]], "×", "n_cr / n_rolo"),
        ("Desbalanceamento máximo admissível (ISO G 16)", _s("U_per"), [DINAMICA["U_per_gmm"]], "g·mm", "[1.1]"),
    ])
    Rp.figura(_fig_frequencias(), "Separação entre frequências de excitação e 1ª frequência natural de flexão", largura_cm=15.5)


def _folha9(Rp):
    Rp.folha(9, "Sensibilidade: raio do eixo, balanceamento e choque", "Sensibilidade",
             "Notebook: Seção 9",
             "Avalia o efeito dos três parâmetros mais sensíveis de fabricação e campo: o raio de concordância no ressalto do "
             "eixo esquerdo, o grau de balanceamento ISO 21940-11 sobre a vida dos rolamentos e a severidade do impacto.")
    Rp.tabela(["Raio r [mm]", "K_t (flexão)", "K_f (fadiga)", "n_f DE-Goodman (Seção C)"],
              [[s["r_mm"], s["Kt"], s["Kf"], s["nf"]] for s in SENS_RAIO], [4.0, 4.0, 4.0, 5.0],
              legenda="Sensibilidade da fadiga no ressalto Ø53,98→Ø40,00 mm ao raio de concordância r", status=False)
    Rp.tabela(["Classe ISO 21940-11", "U_per [g·mm]", "F_desb [N]", "R_E cont. [N]", "Vida L_10h cubo E [h]"],
              [["G %s" % f(s["G"], 1), s["U_gmm"], s["F_desb_N"], s["R_E_N"], s["L10h"]] for s in SENS_BAL],
              [3.5, 3.2, 3.2, 3.3, 3.8], legenda="Impacto da qualidade do balanceamento na vida dos rolamentos SKF 32008 X",
              status=False)
    Rp.tabela(["Duração choque Δt [ms]", "T_imp [N·m]", "F_imp [kN]", "τ solda coq. [MPa]", "n_y tubo (AISI 1020)"],
              [[s["dt_s"] * 1000.0, s["T_imp_Nm"], s["F_imp_kN"], s["tau_coq_MPa"], s["n_tubo"]] for s in SENS_IMP],
              [3.6, 3.2, 3.0, 3.6, 3.6], legenda="Sensibilidade da solda do coquinho e do tubo à severidade do impacto",
              status=False)
    Rp.figura(_fig_sensibilidades(), "Fadiga do eixo × raio do ressalto (esquerda) e solda do coquinho × tempo de choque (direita)", largura_cm=16.5)


def _folha10(Rp, J):
    Rp.folha(10, "Verificações e conferência do modelo", "Verificações",
             "Notebook: Seção 10 (CHK_DET e CONF) · JSON exportado",
             "Verificações contra todos os critérios normativos, conferências físicas independentes (ΣF=0, trabalho-energia "
             "no impacto, teorema de Dunkerley e simetria polar do tubo) e conferência Memorial × JSON.")
    Rp.h2("Folha de resultados — verificações de projeto", antes=220)
    Rp.tabela(["Verificação", "Obtido", "Referência", "Unidade", "Situação"],
              [[n, o, r_, u, "OK" if ok else "!!"] for n, o, r_, u, ok in CHK_DET],
              [8.6, 1.9, 2.5, 1.5, 1.5], legenda="Verificações estruturais (CHK_DET)", tam=14)
    Rp.h2("Folha de resultados — conferência do modelo", antes=220)
    Rp.tabela(["Conferência", "Obtido", "Referência", "Unidade", "Situação"],
              [[n, o, r_, u, "OK" if ok else "!!"] for n, o, r_, u, ok in CONF],
              [8.6, 1.9, 2.5, 1.5, 1.5], legenda="Conferência independente das contas (CONF)", tam=14)
    pares = [
        ("Força de impacto F_imp [N]", F_imp, J["cargas"]["F_imp_N"], 1),
        ("Fadiga eixo E (mín. n_f)", EIXO_E_SUM["n_f_min"], J["eixo_E"]["n_f_min"], 3),
        ("Vida L_10h SKF 32008 X (cubo E) [h]", ROL["L10h_cont_E"], J["rolamentos"]["L10h_cont_E"], 2),
        ("Fator estático s_0 no impacto", ROL["s0_impacto"], J["rolamentos"]["s0_impacto"], 2),
        ("Tubo — n_y no impacto", TUBO["n_y_impacto"], J["tubo"]["n_y_impacto"], 2),
        ("Solda coquinho — τ no impacto [MPa]", SOLDAS["tau_coq_imp_MPa"], J["soldas"]["tau_coq_imp_MPa"], 2),
        ("Flanges 8× M12 — n_atrito (pico)", UNIOES["n_flange_atrito"], J["unioes"]["n_flange_atrito"], 2),
        ("1ª velocidade crítica Dunkerley [rpm]", DINAMICA["n_cr_dunk_rpm"], J["dinamica"]["n_cr_dunk_rpm"], 2),
    ]
    lin = [[n, round(a, c), b, "OK" if abs(round(a, c) - b) < 1e-9 else "!!"] for n, a, b, c in pares]
    Rp.h2("Folha de resultados — memorial × JSON", antes=220)
    Rp.tabela(["Valor", "Memorial", "JSON", "Situação"], lin, [8.2, 3.0, 3.0, 1.8],
              legenda="Valores do memorial conferidos com projeto_estrutural_desbastador_resultados.json")
    n_ok = sum(1 for v in CHK_DET if v[4]) + sum(1 for v in CONF if v[4]) + sum(1 for l in lin if l[-1] == "OK")
    n = len(CHK_DET) + len(CONF) + len(lin)
    Rp.nota("**%d de %d** verificações e conferências atendidas." % (n_ok, n), "ok" if n_ok == n else "nok")


def _fecho(Rp):
    Rp.h1("Pendências e ações recomendadas")
    Rp.lista(PENDENCIAS)
    Rp.h1("Limitações")
    Rp.lista([
        "Cálculo analítico de resistência dos materiais e normas de elementos de máquinas; não substitui análise por "
        "elementos finitos (FEA) das chapas laterais da carcaça nem ensaio destrutivo de impacto em campo.",
        "O choque em toco ou pedra (Caso 3) é modelado por desaceleração impulsiva uniforme de 0,04 s (sensibilidade de "
        "25 a 70 ms avaliada na Folha 9); impactos rígidos em rocha com duração inferior a 25 ms elevam proporcionalmente a "
        "tensão no pé da solda do coquinho.",
        "A rigidez do tubo central despreza a contribuição favorável dos 14 anéis externos e dos 5 discos suporte internos "
        "(hipótese conservadora para tensão, flambagem e velocidade crítica).",
        "A vida L_10h nominal (ISO 281) não aplica fator de contaminação a_ISO; em ambiente florestal com poeira abrasiva, "
        "a vedação labirinto/gaxeta dos cubos e a relubrificação periódica pela graxeira central são determinantes.",
    ])
    Rp.h1("Referências")
    Rp.lista([
        "BUDYNAS, R. G.; NISBETT, J. K. Shigley's Mechanical Engineering Design. 10th ed. McGraw-Hill (Caps. 5–11, Tab. A-20).",
        "NORTON, R. L. Projeto de Máquinas: Uma Abordagem Integrada. 4ª ed. Porto Alegre: Bookman.",
        "YOUNG, W. C.; BUDYNAS, R. G. Roark's Formulas for Stress and Strain. 7th ed. McGraw-Hill (Cap. 15).",
        "RAO, S. S. Vibrações Mecânicas. 4ª ed. São Paulo: Pearson Prentice Hall.",
        "SKF. Tapered roller bearing 32008 X — Datasheet técnico (C = 52,8/64,7 kN, C_0 = 71,0 kN, e = 0,37, Y = 1,6).",
        "ISO 281 (Rolamentos — vida L10), ISO 76 (s0), ISO 898-1 (Parafusos), ISO 21940-11 (Balanceamento G 16), DIN 6885 (Chavetas).",
        "AWS D1.1 (Structural Welding Code — Steel) e IIW — HOBBACHER, A. Recommendations for Fatigue Design of Welded Joints.",
    ])
    Rp.h1("Anexo A — Resumo de peças estruturais, materiais e torques", paisagem=True)
    Rp.tabela(
        ["Subconjunto", "Peça (CAD V4)", "Material", "Dimensão principal", "Requisito de fabricação / montagem"],
        [["Eixos", "Eixo esquerdo (acionamento)", "AISI 1045 trefilado", "Ø53,98 / Ø40,00 / Ø38,10 × 177 mm", "Raio r ≥ 1,5 mm nos ressaltos; assento Ø40 k6; porca SKF KM 8"],
         ["Eixos", "Eixo direito", "AISI 1045 trefilado", "Ø53,98 / Ø40,00 × 102 mm", "Raio r ≥ 1,5 mm; porca SKF KM 8 + arruela MB 8"],
         ["Mancais", "Rolamentos (4×)", "Aço rolamento", "SKF 32008 X (Ø40 × Ø68 × 19 mm)", "Par em arranjo O por cubo; cubo E fixo, cubo D flutuante"],
         ["Mancais", "Cubos + placas de fixação", "AISI 1020", "Ø93 × 98 mm; chapa 180 × 180 × 7,93 mm", "7× M16 cl. 8.8 por lado (torque 210 N·m + trava química)"],
         ["Tambor", "Tubo central + 14 anéis + 5 discos", "AISI 1020", "Ø203,2 × 3,0 × 717 mm; chapas 4,76 mm", "Balanceamento dinâmico final ISO 21940-11 G 16"],
         ["Tambor", "Flanges de extremidade (2×)", "AISI 1045 trefilado", "Ø170 × 4,76 mm · furo Ø53,98 mm", "Filete contínuo h = 6 mm no eixo; 8× M12 cl. 8.8 (85 N·m)"],
         ["Corte", "13× Coquinhos + 13× Dentes fixos", "Aço / metal duro", "Base 50 × 50 mm · Ø corte 390 mm", "Solda MIG ER70S-6 filete contínuo h = 6 mm (ISO 5817-C)"],
         ["Transmissão", "Chaveta da polia Ø160 mm", "AISI 1045", "7,93 × 7,93 × 50 mm", "Ajuste deslizante firme no rasgo; trava axial M6"],
         ["Carcaça", "Laterais e pinos de conexão (3×)", "AISI 1020", "Chapas 7,93 mm; pinos Ø30 × 104,2 mm", "Anéis elásticos DIN 471 Ø30; lubrificação nas buchas"]],
        [2.6, 4.8, 3.4, 5.4, 8.0], legenda="Resumo construtivo e torques de montagem", tam=14, status=False,
    )


_PROPRIOS = {k for k in globals() if not k.startswith("__")} - {"PASTA"}
