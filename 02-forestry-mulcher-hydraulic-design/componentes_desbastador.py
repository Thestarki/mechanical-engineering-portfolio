"""Lista de componentes do circuito hidráulico do desbastador florestal 70 cm (Rev. 2).

Fonte única usada pelo esquema ISO 1219-1 (esquema_hidraulico_desbastador_iso.py), pela planilha Excel
(lista_componentes_desbastador.py) e pelo Anexo A do memorial Word (memorial_desbastador.py), garantindo
numeração, códigos comerciais reais e dados idênticos em todos os entregáveis.
Os valores vêm de projeto_hidraulico_desbastador_resultados.json, gerado por projeto_hidraulico_desbastador.ipynb.
"""
import json
from pathlib import Path

PASTA = Path(__file__).resolve().parent
ARQ_JSON = PASTA / "projeto_hidraulico_desbastador_resultados.json"


def carregar():
    return json.loads(ARQ_JSON.read_text(encoding="utf-8"))


def _f(x, n=0):
    s = ("%." + str(n) + "f") % x
    return s.replace(".", ",")


def pvg32_modulos():
    """Configuração completa Danfoss PVG 32 + PVE Series 4 (Cat. 520L0344 & BC152886484010)."""
    return [
        {"pos": "5.1", "modulo": "PVP — Entrada open-centre c/ piloto PVE e porta PVPX",
         "codigo": "157B5012", "portas": "P=G1/2, T=G3/4, LS/M=G1/4", "qtd": 1, "cat": "Danfoss 520L0344 p.26",
         "justificativa": "Obrigatório para bomba fixa (11,3 cm³); inclui alívio principal (190 bar), redutora piloto PVE (13,5 bar) e cavidade PVPX."},
        {"pos": "5.2", "modulo": "PVPX — Válvula elétrica de descarga LS (NO — fail-safe)",
         "codigo": "157B4236 (12 VDC)", "portas": "Montada no PVP", "qtd": 1, "cat": "Danfoss 520L0344 p.13, 35",
         "justificativa": "Normalmente aberta: corte elétrico/emergência/TT1 alivia LS ao tanque em < 0,3 s e derruba a linha P para standby."},
        {"pos": "5.3", "modulo": "PVB — Módulo básico compensado amortecido + LSA/B + aloj. PVLP",
         "codigo": "157B6238", "portas": "A/B = G1/2", "qtd": 1, "cat": "Danfoss 520L0344 p.7, 30",
         "justificativa": "Compensador amortecido para alta inércia; rampa proporcional independente de carga, modular p/ futuras seções e LSA/B de baixo calor."},
        {"pos": "5.4", "modulo": "PVBS — Carretel FC padrão, tam. D (65 L/min), centro aberto estrang.",
         "codigo": "157B7123", "portas": "Interno PVB c/ shuttle", "qtd": 1, "cat": "Danfoss 520L0344 p.43, 67",
         "justificativa": "Tam. D reduz Δp (B→T) de 4,5 para 2,2 bar @ 32,5 L/min vs tam. C (157B7122), economizando 0,13 kW contínuos no óleo."},
        {"pos": "5.5", "modulo": "PVLP — Válvulas de choque e sucção backup (portas A e B — 230 bar)",
         "codigo": "157B2230", "portas": "Cavidades A e B do PVB", "qtd": 2, "cat": "Danfoss 520L0344 p.33, 44",
         "justificativa": "Redundância secundária no bloco acima do cross-port do motor (215 bar) e abaixo do pico do motor (250 bar)."},
        {"pos": "5.6", "modulo": "PVEH — Atuador proporcional eletro-hidráulico, erro ativo, Deutsch IP67",
         "codigo": "157B4092", "portas": "Deutsch 4 pinos · 11–32 VDC", "qtd": 1, "cat": "Danfoss PVE p.16, 33, 47",
         "justificativa": "Monitoramento ativo (desliga ponte em 500 ms), IP67 florestal, 11–32 VDC; permite rampa de 5,0 s (PVEO-R só dá 0,35 s)."},
        {"pos": "5.7", "modulo": "Cabo elétrico Deutsch 4 pinos (4 m, resistente a óleo)",
         "codigo": "11007498", "portas": "DT06-4S (4 m)", "qtd": 1, "cat": "Danfoss PVE p.49",
         "justificativa": "Chicote original selado IP67 resistente a óleo mineral e vibração."},
        {"pos": "5.8", "modulo": "PVM — Acionamento mecânico c/ parafusos limitadores individuais A/B",
         "codigo": "157B3171", "portas": "Alavanca 22,5°", "qtd": 1, "cat": "Danfoss 520L0344 p.31",
         "justificativa": "Obrigatório no lado oposto ao PVE; permite ajuste fino mecânico da vazão máxima e testes em bancada."},
        {"pos": "5.9", "modulo": "PVS — Placa final sem conexões (até 300 bar contínuos)",
         "codigo": "157B2000", "portas": "Sem portas", "qtd": 1, "cat": "Danfoss 520L0344 p.34",
         "justificativa": "Suporta 300 bar contínuos (folga de 100 bar sobre abertura plena do PVP em 200 bar)."},
        {"pos": "5.10", "modulo": "PVAS — Kit de montagem (tirantes + vedações para 1 PVB)",
         "codigo": "157B8001", "portas": "1 seção PVB", "qtd": 1, "cat": "Danfoss 520L0344 p.34",
         "justificativa": "Fechamento estrutural do bloco PVP + 1× PVB + PVS (0,15 kg)."},
    ]


