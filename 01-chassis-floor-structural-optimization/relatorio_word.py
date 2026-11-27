"""Classe Relatorio e funções de equação (OMML) para os documentos Word do projeto.

Gerador de memoriais técnicos em Word com equações nativas Office Math (OMML).
"""
# ---------------------------------------------------------------- funções do relatório Word
# O relatório é montado SOBRE o arquivo "Folhas de Calculo - Forcas no Robo - Template.docx" (estilos, numeração,
# rodapé e página): o corpo do template é apagado e cada Folha é escrita no mesmo formato dele — título "Folha N",
# linha de identificação, descrição, "Equações" (blocos com legenda e etiqueta [N.m]) e "Folha de resultados"
# (Nome | Símbolo | valores | Unidade | Origem). As equações são objetos nativos do Word (OMML).
import contextlib
import copy
import datetime
import io
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm
from lxml import etree

_VERDE, _VERDE2, _CINZA, _CINZA2 = "375623", "243F17", "595959", "8C8C8C"
_CAB, _VALOR, _BORDA = "C6E0B4", "EEF6E8", "A6A6A6"
_OK = ("E2EFDA", "006100")
_NOK = ("FFC7CE", "9C0006")
_NOTA = ("FFF2CC", "7F6000")
_SELO = {"ADAPTADA": ("FFF2CC", "7F6000"), "CORRIGIDA": ("FFC7CE", "9C0006"), "COMPLEMENTAR": ("FBE5D6", "843C0C")}
_MNS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
_LARG = 9638                              # largura útil da página do template [twip]
QUEBRA = "⁣quebra"                   # separa duas equações escritas na mesma lista: cada uma vai para sua linha
_NUMERICO = re.compile(r"[+\-−]?\d[\d.]*(\s*(/|a|×)\s*[+\-−]?\d[\d.]*)*")


# ================================================================ equações (Office Math, OMML)
def _m(tag):
    return "{%s}%s" % (_MNS, tag)


def _el(tag, *filhos):
    e = etree.Element(_m(tag))
    for f in filhos:
        if f is not None:
            e.append(f)
    return e


def _run(txt, normal=False):
    r = etree.Element(_m("r"))
    if normal:
        rp = etree.SubElement(r, _m("rPr"))
        etree.SubElement(rp, _m("sty")).set(_m("val"), "p")
    t = etree.SubElement(r, _m("t"))
    t.text = txt
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    return r


def _itens(x):
    if x is None:
        return []
    if isinstance(x, (list, tuple)):
        out = []
        for y in x:
            out += _itens(y)
        return out
    if isinstance(x, str):
        return [_run(x)]
    return [copy.deepcopy(x)]


def _arg(tag, x):
    e = etree.Element(_m(tag))
    for i in _itens(x):
        e.append(i)
    return e


def N(txt):
    """Texto reto dentro da equação (nomes de função, palavras, unidades)."""
    return _run(txt, normal=True)


def frac(num, den):
    return _el("f", _arg("num", num), _arg("den", den))


def sub(base, s):
    return _el("sSub", _arg("e", base), _arg("sub", s))


def sup(base, p):
    return _el("sSup", _arg("e", base), _arg("sup", p))


def subsup(base, s, p):
    return _el("sSubSup", _arg("e", base), _arg("sub", s), _arg("sup", p))


def raiz(x):
    pr = _el("radPr")
    etree.SubElement(pr, _m("degHide")).set(_m("val"), "1")
    return _el("rad", pr, _el("deg"), _arg("e", x))


def par(x, ini="(", fim=")"):
    pr = _el("dPr")
    etree.SubElement(pr, _m("begChr")).set(_m("val"), ini)
    etree.SubElement(pr, _m("endChr")).set(_m("val"), fim)
    return _el("d", pr, _arg("e", x))


def func(nome, x):
    return _el("func", _el("fName", N(nome)), _arg("e", x))


