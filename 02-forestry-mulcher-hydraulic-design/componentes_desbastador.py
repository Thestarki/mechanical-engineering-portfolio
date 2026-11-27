"""Lista de componentes do circuito hidráulico do desbastador florestal 70 cm.

Fonte única usada pelo esquema ISO 1219-1 (esquema_hidraulico_desbastador_iso.py), pela planilha Excel
(lista_componentes_desbastador.py) e pelo Anexo A do memorial Word (memorial_desbastador.py), garantindo
numeração, descrição e dados idênticos em todos os entregáveis.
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
        "Chapa SAE 1020 3,0 mm; %s L úteis (%s L totais, relação %s× Q_P); defletor interno (2/3 altura), retorno mergulhado a 45° e bujão magnético"
        % (_f(te["V_tanque_util"]), _f(te["V_tanque_total"]), _f(te["tau_min"], 2)),
        ref="Fabricação própria")
    add("1.1", "Reservatório", "Bocal de enchimento com respiro filtrante", "3–10 µm",
        "Respiro anti-poeira com elemento filtrante de 3 a 10 µm para ambiente florestal",
        ref="MP Filtri / Hydac")
    add("1.2", "Reservatório", "Visor de nível com termômetro", "0–100 °C",
        "Visor óptico vertical com termômetro integrado na lateral do reservatório",
        ref="MP Filtri / Parker")
    add("1.3", "Reservatório", "Sensor de temperatura do óleo (TT1)",
        "%s/%s °C" % (_f(te["T_oil_max"]), _f(te["T_oil_max"] + 5)),
        "Alarme a %s °C (máximo contínuo) e parada de proteção a %s °C [adotado]"
        % (_f(te["T_oil_max"]), _f(te["T_oil_max"] + 5)),
        ref="Termostato / PT100")
    add("1.4", "Reservatório", "Tela de sucção (strainer)", "125 µm",
        "Tela metálica 125 µm sem by-pass, vazão nominal ≥ %s L/min, conexão 1-1/4\" BSP" % _f(2 * b["Q"]),
        ref="MP Filtri STR 100")
    add("2.0", "Acionamento", "Motor a combustão industrial",
        "%s hp · %s rpm" % (_f(mc["P_bruta_hp"]), _f(mc["n_rpm"])),
        "%s kW brutos (%s kW contínuos adotando fator %s a %s rpm); consumo máximo da bomba no trabalho: %s kW"
        % (_f(mc["P_bruta_kW"], 2), _f(mc["P_cont_kW"], 2), _f(mc["fator_cont"], 2), _f(mc["n_rpm"]), _f(R["casos"]["corte continuo"]["P_motor"], 2)),
        ref="Vanguard 23 HP / Honda GX690")
    add("2.1", "Acionamento", "Acoplamento elástico + campana SAE-A", "i = 1,00",
        "Acoplamento de garras 98 ShA + campana SAE-A 2 furos; absorve desalinhamentos e choques torcionais",
        ref="KTR Rotex 24/28")
    add("3.0", "Bomba", "Bomba de engrenagens externas Gr. 2",
        "%s cm³ · %s L/min" % (_f(b["VD"], 1), _f(b["Q"], 1)),
        "Deslocamento %s cm³/rev a %s rpm (%s L/min reais); pressão contínua ≥ 210 bar; flange SAE-A 2 furos"
        % (_f(b["VD"], 1), _f(b["n_rpm"]), _f(b["Q"], 1)),
        ref="Rexroth AZPF-1X-011 / Casappa PLP20.11,2")
    add("4.0", "Controle", "Válvula de alívio principal pilotada", "%s bar" % _f(aj["alivio_principal"]),
        "Calibrada em %s bar (+%s %% acima de %s bar nominais); protege bomba e motor térmico contra sobrepressão"
        % (_f(aj["alivio_principal"]), _f(100 * (aj["alivio_principal"] / b["p_trab"] - 1)), _f(b["p_trab"])),
        ref="Integrada PVG 32 / Sun RPCC")
    add("5.0", "Controle", "Comando 4/3 centro motor proporcional", "PVG 32 · Y1",
        "Carretel centro motor (A, B → T no neutro); acionamento proporcional 12/24 V (Y1) com rampa suave de partida (%s s)"
        % _f(R["dinamica"]["t_rampa_cmd"], 1),
        ref="Danfoss PVG 32 (PVB + PVEA/PVES)")
    add("6.0", "Manifold corte", "Bloco manifold de proteção do rolo", "montado no motor",
        "Bloco dedicado acoplado próximo ao motor contendo 6.1 e 6.2; portas P, T, A, B e tomada M2",
        ref="Bloco aço/alumínio dedicado")
    add("6.1", "Manifold corte", "Válvula anti-cavitação / roda-livre (B → A)", "%s bar" % _f(aj["anticavitacao"], 1),
        "Retenção de baixa abertura (%s bar, ≥ 60 L/min): recircula óleo em malha local na parada inercial (%s kJ)"
        % (_f(aj["anticavitacao"], 1), _f(ro["E_kin_kJ"], 2)),
        ref="Sun Hydraulics CXFA")
    add("6.2", "Manifold corte", "Válvula de alívio de choque cross-port (A → B)", "%s bar" % _f(aj["choque_cross"], 0),
        "Alívio de resposta rápida em %s bar: limita picos em impacto súbito (stall em toco ou pedra)" % _f(aj["choque_cross"]),
        ref="Sun Hydraulics RPEC")
    add("7.0", "Implemento", "Motor hidráulico de engrenagens Gr. 2 (dreno L)",
        "%s cm³ · %s rpm" % (_f(m["VD"], 1), _f(m["n_motor"])),
        "%s cm³/rev, %s rpm, Δp útil %s bar, dreno externo L direto ao tanque (≤ %s bar); flange SAE-A 2 furos com mancal frontal reforçado (F_r = %s N)"
        % (_f(m["VD"], 1), _f(m["n_motor"]), _f(m["dp_util"], 1), _f(aj["dreno_max"], 1), _f(tr["F_radial_cont"], 0)),
        ref="Rexroth AZMF-1X-014 / Casappa PLM20.14")
    add("7.1", "Transmissão", "Conjunto polias e correias em V",
        "Ø%s → Ø%s · i=%s" % (_f(tr["D_motora"]), _f(tr["D_movida"]), _f(tr["i_red"], 2)),
        "Polia motora Ø%s mm → movida Ø%s mm (redução i = %s); 2× perfil BX ou 3× 3VX; atende Ø mín. de norma (≥ 125 mm)"
        % (_f(tr["D_motora"]), _f(tr["D_movida"]), _f(tr["i_red"], 3)),
        ref="Polias GG25 + Correias Gates BX/3VX")
    add("7.2", "Implemento", "Tambor florestal 70 cm (13 dentes fixos)",
        "Ø%s · %s rpm" % (_f(ro["D_corte_mm"]), _f(ro["n_rolo"])),
        "Massa rotativa %s kg, inércia J = %s kg·m², velocidade de ponta %s m/s, energia cinética %s kJ; mancais SKF 32008 X"
        % (_f(ro["massa_kg"], 1), _f(ro["J_kgm2"], 4), _f(ro["v_ponta_ms"], 1), _f(ro["E_kin_kJ"], 2)),
        ref="Conjunto CAD V4")
    add("8.0", "Retorno", "Trocador de calor ar-óleo 12/24 VDC",
        "≥ %s kW/K" % _f(te["P01_spec"], 3),
        "Capacidade mínima %s kW @ ΔT = %s K (%s W/°C, fator poeira %s×); mantém T_óleo ≤ %s °C em T_amb = %s °C"
        % (_f(te["Q_cooler_spec"], 2), _f(te["dT_proj"]), _f(te["P01_spec"] * 1000), _f(te["fator_poeira"], 2),
           _f(te["T_oil_max"]), _f(te["T_amb"])),
        ref="ASA Hydraulik / Emmegi / Bowman")
    add("8.1", "Retorno", "Retenção de by-pass do trocador", "%s bar" % _f(aj["bypass_cooler"], 1),
        "Protege a colmeia do trocador contra sobrepressão na partida a frio (alta viscosidade)",
        ref="Integrada ao trocador / externa")
    add("9.0", "Retorno", "Filtro de retorno em tanque com indicador",
        "%s L/min · 10 µm" % _f(fi["Q_nom"]),
        "%s; by-pass %s bar; indicador de saturação %s bar; meta de limpeza ISO 4406 ≤ %s"
        % (fi["beta"], _f(fi["bypass"], 1), _f(fi["indicador"], 1), fi["iso_4406"]),
        ref="MP Filtri MPF 100 / Hydac RFM")
    add("M1 / M2", "Instrumentação", "Manômetros 0–250 bar + tomadas Minimess", "M16×2",
        "M1 na saída da bomba (calibração de 4.0) e M2 na entrada do motor (calibração de 6.2)", qtd=2,
        ref="Wika / Parker SensoControl")
    add("FL", "Fluido", "Óleo hidráulico mineral HVLP ISO VG 46", "%s L" % _f(te["V_oleo_carga"]),
        "DIN 51524-3, IV ≥ 140; carga inicial de %s L (%s L tanque + ~5 L linhas e trocador)"
        % (_f(te["V_oleo_carga"]), _f(te["V_tanque_util"])), qtd=int(round(te["V_oleo_carga"])),
        ref="Shell Tellus S2 VX 46 / Mobil DTE 10")
    return L