def conexoes_parker():
    """Conexões elastoméricas Parker Seal-Lok ORFS / BSPP-ED e diagnóstico (Cat. 4300 p. A15, L5)."""
    return [
        {"local": "PVG 32 porta P (G1/2) → Mangueira -10", "codigo": "10F42EDMLO", "tipo": "ORFS 5/8\" × BSPP-ED G1/2",
         "p_din_bar": 414, "qtd": 1, "cat": "Parker Cat. 4300 p.A15", "justificativa": "Vedação elastomérica dupla (face plana + ED) contra vibração."},
        {"local": "PVG 32 porta A (G1/2) → Mangueira pressão -10", "codigo": "10F42EDMLO", "tipo": "ORFS 5/8\" × BSPP-ED G1/2",
         "p_din_bar": 414, "qtd": 1, "cat": "Parker Cat. 4300 p.A15", "justificativa": "Elimina vazamentos de rosca cônica NPT/BSPT na porta de trabalho A."},
        {"local": "PVG 32 porta B (G1/2) → Mangueira retorno -12", "codigo": "12-8F42EDMLO", "tipo": "ORFS 3/4\" × BSPP-ED G1/2",
         "p_din_bar": 414, "qtd": 1, "cat": "Parker Cat. 4300 p.A15", "justificativa": "Transição direta ORFS -12 × BSPP-ED G1/2 para a mangueira de retorno 3/4\"."},
        {"local": "PVG 32 porta T (G3/4) → Mangueira retorno -12", "codigo": "12F42EDMLO", "tipo": "ORFS 3/4\" × BSPP-ED G3/4",
         "p_din_bar": 414, "qtd": 1, "cat": "Parker Cat. 4300 p.A15", "justificativa": "Baixa perda de carga na linha de retorno principal."},
        {"local": "Motor porta L / Tanque (G3/8) → Dreno -6", "codigo": "6-6F42EDMLO", "tipo": "ORFS 3/8\" × BSPP-ED G3/8",
         "p_din_bar": 634, "qtd": 2, "cat": "Parker Cat. 4300 p.A15", "justificativa": "Linha de dreno dedicada livre de vazamento sob vibração."},
        {"local": "Tomada M/LS no módulo PVP (G1/4)", "codigo": "4-4F42EDMLO", "tipo": "ORFS 1/4\" × BSPP-ED G1/4",
         "p_din_bar": 634, "qtd": 1, "cat": "Parker Cat. 4300 p.A15", "justificativa": "Acesso rápido à pressão da bomba e sinal LS no comissionamento."},
        {"local": "Tomadas de diagnóstico M1 (bomba) e M2 (motor)", "codigo": "10-4 LOHL6G5TP + EMA3", "tipo": "Tê ORFS -10 c/ porta SAE-4 + bico EMA3",
         "p_din_bar": 414, "qtd": 2, "cat": "Parker Cat. 4300 p.L5", "justificativa": "Requisito ISO 4413 para calibração de alívio (190 bar) e choque (215 bar)."},
    ]