def soma(abaixo, corpo, simbolo="∑"):
    pr = _el("naryPr")
    etree.SubElement(pr, _m("chr")).set(_m("val"), simbolo)
    etree.SubElement(pr, _m("limLoc")).set(_m("val"), "undOvr")
    etree.SubElement(pr, _m("supHide")).set(_m("val"), "1")
    if not abaixo:
        etree.SubElement(pr, _m("subHide")).set(_m("val"), "1")
    return _el("nary", pr, _arg("sub", abaixo or []), _el("sup"), _arg("e", corpo))


def _omath(itens, tam=None):
    o = _arg("oMath", itens)
    if tam:                                   # tamanho da fonte de todos os m:r (meio-pontos)
        for r in o.iter(_m("r")):
            rpr = r.find(qn("w:rPr"))
            if rpr is None:
                rpr = OxmlElement("w:rPr")
                t = r.find(_m("t"))
                t.addprevious(rpr)
            for k in ("w:sz", "w:szCs"):
                e = OxmlElement(k)
                e.set(qn("w:val"), str(tam))
                rpr.append(e)
    return o


# ================================================================ XML auxiliar
def _p_fmt(p, depois=None, antes=None, linha=None, alinhar=None, manter=False):
    pPr = p._p.get_or_add_pPr()
    if manter:
        pPr.append(OxmlElement("w:keepNext"))
    if depois is not None or antes is not None or linha is not None:
        sp = OxmlElement("w:spacing")
        if depois is not None:
            sp.set(qn("w:after"), str(depois))
        if antes is not None:
            sp.set(qn("w:before"), str(antes))
        if linha is not None:
            sp.set(qn("w:line"), str(linha))
        pPr.append(sp)
    if alinhar:
        jc = OxmlElement("w:jc")
        jc.set(qn("w:val"), alinhar)
        pPr.append(jc)


def _r(p, txt, tam=20, negrito=False, italico=False, cor=None, fill=None):
    r = p.add_run(txt)
    rPr = r._r.get_or_add_rPr()
    if negrito:
        rPr.append(OxmlElement("w:b"))
    if italico:
        rPr.append(OxmlElement("w:i"))
    if cor:
        c = OxmlElement("w:color")
        c.set(qn("w:val"), cor)
        rPr.append(c)
    for k in ("w:sz", "w:szCs"):
        e = OxmlElement(k)
        e.set(qn("w:val"), str(tam))
        rPr.append(e)
    if fill:
        s = OxmlElement("w:shd")
        s.set(qn("w:val"), "clear")
        s.set(qn("w:color"), "auto")
        s.set(qn("w:fill"), fill)
        rPr.append(s)
    return r


def _texto_rico(p, txt, tam=20, cor=None, italico=False):
    """**negrito** dentro do texto."""
    for i, pedaco in enumerate(re.split(r"\*\*", txt)):
        if pedaco:
            _r(p, pedaco, tam=tam, negrito=(i % 2 == 1), cor=cor, italico=italico)


def _tabela_xml(doc, linhas, colunas, larguras, bordas=True):
    """Tabela vazia com larguras fixas (twip) e bordas cinza do template."""
    t = doc.add_table(rows=linhas, cols=colunas)
    tbl = t._tbl
    tblPr = tbl.tblPr
    for e in list(tblPr):
        if e.tag in (qn("w:tblStyle"), qn("w:tblW"), qn("w:tblLook")):
            tblPr.remove(e)
    w = OxmlElement("w:tblW")
    w.set(qn("w:type"), "dxa")
    w.set(qn("w:w"), str(sum(larguras)))
    tblPr.append(w)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)
    b = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + lado)
        e.set(qn("w:val"), "single" if bordas else "none")
        e.set(qn("w:sz"), "4" if bordas else "0")
        e.set(qn("w:color"), _BORDA if bordas else "auto")
        b.append(e)
    tblPr.append(b)
    grid = tbl.tblGrid
    for gc, lw in zip(grid.findall(qn("w:gridCol")), larguras):
        gc.set(qn("w:w"), str(lw))
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        for c, lw in zip(row.cells, larguras):
            tcPr = c._tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.append(tcW)
            tcW.set(qn("w:type"), "dxa")
            tcW.set(qn("w:w"), str(lw))
            mar = OxmlElement("w:tcMar")
            for lado, v in (("top", 40), ("left", 90), ("bottom", 40), ("right", 90)):
                e = OxmlElement("w:" + lado)
                e.set(qn("w:w"), str(v if bordas else (0 if lado != "right" else 60)))
                e.set(qn("w:type"), "dxa")
                mar.append(e)
            tcPr.append(mar)
            va = OxmlElement("w:vAlign")
            va.set(qn("w:val"), "center")
            tcPr.append(va)
    return t


