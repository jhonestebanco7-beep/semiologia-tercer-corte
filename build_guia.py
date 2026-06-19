#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generador unificado de la Guia practica de semiotecnia del aparato locomotor.

Lee un Markdown (con una sintaxis ampliada de recuadros tipados) y produce:
  * un .docx  (OOXML construido a mano, sin dependencias)
  * un .pdf   (motor PDF propio con fuentes estandar Helvetica, sin dependencias)

Sintaxis de recuadros tipados (callouts):

    ::: tipo | Etiqueta opcional
    contenido (parrafos y vinetas con "- ")
    :::

Tipos: fundamento, tecnica, correlacion, perla, normal, patologico, clave, errores
"""
import re, os, sys, zipfile, unicodedata

# ------------------------------------------------------------------ #
#  Configuracion de rutas
# ------------------------------------------------------------------ #
BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "Guia_Semiotecnia_Aparato_Locomotor.md")
OUT_DOCX = os.path.join(BASE, "Guia_Semiotecnia_Aparato_Locomotor.docx")
OUT_PDF = os.path.join(BASE, "Guia_Semiotecnia_Aparato_Locomotor.pdf")

# ------------------------------------------------------------------ #
#  Paleta de colores
# ------------------------------------------------------------------ #
C_TITLE = "0E5A6B"
C_H1 = "11698E"
C_H2 = "1E7B4F"
C_H3 = "2C3E50"
C_RULE = "BFBFBF"
C_TBL_HEAD = "11698E"
C_TBL_ALT = "EAF2F5"

# Cada tipo: (color_barra, color_fondo, etiqueta por defecto)
CALLOUTS = {
    "fundamento":  ("2E6CB6", "EAF2FB", "FUNDAMENTO TEORICO"),
    "tecnica":     ("1E7B4F", "E9F6EE", "SEMIOTECNIA — COMO SE HACE"),
    "correlacion": ("7A4FBF", "F3EEFB", "CORRELACION CLINICA"),
    "perla":       ("E0A800", "FFF6E5", "PERLA DE EXAMEN"),
    "normal":      ("14998A", "E6F7F4", "HALLAZGOS NORMALES"),
    "patologico":  ("C0392B", "FDECEC", "HALLAZGOS PATOLOGICOS"),
    "clave":       ("34495E", "EDF1F5", "DATO CLAVE"),
    "errores":     ("E67E22", "FDF0E6", "ERRORES COMUNES A EVITAR"),
}


# ================================================================== #
#  PARSER MARKDOWN  ->  lista de bloques
# ================================================================== #
# Cada bloque es un dict con "type" y campos especificos.
def parse_md(md):
    lines = md.split("\n")
    blocks = []
    i, n = 0, len(lines)
    first_h1 = True
    while i < n:
        line = lines[i].rstrip()
        s = line.strip()

        # ---- Callout fenced ----
        m = re.match(r'^:::\s*(\w+)\s*(?:\|\s*(.*))?$', s)
        if m and m.group(1) in CALLOUTS:
            ctype = m.group(1)
            label = (m.group(2) or "").strip() or CALLOUTS[ctype][2]
            i += 1
            inner = []
            while i < n and lines[i].strip() != ":::":
                inner.append(lines[i].rstrip())
                i += 1
            i += 1  # consume cierre
            blocks.append({"type": "callout", "ctype": ctype, "label": label,
                           "items": parse_inner(inner)})
            continue

        # ---- Tabla ----
        if s.startswith("|") and i + 1 < n and re.match(r'^\|[\s:\-|]+\|?\s*$', lines[i + 1].strip()):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                raw = lines[i].strip().strip("|")
                if re.match(r'^[\s:\-|]+$', raw):
                    i += 1
                    continue
                rows.append([c.strip() for c in raw.split("|")])
                i += 1
            blocks.append({"type": "table", "rows": rows})
            continue

        # ---- Regla ----
        if s == "---":
            blocks.append({"type": "rule"})
            i += 1
            continue

        # ---- Encabezados ----
        if s.startswith("#### "):
            blocks.append({"type": "h3", "text": s[5:].strip()})
            i += 1
            continue
        if s.startswith("### "):
            blocks.append({"type": "h2", "text": s[4:].strip()})
            i += 1
            continue
        if s.startswith("## "):
            blocks.append({"type": "h1", "text": s[3:].strip()})
            i += 1
            continue
        if s.startswith("# "):
            if first_h1:
                blocks.append({"type": "title", "text": s[2:].strip()})
                first_h1 = False
            else:
                blocks.append({"type": "h1", "text": s[2:].strip()})
            i += 1
            continue

        # ---- Vineta ----
        m = re.match(r'^(\s*)-\s+(.*)$', line)
        if m:
            lvl = 1 if len(m.group(1)) >= 2 else 0
            blocks.append({"type": "bullet", "level": lvl, "text": m.group(2)})
            i += 1
            continue

        # ---- Numerada ----
        m = re.match(r'^(\s*)(\d+)\.\s+(.*)$', line)
        if m:
            blocks.append({"type": "num", "n": m.group(2), "text": m.group(3)})
            i += 1
            continue

        # ---- En blanco ----
        if s == "":
            i += 1
            continue

        # ---- Parrafo ----
        blocks.append({"type": "p", "text": line.strip()})
        i += 1
    return blocks


def parse_inner(lines):
    """Parsea el interior de un callout: parrafos, vinetas y numeradas."""
    items = []
    for line in lines:
        s = line.strip()
        if s == "":
            continue
        m = re.match(r'^-\s+(.*)$', s)
        if m:
            items.append({"type": "bullet", "text": m.group(1)})
            continue
        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m:
            items.append({"type": "num", "n": m.group(1), "text": m.group(2)})
            continue
        items.append({"type": "p", "text": s})
    return items


# inline: divide "texto **negrita** texto" en runs [(text, bold)]
def split_runs(text):
    runs = []
    for tok in re.split(r'(\*\*.+?\*\*)', text):
        if tok == "":
            continue
        if tok.startswith("**") and tok.endswith("**"):
            runs.append((tok[2:-2], True))
        else:
            runs.append((tok, False))
    return runs or [("", False)]


# ================================================================== #
#  GENERADOR DOCX
# ================================================================== #
def esc_xml(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def dx_runs(text, force_bold=False, color=None):
    out = ""
    for txt, bold in split_runs(text):
        rpr = "<w:rPr>"
        if bold or force_bold:
            rpr += "<w:b/>"
        if color:
            rpr += '<w:color w:val="%s"/>' % color
        rpr += "</w:rPr>"
        out += '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, esc_xml(txt))
    return out or '<w:r><w:t xml:space="preserve"></w:t></w:r>'


def dx_para(text, style=None, page_break=False, indent=None, hanging=None,
            force_bold=False, color=None, align=None, spacing_after=None):
    ppr = "<w:pPr>"
    if style:
        ppr += '<w:pStyle w:val="%s"/>' % style
    if page_break:
        ppr += '<w:pageBreakBefore/>'
    if indent is not None:
        h = ' w:hanging="%d"' % hanging if hanging else ""
        ppr += '<w:ind w:left="%d"%s/>' % (indent, h)
    if align:
        ppr += '<w:jc w:val="%s"/>' % align
    if spacing_after is not None:
        ppr += '<w:spacing w:after="%d"/>' % spacing_after
    ppr += "</w:pPr>"
    return "<w:p>%s%s</w:p>" % (ppr, dx_runs(text, force_bold=force_bold, color=color))


def dx_callout(block):
    bar, bg, _ = CALLOUTS[block["ctype"]]
    label = block["label"]
    paras = []
    # etiqueta
    lbl_ppr = ('<w:pPr><w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
               '<w:pBdr><w:left w:val="single" w:sz="22" w:space="6" w:color="%s"/>'
               '<w:top w:val="single" w:sz="4" w:space="2" w:color="%s"/></w:pBdr>'
               '<w:spacing w:before="120" w:after="0"/></w:pPr>' % (bg, bar, bar))
    paras.append('<w:p>%s%s</w:p>' % (
        lbl_ppr,
        '<w:r><w:rPr><w:b/><w:color w:val="%s"/><w:sz w:val="19"/></w:rPr>'
        '<w:t xml:space="preserve">%s</w:t></w:r>' % (bar, esc_xml(label))))
    inner = block["items"]
    for k, it in enumerate(inner):
        last = (k == len(inner) - 1)
        bottom = ('<w:bottom w:val="single" w:sz="4" w:space="6" w:color="%s"/>' % bar) if last else ""
        common = ('<w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
                  '<w:pBdr><w:left w:val="single" w:sz="22" w:space="6" w:color="%s"/>'
                  '%s</w:pBdr>' % (bg, bar, bottom))
        after = "120" if last else "20"
        if it["type"] == "bullet":
            ppr = ('<w:pPr>%s<w:ind w:left="520" w:hanging="260"/>'
                   '<w:spacing w:before="0" w:after="%s"/></w:pPr>' % (common, after))
            paras.append('<w:p>%s%s</w:p>' % (ppr, dx_runs("\u2022  " + it["text"])))
        elif it["type"] == "num":
            ppr = ('<w:pPr>%s<w:ind w:left="520" w:hanging="260"/>'
                   '<w:spacing w:before="0" w:after="%s"/></w:pPr>' % (common, after))
            paras.append('<w:p>%s%s</w:p>' % (ppr, dx_runs("%s. %s" % (it["n"], it["text"]))))
        else:
            ppr = '<w:pPr>%s<w:spacing w:before="0" w:after="%s"/></w:pPr>' % (common, after)
            paras.append('<w:p>%s%s</w:p>' % (ppr, dx_runs(it["text"])))
    return "".join(paras)


def dx_table(rows):
    ncol = max(len(r) for r in rows)
    grid = "".join('<w:gridCol/>' for _ in range(ncol))
    borders = ('<w:tblBorders>'
               + "".join('<w:%s w:val="single" w:sz="4" w:color="%s"/>' % (e, C_RULE)
                         for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
               + '</w:tblBorders>')
    tbl = ('<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>%s'
           '<w:tblLook w:val="04A0"/></w:tblPr><w:tblGrid>%s</w:tblGrid>' % (borders, grid))
    for ri, row in enumerate(rows):
        tbl += "<w:tr>"
        for ci in range(ncol):
            cell = row[ci] if ci < len(row) else ""
            shd = ""
            if ri == 0:
                shd = '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % C_TBL_HEAD
            elif ri % 2 == 0:
                shd = '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % C_TBL_ALT
            tcpr = '<w:tcPr><w:tcW w:w="0" w:type="auto"/>%s<w:vAlign w:val="center"/></w:tcPr>' % shd
            runs = dx_runs(cell, force_bold=True, color="FFFFFF") if ri == 0 else dx_runs(cell)
            tbl += ('<w:tc>%s<w:p><w:pPr><w:spacing w:before="20" w:after="20"/></w:pPr>'
                    '%s</w:p></w:tc>' % (tcpr, runs))
        tbl += "</w:tr>"
    tbl += "</w:tbl>"
    return tbl + '<w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p>'


def dx_rule():
    return ('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="%s"/>'
            '</w:pBdr><w:spacing w:before="40" w:after="40"/></w:pPr></w:p>' % C_RULE)


def build_docx(blocks):
    body = []
    for b in blocks:
        t = b["type"]
        if t == "title":
            body.append(dx_para(b["text"], style="Title", align="center"))
        elif t == "h1":
            body.append(dx_para(b["text"], style="Heading1", page_break=True))
        elif t == "h2":
            body.append(dx_para(b["text"], style="Heading2"))
        elif t == "h3":
            body.append(dx_para(b["text"], style="Heading3"))
        elif t == "p":
            body.append(dx_para(b["text"]))
        elif t == "bullet":
            indent = 360 + (360 if b["level"] else 0)
            bullet = "\u25AA  " if b["level"] else "\u2022  "
            body.append(dx_para(bullet + b["text"], indent=indent, hanging=360))
        elif t == "num":
            body.append(dx_para("%s. %s" % (b["n"], b["text"]), indent=360, hanging=360))
        elif t == "table":
            body.append(dx_table(b["rows"]))
        elif t == "callout":
            body.append(dx_callout(b))
        elif t == "rule":
            body.append(dx_rule())

    sect = ('<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
            '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" '
            'w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>')
    document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                '<w:body>%s%s</w:body></w:document>' % ("".join(body), sect))

    styles = STYLES_TMPL % (C_TITLE, C_H1, C_H1, C_H2, C_H3)
    if os.path.exists(OUT_DOCX):
        os.remove(OUT_DOCX)
    with zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/_rels/document.xml.rels", DOC_RELS)
        z.writestr("word/styles.xml", styles)
        z.writestr("word/document.xml", document)
    import xml.dom.minidom as M
    M.parseString(document)
    M.parseString(styles)
    return os.path.getsize(OUT_DOCX)


STYLES_TMPL = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr>
<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>
<w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="es-ES"/>
</w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault>
</w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/>
<w:pPr><w:spacing w:before="120" w:after="160"/><w:jc w:val="center"/></w:pPr>
<w:rPr><w:rFonts w:ascii="Calibri Light" w:hAnsi="Calibri Light"/><w:b/>
<w:color w:val="%s"/><w:sz w:val="48"/><w:szCs w:val="48"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>
<w:pPr><w:keepNext/><w:spacing w:before="280" w:after="120"/>
<w:pBdr><w:bottom w:val="single" w:sz="18" w:space="4" w:color="%s"/></w:pBdr></w:pPr>
<w:rPr><w:rFonts w:ascii="Calibri Light" w:hAnsi="Calibri Light"/><w:b/>
<w:color w:val="%s"/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>
<w:pPr><w:keepNext/><w:spacing w:before="200" w:after="80"/></w:pPr>
<w:rPr><w:b/><w:color w:val="%s"/><w:sz w:val="26"/><w:szCs w:val="26"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>
<w:pPr><w:keepNext/><w:spacing w:before="140" w:after="60"/></w:pPr>
<w:rPr><w:b/><w:i/><w:color w:val="%s"/><w:sz w:val="23"/><w:szCs w:val="23"/></w:rPr></w:style>
</w:styles>'''

CONTENT_TYPES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>'''

RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''

DOC_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>'''


# ================================================================== #
#  GENERADOR PDF  (motor propio, fuentes estandar Helvetica)
# ================================================================== #
# Anchos AFM (por 1000 unidades) de Helvetica y Helvetica-Bold para ASCII.
HELV = {32:278,33:278,34:355,35:556,36:556,37:889,38:667,39:191,40:333,41:333,42:389,43:584,44:278,45:333,46:278,47:278,48:556,49:556,50:556,51:556,52:556,53:556,54:556,55:556,56:556,57:556,58:278,59:278,60:584,61:584,62:584,63:556,64:1015,65:667,66:667,67:722,68:722,69:667,70:611,71:778,72:722,73:278,74:500,75:667,76:556,77:833,78:722,79:778,80:667,81:778,82:722,83:667,84:611,85:722,86:667,87:944,88:667,89:667,90:611,91:278,92:278,93:278,94:469,95:556,96:333,97:556,98:556,99:500,100:556,101:556,102:278,103:556,104:556,105:222,106:222,107:500,108:222,109:833,110:556,111:556,112:556,113:556,114:333,115:500,116:278,117:556,118:500,119:722,120:500,121:500,122:500,123:334,124:260,125:334,126:584}
HELVB = {32:278,33:333,34:474,35:556,36:556,37:889,38:722,39:238,40:333,41:333,42:389,43:584,44:278,45:333,46:278,47:278,48:556,49:556,50:556,51:556,52:556,53:556,54:556,55:556,56:556,57:556,58:333,59:333,60:584,61:584,62:584,63:611,64:975,65:722,66:722,67:722,68:722,69:667,70:611,71:778,72:722,73:278,74:556,75:722,76:611,77:833,78:722,79:778,80:667,81:778,82:722,83:667,84:611,85:722,86:667,87:944,88:667,89:667,90:611,91:333,92:278,93:333,94:584,95:556,96:333,97:556,98:611,99:556,100:611,101:556,102:333,103:611,104:611,105:278,106:278,107:556,108:278,109:889,110:611,111:611,112:611,113:611,114:389,115:556,116:333,117:611,118:556,119:778,120:556,121:556,122:500,123:389,124:280,125:389,126:584}


# Caracteres Unicode que NO existen en WinAnsi -> equivalentes ASCII/cp1252.
PDF_SUBST = {
    "\u2192": "->", "\u2190": "<-", "\u2194": "<->", "\u21D2": "=>",
    "\u2265": ">=", "\u2264": "<=", "\u2248": "~", "\u2260": "!=",
    "\u25AA": "-", "\u25CB": "o", "\u2009": " ", "\u00A0": " ",
    "\u2011": "-", "\u2212": "-",
}


def pdf_san(text):
    for k, v in PDF_SUBST.items():
        if k in text:
            text = text.replace(k, v)
    # cualquier otro caracter fuera de cp1252 -> intento sin acento, si no '?'
    out = []
    for ch in text:
        try:
            ch.encode("cp1252")
            out.append(ch)
        except UnicodeEncodeError:
            d = unicodedata.normalize("NFD", ch)
            base = d[0]
            try:
                base.encode("cp1252")
                out.append(base)
            except UnicodeEncodeError:
                out.append("?")
    return "".join(out)


def strip_accents_char(ch):
    if ord(ch) < 128:
        return ch
    d = unicodedata.normalize("NFD", ch)
    return d[0]


def char_width(ch, bold):
    table = HELVB if bold else HELV
    o = ord(ch)
    if o in table:
        return table[o]
    b = strip_accents_char(ch)
    return table.get(ord(b), 556)


def text_width(text, bold, size):
    text = pdf_san(text)
    return sum(char_width(c, bold) for c in text) / 1000.0 * size


def wrap_runs(runs, max_w, size):
    """runs: [(text,bold)]. Devuelve lista de lineas; cada linea es [(text,bold)]."""
    # Tokenizar en palabras conservando el bold de cada palabra
    words = []  # (word, bold, space_after)
    for text, bold in runs:
        parts = re.split(r'(\s+)', text)
        for p in parts:
            if p == "":
                continue
            if p.strip() == "":
                if words:
                    words[-1] = (words[-1][0], words[-1][1], True)
                continue
            words.append((p, bold, False))
    lines = []
    cur = []
    cur_w = 0.0
    space_w_reg = char_width(" ", False) / 1000.0 * size
    for word, bold, sp in words:
        ww = text_width(word, bold, size)
        add = ww + (space_w_reg if cur else 0)
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur = [(word, bold)]
            cur_w = ww
        else:
            cur.append((word, bold))
            cur_w += add
    if cur:
        lines.append(cur)
    return lines or [[("", False)]]


class PDF:
    def __init__(self, width=612, height=792, margin=54):
        self.W, self.H, self.M = width, height, margin
        self.pages = []          # cada pagina: lista de comandos de contenido (str)
        self.cur = []
        self.y = height - margin
        self.content_w = width - 2 * margin

    def new_page(self):
        if self.cur:
            self.pages.append(self.cur)
        self.cur = []
        self.y = self.H - self.M

    def _finish(self):
        if self.cur:
            self.pages.append(self.cur)
            self.cur = []

    def ensure(self, h):
        if self.y - h < self.M:
            self.new_page()

    def _esc(self, text):
        return text.replace("\\", r"\\").replace("(", r"\(").replace(")", r"\)")

    def _enc(self, text):
        # WinAnsi (cp1252); reemplaza lo no codificable
        return text.encode("cp1252", "replace")

    def text(self, x, y, text, bold=False, size=10.5, color=(0, 0, 0)):
        if text == "":
            return
        text = pdf_san(text)
        font = "F2" if bold else "F1"
        r, g, b = color
        raw = self._esc(text)
        cmd = ("q %.3f %.3f %.3f rg BT /%s %.2f Tf 1 0 0 1 %.2f %.2f Tm (%s) Tj ET Q"
               % (r, g, b, font, size, x, y, raw))
        self.cur.append((cmd, True))

    def _enc_marker(self, text):
        return text  # marcador para reencode al serializar

    def rect(self, x, y, w, h, fill):
        r, g, b = fill
        self.cur.append(("%.3f %.3f %.3f rg %.2f %.2f %.2f %.2f re f" % (r, g, b, x, y, w, h), None))

    def line(self, x1, y1, x2, y2, color=(0.5, 0.5, 0.5), w=0.5):
        r, g, b = color
        self.cur.append(("%.3f %.3f %.3f RG %.2f w %.2f %.2f m %.2f %.2f l S"
                         % (r, g, b, w, x1, y1, x2, y2), None))


def hexrgb(h):
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def render_pdf(blocks):
    pdf = PDF()
    LH = 14.5          # alto de linea base parrafo
    SIZE = 10.5
    first_section = True

    def draw_runs_lines(lines, x, size, lh, color=(0, 0, 0)):
        for ln in lines:
            pdf.ensure(lh)
            cx = x
            for word, bold in ln:
                pdf.text(cx, pdf.y - size, word, bold=bold, size=size, color=color)
                cx += text_width(word, bold, size) + char_width(" ", False) / 1000.0 * size
            pdf.y -= lh

    def para(text, x=None, size=SIZE, lh=LH, color=(0, 0, 0), bold_all=False):
        x = pdf.M if x is None else x
        runs = split_runs(text)
        if bold_all:
            runs = [(t, True) for t, _ in runs]
        maxw = pdf.W - pdf.M - x
        lines = wrap_runs(runs, maxw, size)
        draw_runs_lines(lines, x, size, lh, color)

    for b in blocks:
        t = b["type"]

        if t == "title":
            pdf.y -= 10
            runs = [(b["text"], True)]
            lines = wrap_runs(runs, pdf.content_w, 21)
            for ln in lines:
                pdf.ensure(26)
                lw = sum(text_width(w, bd, 21) + char_width(" ", False) / 1000.0 * 21 for w, bd in ln)
                cx = pdf.M + (pdf.content_w - lw) / 2
                for word, bold in ln:
                    pdf.text(cx, pdf.y - 21, word, bold=True, size=21, color=hexrgb(C_TITLE))
                    cx += text_width(word, bold, 21) + char_width(" ", False) / 1000.0 * 21
                pdf.y -= 27
            pdf.y -= 6
            pdf.line(pdf.M, pdf.y, pdf.W - pdf.M, pdf.y, color=hexrgb(C_TITLE), w=1.5)
            pdf.y -= 16

        elif t == "h1":
            if not first_section:
                pdf.new_page()
            first_section = False
            pdf.y -= 4
            para(b["text"], size=16, lh=20, color=hexrgb(C_H1), bold_all=True)
            pdf.y += 4
            pdf.line(pdf.M, pdf.y, pdf.W - pdf.M, pdf.y, color=hexrgb(C_H1), w=1.4)
            pdf.y -= 12

        elif t == "h2":
            pdf.ensure(24)
            pdf.y -= 6
            para(b["text"], size=13, lh=17, color=hexrgb(C_H2), bold_all=True)
            pdf.y -= 3

        elif t == "h3":
            pdf.ensure(20)
            pdf.y -= 3
            para(b["text"], size=11.5, lh=15, color=hexrgb(C_H3), bold_all=True)
            pdf.y -= 2

        elif t == "p":
            para(b["text"])
            pdf.y -= 3

        elif t == "bullet":
            indent = 14 + (16 if b["level"] else 0)
            x = pdf.M + indent
            bullet = "-" if b["level"] else "\u2022"
            pdf.ensure(LH)
            pdf.text(pdf.M + (indent - 10), pdf.y - SIZE, bullet, size=SIZE)
            runs = split_runs(b["text"])
            lines = wrap_runs(runs, pdf.W - pdf.M - x, SIZE)
            draw_runs_lines(lines, x, SIZE, LH)

        elif t == "num":
            x = pdf.M + 20
            pdf.ensure(LH)
            pdf.text(pdf.M, pdf.y - SIZE, b["n"] + ".", bold=True, size=SIZE)
            runs = split_runs(b["text"])
            lines = wrap_runs(runs, pdf.W - pdf.M - x, SIZE)
            draw_runs_lines(lines, x, SIZE, LH)

        elif t == "rule":
            pdf.ensure(8)
            pdf.y -= 2
            pdf.line(pdf.M, pdf.y, pdf.W - pdf.M, pdf.y, color=hexrgb(C_RULE), w=0.6)
            pdf.y -= 8

        elif t == "callout":
            render_callout_pdf(pdf, b)

        elif t == "table":
            render_table_pdf(pdf, b["rows"])

    pdf._finish()
    serialize_pdf(pdf, OUT_PDF)
    return os.path.getsize(OUT_PDF)


def render_callout_pdf(pdf, block):
    bar = hexrgb(CALLOUTS[block["ctype"]][0])
    bg = hexrgb(CALLOUTS[block["ctype"]][1])
    label = block["label"]
    size = 10
    lh = 13.5
    padx = 10
    inner_x = pdf.M + padx + 4
    inner_w = pdf.content_w - 2 * padx - 4

    # Pre-calcular lineas de cada item
    rendered = []  # (kind, lines, extra)
    # etiqueta
    lbl_lines = wrap_runs([(label, True)], inner_w, 10)
    rendered.append(("label", lbl_lines, None))
    for it in block["items"]:
        if it["type"] == "bullet":
            lines = wrap_runs(split_runs(it["text"]), inner_w - 12, size)
            rendered.append(("bullet", lines, None))
        elif it["type"] == "num":
            lines = wrap_runs(split_runs(it["text"]), inner_w - 16, size)
            rendered.append(("num", lines, it["n"]))
        else:
            lines = wrap_runs(split_runs(it["text"]), inner_w, size)
            rendered.append(("p", lines, None))

    def block_height():
        h = 8  # padding sup
        for kind, lines, _ in rendered:
            if kind == "label":
                h += 15
            else:
                h += len(lines) * lh + 3
        h += 8  # padding inf
        return h

    total_h = block_height()
    # Si no cabe y cabe en una pagina entera, saltar de pagina
    if pdf.y - total_h < pdf.M and total_h < (pdf.H - 2 * pdf.M):
        pdf.new_page()

    # Si aun no cabe (callout enorme), se dibujara con cortes simples por pagina.
    top_y = pdf.y
    # Dibujar fondo + barra de la porcion que cabe en esta pagina
    seg_start = pdf.y

    def draw_bg(from_y, to_y):
        h = from_y - to_y
        if h <= 0:
            return
        pdf.rect(pdf.M, to_y, pdf.content_w, h, bg)
        pdf.rect(pdf.M, to_y, 3.2, h, bar)

    pdf.y -= 8  # padding sup
    # etiqueta
    for kind, lines, extra in rendered:
        if kind == "label":
            for ln in lines:
                if pdf.y - 15 < pdf.M:
                    draw_bg(seg_start, pdf.M)
                    pdf.new_page()
                    seg_start = pdf.y
                    pdf.y -= 8
                cx = inner_x
                for word, bold in ln:
                    pdf.text(cx, pdf.y - 10, word, bold=True, size=10, color=bar)
                    cx += text_width(word, True, 10) + char_width(" ", False) / 1000.0 * 10
                pdf.y -= 15
        else:
            prefix_x = inner_x
            tx = inner_x
            if kind == "bullet":
                tx = inner_x + 12
            elif kind == "num":
                tx = inner_x + 16
            for li, ln in enumerate(lines):
                if pdf.y - lh < pdf.M:
                    draw_bg(seg_start, pdf.M)
                    pdf.new_page()
                    seg_start = pdf.y
                    pdf.y -= 8
                if li == 0 and kind == "bullet":
                    pdf.text(inner_x, pdf.y - size, "\u2022", size=size, color=(0, 0, 0))
                if li == 0 and kind == "num":
                    pdf.text(inner_x, pdf.y - size, extra + ".", bold=True, size=size)
                cx = tx
                for word, bold in ln:
                    pdf.text(cx, pdf.y - size, word, bold=bold, size=size)
                    cx += text_width(word, bold, size) + char_width(" ", False) / 1000.0 * size
                pdf.y -= lh
            pdf.y -= 3
    pdf.y -= 8  # padding inf
    draw_bg(seg_start, pdf.y)
    pdf.y -= 6


def render_table_pdf(pdf, rows):
    ncol = max(len(r) for r in rows)
    norm = [[(r[c] if c < len(r) else "") for c in range(ncol)] for r in rows]
    size = 9.5
    lh = 12
    cellpad = 4

    # Ancho de columnas: proporcional al max contenido, acotado
    raw_w = [0.0] * ncol
    for r in norm:
        for c in range(ncol):
            w = text_width(r[c], r is norm[0], size) + 2 * cellpad
            if w > raw_w[c]:
                raw_w[c] = w
    total = sum(raw_w)
    avail = pdf.content_w
    # escalar
    if total > avail:
        # limitar columnas anchas: reparto proporcional
        scale = avail / total
        col_w = [w * scale for w in raw_w]
    else:
        # repartir el sobrante proporcionalmente
        extra = avail - total
        col_w = [w + extra * (w / total) for w in raw_w]

    def row_lines(r, header):
        cells = []
        maxlines = 1
        for c in range(ncol):
            lines = wrap_runs(split_runs(r[c]), col_w[c] - 2 * cellpad, size)
            cells.append(lines)
            maxlines = max(maxlines, len(lines))
        return cells, maxlines

    def draw_header():
        cells, ml = row_lines(norm[0], True)
        rh = ml * lh + 2 * cellpad
        pdf.ensure(rh)
        y0 = pdf.y
        pdf.rect(pdf.M, y0 - rh, pdf.content_w, rh, hexrgb(C_TBL_HEAD))
        x = pdf.M
        for c in range(ncol):
            ty = y0 - cellpad - size
            for ln in cells[c]:
                cx = x + cellpad
                for word, bold in ln:
                    pdf.text(cx, ty, word, bold=True, size=size, color=(1, 1, 1))
                    cx += text_width(word, True, size) + char_width(" ", False) / 1000.0 * size
                ty -= lh
            x += col_w[c]
        # bordes verticales
        grid_lines(y0, rh)
        pdf.y = y0 - rh

    def grid_lines(y0, rh):
        x = pdf.M
        for c in range(ncol + 1):
            pdf.line(x, y0, x, y0 - rh, color=hexrgb(C_RULE), w=0.5)
            if c < ncol:
                x += col_w[c]
        pdf.line(pdf.M, y0, pdf.M + sum(col_w), y0, color=hexrgb(C_RULE), w=0.5)
        pdf.line(pdf.M, y0 - rh, pdf.M + sum(col_w), y0 - rh, color=hexrgb(C_RULE), w=0.5)

    pdf.y -= 2
    draw_header()
    for ri in range(1, len(norm)):
        cells, ml = row_lines(norm[ri], False)
        rh = ml * lh + 2 * cellpad
        if pdf.y - rh < pdf.M:
            pdf.new_page()
            draw_header()
        y0 = pdf.y
        if ri % 2 == 0:
            pdf.rect(pdf.M, y0 - rh, pdf.content_w, rh, hexrgb(C_TBL_ALT))
        x = pdf.M
        for c in range(ncol):
            ty = y0 - cellpad - size
            for ln in cells[c]:
                cx = x + cellpad
                for word, bold in ln:
                    pdf.text(cx, ty, word, bold=bold, size=size)
                    cx += text_width(word, bold, size) + char_width(" ", False) / 1000.0 * size
                ty -= lh
            x += col_w[c]
        grid_lines(y0, rh)
        pdf.y = y0 - rh
    pdf.y -= 8


def serialize_pdf(pdf, path):
    objs = []  # bytes de cada objeto (sin el "N 0 obj")

    def add(obj_bytes):
        objs.append(obj_bytes)
        return len(objs)  # numero de objeto (1-based)

    # Reservaremos: 1 Catalog, 2 Pages, luego por pagina (Page + Contents)
    npages = len(pdf.pages)
    # numeros: 1=Catalog, 2=Pages, 3=F1, 4=F2, 5..= pages y contents
    catalog_n = 1
    pages_n = 2
    f1_n = 3
    f2_n = 4
    # placeholders
    objs = [b"", b"", b"", b""]

    page_obj_nums = []
    for pg in pdf.pages:
        # construir stream
        parts = []
        for cmd, marker in pg:
            if marker is None:
                parts.append(cmd.encode("latin-1", "replace"))
            else:
                # reencode: el cmd contiene el texto ya escapado en unicode;
                # hay que volcarlo como cp1252
                # cmd termina en ") Tj ET Q"; el texto esta entre "(" ... ")"
                parts.append(cmd.encode("cp1252", "replace"))
        stream = b"\n".join(parts)
        content_bytes = b"<< /Length %d >>\nstream\n%s\nendstream" % (len(stream), stream)
        objs.append(content_bytes)
        content_n = len(objs)
        page_dict = (
            b"<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %d %d] "
            b"/Resources << /Font << /F1 %d 0 R /F2 %d 0 R >> >> "
            b"/Contents %d 0 R >>" % (pages_n, pdf.W, pdf.H, f1_n, f2_n, content_n)
        )
        objs.append(page_dict)
        page_obj_nums.append(len(objs))

    kids = b" ".join(b"%d 0 R" % n for n in page_obj_nums)
    objs[catalog_n - 1] = b"<< /Type /Catalog /Pages %d 0 R >>" % pages_n
    objs[pages_n - 1] = (b"<< /Type /Pages /Kids [%s] /Count %d >>"
                         % (kids, len(page_obj_nums)))
    objs[f1_n - 1] = (b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica "
                      b"/Encoding /WinAnsiEncoding >>")
    objs[f2_n - 1] = (b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold "
                      b"/Encoding /WinAnsiEncoding >>")

    # Ensamblar
    out = bytearray()
    out += b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
    offsets = [0] * (len(objs) + 1)
    for idx, ob in enumerate(objs, start=1):
        offsets[idx] = len(out)
        out += b"%d 0 obj\n" % idx
        out += ob
        out += b"\nendobj\n"
    xref_pos = len(out)
    out += b"xref\n"
    out += b"0 %d\n" % (len(objs) + 1)
    out += b"0000000000 65535 f \n"
    for idx in range(1, len(objs) + 1):
        out += b"%010d 00000 n \n" % offsets[idx]
    out += b"trailer\n"
    out += b"<< /Size %d /Root %d 0 R >>\n" % (len(objs) + 1, catalog_n)
    out += b"startxref\n%d\n%%%%EOF\n" % xref_pos

    with open(path, "wb") as f:
        f.write(out)


# ================================================================== #
def main():
    with open(SRC, encoding="utf-8") as f:
        md = f.read()
    blocks = parse_md(md)
    d = build_docx(blocks)
    p = render_pdf(blocks)
    print("OK docx -> %s (%d bytes)" % (OUT_DOCX, d))
    print("OK pdf  -> %s (%d bytes)" % (OUT_PDF, p))


if __name__ == "__main__":
    main()