def componentes(R):
    """Lista de dicts: item, grupo, descricao, dado (curto, vai no desenho), espec (completa), qtd, ref."""
    mc = R["motor_comb"]
    b = R["bomba"]
    m = R["motor_hid"]
    tr = R["transmissao"]
    ro = R["rotor"]
    aj = R["ajustes"]
    te = R["termico"]
    fi = R["filtro"]
    L = []

    def add(item, grupo, descricao, dado, espec, qtd=1, ref=""):
        L.append(dict(item=item, grupo=grupo, descricao=descricao, dado=dado, espec=espec, qtd=qtd, ref=ref))

    add("1.0", "Reservatório", "Reservatório de óleo hidráulico",
        "%s L (%s L tot.)" % (_f(te["V_tanque_util"]), _f(te["V_tanque_total"])),
        "Chapa SAE 1020 3,0 mm; %s L úteis (%s L totais, residência %s min); chicana interna (2/3 altura), retorno mergulhado a 45° e bujão magnético"
        % (_f(te["V_tanque_util"]), _f(te["V_tanque_total"]), _f(te["tau_min"], 2)),
        ref="Fabricação própria")
    add("1.1", "Reservatório", "Bocal de enchimento com respiro filtrante", "3–10 µm",
        "Respiro anti-poeira com elemento filtrante de 3 a 10 µm para ambiente florestal",
        ref="MP Filtri TA80B10A001P01")
    add("1.2", "Reservatório", "Visor de nível com termômetro", "0–100 °C",
        "Visor óptico vertical com termômetro integrado na lateral do reservatório",
        ref="MP Filtri LVA 20 T")
    add("1.3", "Reservatório", "Sensor de temperatura do óleo (TT1)",
        "%s/%s °C" % (_f(te["T_oil_max"]), _f(te["T_oil_max"] + 5)),
        "Alarme a %s °C (máximo contínuo) e corte automático a %s °C desenergizando PVPX (5.2) — protege contra stall prolongado (169 s)"
        % (_f(te["T_oil_max"]), _f(te["T_oil_max"] + 5)),
        ref="Hydac ETS 386 / PT100")
    add("1.4", "Reservatório", "Tela de sucção (strainer)", "90 µm",
        "Tela metálica 90 µm (faixa normativa 60–125 µm) sem by-pass, vazão nominal ≥ %s L/min, conexão 1-1/4\" BSP (partida a frio 10 °C: p_in = 0,882 bar abs)" % _f(2 * b["Q"]),
        ref="MP Filtri STR 100 3 S G1 M90")
    add("2.0", "Acionamento", "Motor a combustão industrial",
        "%s hp · %s rpm" % (_f(mc["P_bruta_hp"]), _f(mc["n_rpm"])),
        "%s kW brutos (%s kW contínuos com fator %s a %s rpm); demanda contínua (170 bar): %s kW (18,4 %% reserva); abertura plena alívio (200 bar): 14,20 kW"
        % (_f(mc["P_bruta_kW"], 2), _f(mc["P_cont_kW"], 2), _f(mc["fator_cont"], 2), _f(mc["n_rpm"]), _f(R["casos"]["corte continuo"]["P_motor"], 2)),
        ref="Briggs & Stratton 24,0 HP (curva SAE J1940)")
    add("2.1", "Acionamento", "Acoplamento elástico + campana SAE-A", "i = 1,00",
        "Acoplamento de garras 98 ShA + campana SAE-A 2 furos; absorve desalinhamentos e picos torcionais",
        ref="KTR Rotex 24/28 (98 ShA)")
    add("3.0", "Bomba", "Bomba de engrenagens externas Gr. 2",
        "%s cm³ · %s L/min" % (_f(b["VD"], 1), _f(b["Q"], 1)),
        "Deslocamento %s cm³/rev a %s rpm (%s L/min reais); pressão contínua ≥ 210 bar; flange SAE-A 2 furos"
        % (_f(b["VD"], 1), _f(b["n_rpm"]), _f(b["Q"], 1)),
        ref="Casappa PLP20.11,2 / Rexroth AZPF-1X-011")
    add("4.0", "Controle", "Alívio principal pilotado (no PVP 157B5012)", "%s bar" % _f(aj["alivio_principal"]),
        "Integrado no PVP 157B5012: início em %s bar (+11,8 %% sobre %s bar), abertura plena em 200 bar (+10 bar, Cat. p.36); protege motor térmico sem stall"
        % (_f(aj["alivio_principal"]), _f(b["p_trab"])),
        ref="Danfoss PVP 157B5012 (integrada)")
    add("5.0", "Controle", "Comando proporcional 4/3 (Danfoss PVG 32)", "PVG 32 · PVEH/PVPX",
        "Bloco completo (ver aba PVG 32): PVP 157B5012 + PVPX 157B4236 (12 VDC NO) + PVB 157B6238 (comp. amort. + LSA/B) + Carretel D 157B7123 + 2× PVLP 157B2230 (230 bar) + PVEH 157B4092 (IP67) + PVM 157B3171 + PVS 157B2000 + PVAS 157B8001",
        ref="Danfoss PVG 32 (10 códigos na aba PVG 32)")
    add("6.0", "Manifold corte", "Bloco manifold de proteção do rolo", "montado no motor",
        "Bloco dedicado acoplado direto nas portas do motor contendo 6.1 e 6.2; obrigatório porque carretel aberto do PVG 32 é estrangulado (~110 bar @ 35 L/min, Cat. p.43)",
        ref="Bloco aço/alumínio dedicado (cavidades Sun)")
    add("6.1", "Manifold corte", "Válvula anti-cavitação / roda-livre (B → A)", "%s bar" % _f(aj["anticavitacao"], 2),
        "Retenção de baixa abertura (%s bar, ≥ 60 L/min): recircula óleo em malha local na parada inercial (%s kJ), garantindo p_suc = 0,89 bar abs mesmo com motor desligado (Q_P=0) e 2,36 bar abs em standby"
        % (_f(aj["anticavitacao"], 2), _f(ro["E_kin_kJ"], 2)),
        ref="Sun Hydraulics CXFA-XBN")
    add("6.2", "Manifold corte", "Válvula de alívio de choque cross-port (A → B)", "%s bar" % _f(aj["choque_cross"], 0),
        "Alívio de resposta rápida em %s bar (+15 bar acima de abertura plena PVP e 35 bar abaixo de 250 bar pico do motor)" % _f(aj["choque_cross"]),
        ref="Sun Hydraulics RPEC-LAN")
    add("7.0", "Implemento", "Motor hidráulico de engrenagens Gr. 2 (dreno L)",
        "%s cm³ · %s rpm" % (_f(m["VD"], 1), _f(m["n_motor"])),
        "%s cm³/rev, %s rpm (@ 33,65 L/min úteis), Δp útil %s bar, dreno externo L direto ao tanque (≤ %s bar); obrigatório mancal frontal reforçado (outboard bearing p/ F_r = %s N)"
        % (_f(m["VD"], 1), _f(m["n_motor"]), _f(m["dp_util"], 1), _f(aj["dreno_max"], 1), _f(tr["F_radial_cont"], 0)),
        ref="Casappa PLM20.14 / Rexroth AZMF-1X-014 (outboard)")
    add("7.1", "Transmissão", "Conjunto polias e correias em V",
        "Ø%s → Ø%s · i=%s" % (_f(tr["D_motora"]), _f(tr["D_movida"]), _f(tr["i_red"], 2)),
        "Polia motora Ø%s mm → movida Ø%s mm (redução i = %s); 2× perfil BX ou 3× 3VX; respeita Ø mín. 125 mm (perfil B)"
        % (_f(tr["D_motora"]), _f(tr["D_movida"]), _f(tr["i_red"], 3)),
        ref="Polias GG25 + Correias Gates BX/3VX")
    add("7.2", "Implemento", "Tambor florestal 70 cm (13 dentes fixos)",
        "Ø%s · %s rpm" % (_f(ro["D_corte_mm"]), _f(ro["n_rolo"])),
        "Massa rotativa %s kg, inércia J = %s kg·m², velocidade de ponta %s m/s, energia cinética %s kJ; mancais SKF 32008 X"
        % (_f(ro["massa_kg"], 1), _f(ro["J_kgm2"], 4), _f(ro["v_ponta_ms"], 1), _f(ro["E_kin_kJ"], 2)),
        ref="Conjunto CAD V4")
    add("8.0", "Retorno", "Trocador de calor ar-óleo 12 VDC (IP68)",
        "0,280 kW/K (≥ %s)" % _f(te["P01_spec"], 3),
        "Upgrade Rev. 2 para absorver perdas reais PVG 32 (4,74 kW): capacidade ≥ %s kW @ ΔT = 25 K (fator poeira 1,25×); 12 VDC (18,6 A, IP68); T_eq = 51,1 °C limpo / 54,8 °C sujo (poeira 1,25×)"
        % _f(te["Q_cooler_spec"], 2),
        ref="ASA Hydraulik ASA 0177 (ASA0177AD01 · 12 VDC)")
    add("8.1", "Retorno", "Retenção de by-pass do trocador", "%s bar" % _f(aj["bypass_cooler"], 1),
        "Protege a colmeia do trocador contra sobrepressão na partida a frio (10 °C, 230 cSt)",
        ref="Integrada ASA 0177 / Sun CXDA-XCN")
    add("9.0", "Retorno", "Filtro de retorno em tanque com indicador",
        "%s L/min · 10 µm" % _f(fi["Q_nom"]),
        "%s; by-pass %s bar; indicador %s bar; atende limpeza ISO 4406 ≤ %s exigida pelo atuador Danfoss PVE (Cat. PVE p.32)"
        % (fi["beta"], _f(fi["bypass"], 1), _f(fi["indicador"], 1), fi["iso_4406"]),
        ref="MP Filtri MPF 100 2 A G2 A10 H B P01")
    add("M1 / M2", "Instrumentação", "Tomadas diagnóstico ORFS + manômetros 0–250 bar", "Parker EMA3",
        "Tê diagnóstico Parker 10-4 LOHL6G5TP + bico EMA3 em M1 (saída bomba) e M2 (entrada motor) + conexões Seal-Lok F42EDMLO (ver aba Parker)", qtd=2,
        ref="Parker 10-4 LOHL6G5TP + EMA3 / Wika")
    add("FL", "Fluido", "Óleo hidráulico mineral HVLP ISO VG 46", "%s L" % _f(te["V_oleo_carga"]),
        "DIN 51524-3, IV ≥ 140; carga inicial de %s L (%s L tanque + ~5 L linhas e trocador)"
        % (_f(te["V_oleo_carga"]), _f(te["V_tanque_util"])), qtd=int(round(te["V_oleo_carga"])),
        ref="Shell Tellus S2 VX 46 / Mobil DTE 10")
    return L