def _fundo(c, fill):
    tcPr = c._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear")
    s.set(qn("w:color"), "auto")
    s.set(qn("w:fill"), fill)
    va = tcPr.find(qn("w:vAlign"))
    (va.addprevious(s) if va is not None else tcPr.append(s))


def _cab_linha(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def _altura(row, tw=330):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement("w:trHeight")
    h.set(qn("w:val"), str(tw))
    h.set(qn("w:hRule"), "atLeast")
    trPr.append(h)


def _campo(par, instrucao, texto=""):
    for tipo, conteudo in (("begin", None), (None, instrucao), ("separate", None), (None, None), ("end", None)):
        r = par.add_run()
        if tipo:
            f = OxmlElement("w:fldChar")
            f.set(qn("w:fldCharType"), tipo)
            r._r.append(f)
        elif conteudo:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = conteudo
            r._r.append(it)
        else:
            r.text = texto


def _fmt_num(v):
    """Número com vírgula decimal e 3 a 4 algarismos significativos."""
    if v is None:
        return "—"
    if isinstance(v, bool):
        return "sim" if v else "não"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        if v != v:
            return "—"
        a = abs(v)
        if a < 1e-9:
            return "0"
        if a >= 1e5 or a < 1e-3:
            m, e = ("%.2e" % v).split("e")
            return "%s·10^%d" % (m.replace(".", ","), int(e))
        casas = 0 if a >= 100 else (1 if a >= 10 else (2 if a >= 1 else 3))
        return ("%.*f" % (casas, v)).replace(".", ",")
    s = str(v)
    return s.replace(".", ",") if _NUMERICO.fullmatch(s.strip()) else s


# ================================================================ relatório
class Relatorio:
    """Relatório montado sobre o template das Folhas de Cálculo."""

    def __init__(self, modelo, rodape, cabecalho):
        modelo = Path(modelo)
        if not modelo.exists():
            raise FileNotFoundError(f"Template do relatório não encontrado: {modelo}")
        self.doc = Document(str(modelo))
        corpo = self.doc.element.body
        self._num_lista = None
        for p in corpo.iter(qn("w:p")):              # numeração de marcadores do template
            n = p.find(".//" + qn("w:numId"))
            if n is not None:
                self._num_lista = n.get(qn("w:val"))
                break
        for e in list(corpo):
            if e.tag != qn("w:sectPr"):
                corpo.remove(e)
        self.n_fig = self.n_tab = 0
        self.folha_atual = None
        self.n_eq = 0
        self.rodape = rodape
        sec = self.doc.sections[0]
        for t in sec.footer._element.iter(qn("w:t")):   # rodapé: troca o nome do documento, mantém "Página X de Y"
            if t.text and "Folhas de cálculo" in t.text:
                t.text = rodape
        self._rodape_xml = [copy.deepcopy(e) for e in sec.footer._element]
        self._cabecalho(sec, cabecalho)
        st = self.doc.settings.element
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        st.append(uf)

    # ------------------------------------------------------------ páginas e seções
    def _cabecalho(self, sec, txt):
        """Cabeçalho próprio da seção, no formato do template (centralizado, cinza, filete embaixo)."""
        if not sec.header.is_linked_to_previous:
            sec.header.is_linked_to_previous = True       # solta a referência herdada
        sec.header.is_linked_to_previous = False          # cria um cabeçalho novo só desta seção
        hdr = sec.header._element
        for p in list(hdr.findall(qn("w:p"))):
            hdr.remove(p)
        p = etree.SubElement(hdr, qn("w:p"))
        p.append(etree.fromstring(
            '<w:pPr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:pBdr>'
            '<w:bottom w:val="single" w:color="000000" w:sz="6" w:space="3"/></w:pBdr><w:spacing w:after="0"/>'
            '<w:jc w:val="center"/></w:pPr>'))
        r = etree.SubElement(p, qn("w:r"))
        r.append(etree.fromstring(
            '<w:rPr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:color w:val="404040"/>'
            '<w:sz w:val="19"/><w:szCs w:val="19"/></w:rPr>'))
        t = etree.SubElement(r, qn("w:t"))
        t.text = txt
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")

    @property
    def larg(self):
        """Largura útil da seção atual [twip] (9638 em retrato, 14570 em paisagem)."""
        s = self.doc.sections[-1]
        return int(round((s.page_width - s.left_margin - s.right_margin) / 635))

    def _rodape(self, sec):
        """Rodapé próprio da seção, igual ao do template, com a tabulação na largura da página."""
        sec.footer.is_linked_to_previous = True
        sec.footer.is_linked_to_previous = False
        ftr = sec.footer._element
        for e in list(ftr):
            ftr.remove(e)
        for e in self._rodape_xml:
            ftr.append(copy.deepcopy(e))
        for tab in ftr.iter(qn("w:tab")):
            if tab.get(qn("w:pos")):
                tab.set(qn("w:pos"), str(self.larg))

    def nova_secao(self, cabecalho, paisagem=False):
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        largo = sec.page_width > sec.page_height
        if paisagem != largo:
            sec.orientation = WD_ORIENT.LANDSCAPE if paisagem else WD_ORIENT.PORTRAIT
            sec.page_width, sec.page_height = sec.page_height, sec.page_width
        self._cabecalho(sec, cabecalho)
        self._rodape(sec)

    def quebra(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # ------------------------------------------------------------ capa, sumário, títulos
    def capa(self, titulo, subtitulo, descricao, referencias, info):
        d = self.doc
        for _ in range(6):
            d.add_paragraph()
        p = d.add_paragraph()
        _p_fmt(p, depois=0)
        _r(p, titulo, 56, negrito=True, cor=_VERDE)
        p = d.add_paragraph()
        _p_fmt(p, depois=240)
        _r(p, subtitulo, 32, cor=_VERDE)
        p = d.add_paragraph()
        pPr = p._p.get_or_add_pPr()
        pPr.append(etree.fromstring('<w:pBdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                                    '<w:bottom w:val="single" w:color="375623" w:sz="12" w:space="1"/></w:pBdr>'))
        p = d.add_paragraph()
        _p_fmt(p, antes=240, depois=120, linha=276)
        _r(p, descricao, 24, cor=_CINZA)
        p = d.add_paragraph()
        _p_fmt(p, depois=360)
        _r(p, referencias, 18, italico=True, cor=_CINZA)
        t = _tabela_xml(d, len(info), 2, [3000, 6638])
        for row, (k, v) in zip(t.rows, info):
            _altura(row, 500)
            c0, c1 = row.cells
            _fundo(c0, _CAB)
            _r(c0.paragraphs[0], k, 19, negrito=True, cor=_VERDE2)
            _r(c1.paragraphs[0], v, 19)
        self.nova_secao(self.rodape)

    def sumario(self):
        p = self.doc.add_paragraph()
        _p_fmt(p, depois=120)
        _r(p, "Sumário", 30, negrito=True, cor=_VERDE)
        p = self.doc.add_paragraph()
        _campo(p, 'TOC \\o "1-1" \\h \\z \\u', "Clique com o botão direito e escolha Atualizar campo para montar o sumário.")
        p = self.doc.add_paragraph()
        _r(p, "Se o sumário aparecer vazio, clique com o botão direito sobre ele e escolha Atualizar campo.", 17,
           italico=True, cor=_CINZA)

    def h1(self, txt, nova_pagina=True, cabecalho=None, paisagem=False):
        if nova_pagina:
            self.nova_secao(cabecalho or txt, paisagem)
        p = self.doc.add_paragraph()
        p._p.get_or_add_pPr().append(etree.fromstring(
            '<w:pStyle xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="Heading1"/>'))
        _p_fmt(p, depois=80, antes=0, manter=True)
        _r(p, txt, 30, negrito=True, cor=_VERDE)

    def h2(self, txt, antes=160):
        p = self.doc.add_paragraph()
        pPr = p._p.get_or_add_pPr()
        pPr.append(etree.fromstring(
            '<w:pStyle xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="Heading2"/>'))
        pPr.append(etree.fromstring('<w:pBdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                                    '<w:bottom w:val="single" w:color="C6E0B4" w:sz="4" w:space="2"/></w:pBdr>'))
        _p_fmt(p, depois=100, antes=antes, manter=True)
        _r(p, txt, 22, negrito=True, cor=_VERDE)

    def folha(self, num, titulo, cabecalho, identificacao, descricao=None, paisagem=False):
        """Abre uma Folha: nova página com cabeçalho próprio, título, identificação e descrição.
        paisagem=True para folhas com uma coluna por terreno (9 colunas de valor)."""
        self.folha_atual = num
        self.n_eq = 0
        self.h1("Folha %s — %s" % (num, titulo), cabecalho=cabecalho, paisagem=paisagem)
        p = self.doc.add_paragraph()
        _p_fmt(p, depois=120, antes=0, linha=252, alinhar="left")
        _r(p, identificacao, 18, negrito=True, cor=_CINZA)
        if descricao:
            self.par(descricao)

    # ------------------------------------------------------------ texto
    def par(self, txt, tam=20, cor=None, italico=False, alinhar="both"):
        p = self.doc.add_paragraph()
        _p_fmt(p, depois=100, linha=252, alinhar=alinhar)
        _texto_rico(p, txt, tam=tam, cor=cor, italico=italico)
        return p

    def lista(self, itens):
        for txt in itens:
            p = self.doc.add_paragraph()
            pPr = p._p.get_or_add_pPr()
            pPr.append(etree.fromstring(
                '<w:pStyle xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="ListParagraph"/>'))
            if self._num_lista:
                pPr.append(etree.fromstring(
                    '<w:numPr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:ilvl w:val="0"/>'
                    '<w:numId w:val="%s"/></w:numPr>' % self._num_lista))
            _p_fmt(p, depois=60, linha=252, alinhar="both")
            _texto_rico(p, txt)

    def nota(self, txt, tipo="nota"):
        fill, cor = _NOTA if tipo == "nota" else (_OK if tipo == "ok" else _NOK)
        t = _tabela_xml(self.doc, 1, 1, [self.larg], bordas=False)
        c = t.rows[0].cells[0]
        _fundo(c, fill)
        tcPr = c._tc.get_or_add_tcPr()
        tcPr.append(etree.fromstring('<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                                     '<w:left w:val="single" w:sz="24" w:color="%s"/></w:tcBorders>' % cor))
        mar = tcPr.find(qn("w:tcMar"))
        for e in mar:
            e.set(qn("w:w"), "110")
        p = c.paragraphs[0]
        _p_fmt(p, depois=0, linha=252)
        _texto_rico(p, txt, tam=19, cor=cor)
        self.doc.add_paragraph()

    def mono(self, txt):
        for linha in txt.splitlines():
            p = self.doc.add_paragraph()
            _p_fmt(p, depois=0, linha=240)
            r = _r(p, linha, 13)
            r.font.name = "Consolas"
        self.doc.add_paragraph()

    # ------------------------------------------------------------ equações
    def equacoes(self):
        self.h2("Equações")

    def equacao(self, titulo, linhas, legenda=(), texto=None, fonte=None, tipo=None):
        """Bloco de equação do template; devolve a etiqueta [N.m] (para a coluna Origem dos resultados)."""
        self.n_eq += 1
        etiqueta = "[%s.%d]" % (self.folha_atual, self.n_eq)
        separadas = []
        for linha in linhas:
            atual = []
            for item in (linha if isinstance(linha, (list, tuple)) else [linha]):
                if isinstance(item, str) and item == QUEBRA:
                    separadas.append(atual)
                    atual = []
                else:
                    atual.append(item)
            separadas.append(atual)
        d = self.doc
        L = self.larg
        externa = _tabela_xml(d, 1, 1, [L], bordas=False)
        cel = externa.rows[0].cells[0]
        for e in cel._tc.get_or_add_tcPr().find(qn("w:tcMar")):
            e.set(qn("w:w"), "0")
        p = cel.paragraphs[0]
        pPr = p._p.get_or_add_pPr()
        pPr.append(etree.fromstring('<w:keepNext xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))
        pPr.append(etree.fromstring('<w:tabs xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                                    '<w:tab w:val="right" w:pos="%d"/></w:tabs>' % L))
        _p_fmt(p, depois=60, antes=0)
        _r(p, titulo, 20, negrito=True, cor="000000")
        _r(p, " :", 20)
        p.add_run().add_tab()
        if tipo:
            fill, cor = _SELO.get(tipo, _SELO["COMPLEMENTAR"])
            _r(p, " %s " % tipo, 14, negrito=True, cor=cor, fill=fill)
            _r(p, "  ", 18)
        _r(p, etiqueta, 18, negrito=True, cor=_CINZA)
        n = max(len(legenda), 1)
        interna = cel.add_table(rows=n, cols=4)
        tbl = interna._tbl
        cel._tc.remove(tbl)
        cel._tc.append(tbl)
        # mesma formatação da tabela de equação do template (sem bordas, colunas 4338/1500/2600/1200)
        larg = [int(x * L / 9638) for x in (4338, 1500, 2600, 1200)]
        tblPr = tbl.tblPr
        for e in list(tblPr):
            if e.tag in (qn("w:tblStyle"), qn("w:tblW"), qn("w:tblLook")):
                tblPr.remove(e)
        tblPr.append(etree.fromstring('<w:tblW xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
                                      'w:type="dxa" w:w="%d"/>' % L))
        tblPr.append(etree.fromstring('<w:tblLayout xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
                                      'w:type="fixed"/>'))
        tblPr.append(etree.fromstring(
            '<w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">' + "".join(
                '<w:%s w:val="none" w:sz="0" w:color="auto"/>' % l for l in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + '</w:tblBorders>'))
        for gc, lw in zip(tbl.tblGrid.findall(qn("w:gridCol")), larg):
            gc.set(qn("w:w"), str(lw))
        for row in interna.rows:
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for c, lw in zip(row.cells, larg):
                tcPr = c._tc.get_or_add_tcPr()
                tcW = tcPr.find(qn("w:tcW"))
                if tcW is None:
                    tcW = OxmlElement("w:tcW")
                    tcPr.append(tcW)
                tcW.set(qn("w:type"), "dxa")
                tcW.set(qn("w:w"), str(lw))
                tcPr.append(etree.fromstring(
                    '<w:vAlign xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="center"/>'))
        eqc = interna.cell(0, 0)
        if n > 1:
            eqc = eqc.merge(interna.cell(n - 1, 0))
        for e in list(eqc._tc):
            if e.tag == qn("w:p"):
                eqc._tc.remove(e)
        for linha in separadas:
            pe = eqc.add_paragraph()
            _p_fmt(pe, depois=40, antes=40, alinhar="center", manter=True)
            mp = _el("oMathPara", _omath(linha, tam=22))
            pe._p.append(mp)
        for i, (simb, desc, uni) in enumerate(legenda):
            c1, c2, c3 = interna.cell(i, 1), interna.cell(i, 2), interna.cell(i, 3)
            ps = c1.paragraphs[0]
            _p_fmt(ps, depois=0, alinhar="center", manter=True)
            ps._p.append(_omath([simb] if isinstance(simb, str) else simb, tam=20))
            p2 = c2.paragraphs[0]
            _p_fmt(p2, depois=0, alinhar="left", manter=True)
            _r(p2, ": " + desc, 18)
            p3 = c3.paragraphs[0]
            _p_fmt(p3, depois=0, alinhar="left", manter=True)
            _r(p3, uni, 18, cor=_CINZA)
        if texto or fonte:
            pt = cel.add_paragraph()
            _p_fmt(pt, depois=0, antes=60, linha=247, alinhar="both")
            if texto:
                _texto_rico(pt, texto, tam=19)
                _r(pt, "  ", 19)
            if fonte:
                _r(pt, "Fonte: " + fonte + ".", 17, italico=True, cor=_CINZA)
        else:
            _p_fmt(cel.add_paragraph(), depois=0)          # a célula precisa terminar num parágrafo
        self.doc.add_paragraph()
        return etiqueta

    # ------------------------------------------------------------ tabelas
    def resultados(self, colunas, linhas, titulo="Folha de resultados", legenda=None, tam=17, larg_nome=None, status=True):
        """Folha de resultados do template: Nome | Símbolo | <colunas> | Unidade | Origem.

        linhas: [(nome, símbolo OMML ou texto ou None, [valores...], unidade, origem)]."""
        if titulo:
            self.h2(titulo, antes=220)
        k = len(colunas)
        L = self.larg
        fixo = {"nome": larg_nome or 3338, "simb": 1350, "uni": 1100, "orig": 1250}
        val = (L - sum(fixo.values())) // max(k, 1)
        if val < 1000:                                  # muitas colunas: encolhe símbolo, unidade e origem
            fixo = {"nome": larg_nome or 2600, "simb": 1000, "uni": 850, "orig": 950}
            val = (L - sum(fixo.values())) // max(k, 1)
        larg = [fixo["nome"], fixo["simb"]] + [val] * k + [fixo["uni"], fixo["orig"]]
        larg[0] += L - sum(larg)
        t = _tabela_xml(self.doc, 1 + len(linhas), 4 + k, larg)
        cab = ["Nome", "Símbolo"] + list(colunas) + ["Unidade", "Origem"]
        _cab_linha(t.rows[0])
        for c, txt in zip(t.rows[0].cells, cab):
            _fundo(c, _CAB)
            p = c.paragraphs[0]
            _p_fmt(p, depois=0, antes=0, linha=252, alinhar="center", manter=True)
            _r(p, txt, tam, negrito=True, cor=_VERDE2)
        for j, (row, (nome, simb, vals, uni, orig)) in enumerate(zip(t.rows[1:], linhas)):
            _altura(row)
            cs = row.cells
            manter = j < len(linhas) - 1 and len(linhas) <= 20   # tabela curta anda inteira (template); longa pode quebrar
            p = cs[0].paragraphs[0]
            _p_fmt(p, depois=0, antes=0, linha=252, alinhar="left", manter=manter)
            _r(p, nome, tam)
            p = cs[1].paragraphs[0]
            _p_fmt(p, depois=0, antes=0, alinhar="center")
            if simb is None or simb == "":
                _r(p, "—", tam)
            else:
                p._p.append(_omath([simb] if isinstance(simb, str) else simb, tam=18))
            for c, v in zip(cs[2:2 + k], vals):
                txt = _fmt_num(v)
                tl = txt.strip().lower()
                fill, cor, neg = _VALOR, None, False
                if status and tl in ("ok", "sim", "✓ atende", "atende"):
                    fill, cor, neg = _OK[0], _OK[1], True
                elif status and tl in ("!!", "não"):
                    fill, cor, neg = _NOK[0], _NOK[1], True
                _fundo(c, fill)
                p = c.paragraphs[0]
                _p_fmt(p, depois=0, antes=0, linha=252, alinhar="center")
                _r(p, txt, tam, negrito=neg, cor=cor)
            p = cs[2 + k].paragraphs[0]
            _p_fmt(p, depois=0, antes=0, alinhar="center")
            _r(p, uni, tam)
            p = cs[3 + k].paragraphs[0]
            _p_fmt(p, depois=0, antes=0, alinhar="center")
            _r(p, orig, 15, cor=_CINZA)
        self._legenda_tab(legenda)
        return t

    def tabela(self, cab, linhas, larguras_cm=None, legenda=None, tam=17, status=True, primeira_esq=True):
        """Tabela comum no estilo do template (cabeçalho verde, bordas cinza)."""
        n = len(cab)
        L = self.larg
        larg = [int(w * 567) for w in larguras_cm] if larguras_cm else [L // n] * n
        larg = [int(w * L / sum(larg)) for w in larg]
        larg[0] += L - sum(larg)
        t = _tabela_xml(self.doc, 1 + len(linhas), n, larg)
        _cab_linha(t.rows[0])
        for i, (c, txt) in enumerate(zip(t.rows[0].cells, cab)):
            _fundo(c, _CAB)
            p = c.paragraphs[0]
            _p_fmt(p, depois=0, antes=0, linha=252, alinhar="center", manter=True)
            _r(p, str(txt), tam, negrito=True, cor=_VERDE2)
        for row, linha in zip(t.rows[1:], linhas):
            _altura(row, 300)
            for i, (c, v) in enumerate(zip(row.cells, linha)):
                txt = _fmt_num(v)
                tl = txt.strip().lower()
                cor, neg = None, False
                if status and i > 0 and tl in ("ok", "sim", "✓ atende", "atende"):
                    _fundo(c, _OK[0])
                    cor, neg = _OK[1], True
                elif status and i > 0 and tl in ("!!", "não"):
                    _fundo(c, _NOK[0])
                    cor, neg = _NOK[1], True
                p = c.paragraphs[0]
                curto = len(txt) <= 14 or bool(_NUMERICO.fullmatch(txt.strip()))
                _p_fmt(p, depois=0, antes=0, linha=252,
                       alinhar="left" if ((i == 0 and primeira_esq) or not curto) else "center")
                _r(p, txt, tam, negrito=neg, cor=cor)
        self._legenda_tab(legenda)
        return t

    def _legenda_tab(self, legenda):
        p = self.doc.add_paragraph()
        if legenda:
            self.n_tab += 1
            _p_fmt(p, depois=160, antes=40, linha=240)
            _r(p, "Tabela %d — %s" % (self.n_tab, legenda), 17, italico=True, cor=_CINZA)

    def figura(self, png, legenda, largura_cm=None):
        if png is None:
            self.nota("Figura não disponível: a célula do gráfico não foi executada.")
            return
        p = self.doc.add_paragraph()
        _p_fmt(p, depois=60, alinhar="center", manter=True)
        p.add_run().add_picture(io.BytesIO(png), width=Cm(largura_cm or min(self.larg / 567.0, 24.0)))
        self.n_fig += 1
        pl = self.doc.add_paragraph()
        _p_fmt(pl, depois=200, antes=0, linha=240, alinhar="center")
        _r(pl, "Figura %d — %s" % (self.n_fig, legenda), 17, italico=True, cor=_CINZA)

    def salvar(self, caminho):
        """Grava o .docx. Se o arquivo estiver aberto no Word, grava ao lado com a hora no nome."""
        caminho = Path(caminho)
        try:
            self.doc.save(caminho)
            return caminho
        except PermissionError:
            alt = caminho.with_name(caminho.stem + datetime.datetime.now().strftime(" (%Y-%m-%d %H%M%S)") + caminho.suffix)
            self.doc.save(alt)
            print(f"{caminho.name} está aberto no Word; o relatório novo foi gravado como {alt.name}.")
            return alt


def capturar_saida(funcao):
    """Roda uma função (o autoteste) e devolve (resultado, linhas impressas)."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        res = funcao()
    return res, buf.getvalue().splitlines()


def linhas_autoteste(saida):
    """Converte a saída do autoteste em linhas de Folha de resultados: (verificação, obtido, referência, situação)."""
    out = []
    for l in saida:
        m = re.match(r"\s*\[(OK|FALHA)\]\s*(.*)", l)
        if not m:
            continue
        txt = m.group(2)
        a = b = ""
        m2 = re.match(r"(.*?):\s*(-?[\d.,·^\-]+)\s*×\s*(-?[\d.,·^\-]+)(\s*\(tol.*\))?\s*$", txt)
        if m2:
            txt, a, b = m2.group(1), m2.group(2), m2.group(3)
        out.append((txt, a, b, "OK" if m.group(1) == "OK" else "!!"))
    return out


def _lista_terrenos(ts):
    """'A, B e C' com os rótulos dos terrenos."""
    nomes = [ROT[t] for t in ts]
    if not nomes:
        return "nenhum"
    return nomes[0] if len(nomes) == 1 else ", ".join(nomes[:-1]) + " e " + nomes[-1]