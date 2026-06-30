#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generador de un .docx bonito y didactico a partir del markdown de la guia.
Usa solo la biblioteca estandar (zipfile) -> no requiere dependencias externas.
"""
import re, zipfile, os, sys

_HERE = os.path.dirname(os.path.abspath(__file__))
# Permite pasar el .md de entrada y el .docx de salida por linea de comandos:
#   python build_docx.py <entrada.md> [salida.docx] [--compact|--spacious]
# Modo COMPACTO (por defecto): sin saltos de pagina y con espaciados reducidos
# para ahorrar papel al imprimir. Usa --spacious para volver al diseno anterior
# (cada seccion en una pagina nueva, mas aire entre elementos).
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
_flags = [a for a in sys.argv[1:] if a.startswith("--")]
COMPACT = "--spacious" not in _flags  # compacto por defecto
if len(_args) >= 1:
    SRC = _args[0]
    OUT = _args[1] if len(_args) >= 2 else os.path.splitext(SRC)[0] + ".docx"
else:
    SRC = os.path.join(_HERE, "Guia_Reflejos_Signos_Radiculares.md")
    OUT = os.path.join(_HERE, "Guia_Reflejos_Signos_Radiculares.docx")

# ---------- Paleta de colores (didactica) ----------
C_TITLE   = "0E5A6B"   # teal oscuro
C_H1       = "11698E"  # azul-teal
C_H1_LINE  = "11698E"
C_H2       = "1E7B4F"  # verde
C_QUOTE_BG = "FFF6E5"  # crema (perlas clinicas)
C_QUOTE_BAR= "E0A800"  # ambar
C_TBL_HEAD = "11698E"  # encabezado tabla
C_TBL_ALT  = "EAF2F5"  # fila alterna
C_RULE     = "BFBFBF"

def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

def _run(text, bold, italic, color):
    rpr = "<w:rPr>"
    if bold:
        rpr += "<w:b/>"
    if italic:
        rpr += "<w:i/>"
    if color:
        rpr += '<w:color w:val="%s"/>' % color
    rpr += "</w:rPr>"
    return '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, esc(text))

def runs_xml(text, force_bold=False, color=None):
    # Tokeniza **negrita** y *cursiva*
    tokens = re.split(r'(\*\*.+?\*\*|\*[^*].*?\*)', text)
    out = ""
    for tok in tokens:
        if tok == "":
            continue
        if tok.startswith("**") and tok.endswith("**"):
            out += _run(tok[2:-2], True or force_bold, False, color)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            out += _run(tok[1:-1], force_bold, True, color)
        else:
            out += _run(tok, force_bold, False, color)
    if out == "":
        out = '<w:r><w:t xml:space="preserve"></w:t></w:r>'
    return out

def para(text, style=None, page_break=False, indent=None, hanging=None,
         force_bold=False, color=None, align=None):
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
    ppr += "</w:pPr>"
    return "<w:p>%s%s</w:p>" % (ppr, runs_xml(text, force_bold=force_bold, color=color))

def quote_para(text):
    ppr = ('<w:pPr><w:pStyle w:val="Quote"/>'
           '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
           '<w:pBdr><w:left w:val="single" w:sz="18" w:space="6" w:color="%s"/>'
           '<w:top w:val="single" w:sz="4" w:space="2" w:color="%s"/>'
           '<w:bottom w:val="single" w:sz="4" w:space="2" w:color="%s"/>'
           '<w:right w:val="single" w:sz="4" w:space="2" w:color="%s"/></w:pBdr>'
           '<w:spacing w:before="%d" w:after="%d"/></w:pPr>'
           % (C_QUOTE_BG, C_QUOTE_BAR, C_QUOTE_BAR, C_QUOTE_BAR, C_QUOTE_BAR,
              SP["q_before"], SP["q_after"]))
    return "<w:p>%s%s</w:p>" % (ppr, runs_xml(text))

def rule_para():
    ppr = ('<w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="%s"/>'
           '</w:pBdr><w:spacing w:before="40" w:after="40"/></w:pPr>' % C_RULE)
    return "<w:p>%s</w:p>" % ppr

def table_xml(rows):
    ncol = max(len(r) for r in rows)
    grid = "".join('<w:gridCol/>' for _ in range(ncol))
    borders = ('<w:tblBorders>'
               '<w:top w:val="single" w:sz="4" w:color="%s"/>'
               '<w:left w:val="single" w:sz="4" w:color="%s"/>'
               '<w:bottom w:val="single" w:sz="4" w:color="%s"/>'
               '<w:right w:val="single" w:sz="4" w:color="%s"/>'
               '<w:insideH w:val="single" w:sz="4" w:color="%s"/>'
               '<w:insideV w:val="single" w:sz="4" w:color="%s"/>'
               '</w:tblBorders>' % ((C_RULE,) * 6))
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
            if ri == 0:
                runs = runs_xml(cell, force_bold=True, color="FFFFFF")
            else:
                runs = runs_xml(cell)
            tbl += ('<w:tc>%s<w:p><w:pPr><w:spacing w:before="20" w:after="20"/>'
                    '</w:pPr>%s</w:p></w:tc>' % (tcpr, runs))
        tbl += "</w:tr>"
    tbl += "</w:tbl>"
    # paragraph after table (spacing)
    return tbl + '<w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p>'

# ---------- Conversion markdown -> bloques docx ----------
def convert(md):
    lines = md.split("\n")
    body = []
    first_h = True
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].rstrip()
        # Tabla
        if line.startswith("|") and i + 1 < n and re.match(r'^\|[\s:\-|]+\|?\s*$', lines[i+1].strip()):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                raw = lines[i].strip().strip("|")
                if re.match(r'^[\s:\-|]+$', raw):
                    i += 1
                    continue
                cells = [c.strip() for c in raw.split("|")]
                rows.append(cells)
                i += 1
            body.append(table_xml(rows))
            continue
        # Blockquote
        if line.startswith(">"):
            txt = line[1:].strip()
            if txt:
                body.append(quote_para(txt))
            i += 1
            continue
        # Regla horizontal
        if line.strip() == "---":
            body.append(rule_para())
            i += 1
            continue
        # Encabezados
        if line.startswith("### "):
            body.append(para(line[4:].strip(), style="Heading2"))
            i += 1
            continue
        if line.startswith("## "):
            body.append(para(line[3:].strip(), style="Heading1"))
            i += 1
            continue
        if line.startswith("# "):
            txt = line[2:].strip()
            if first_h:
                body.append(para(txt, style="Title", align="center"))
                first_h = False
            else:
                body.append(para(txt, style="Heading1", page_break=not COMPACT))
            i += 1
            continue
        # Lista numerada
        m = re.match(r'^(\s*)(\d+)\.\s+(.*)$', line)
        if m:
            lead = len(m.group(1))
            indent = 360 + (360 if lead >= 2 else 0)
            body.append(para("%s. %s" % (m.group(2), m.group(3)), indent=indent, hanging=360))
            i += 1
            continue
        # Lista con viñetas
        m = re.match(r'^(\s*)-\s+(.*)$', line)
        if m:
            lead = len(m.group(1))
            indent = 360 + (360 if lead >= 2 else 0)
            bullet = "\u25AA  " if lead >= 2 else "\u2022  "
            body.append(para(bullet + m.group(2), indent=indent, hanging=360))
            i += 1
            continue
        # Linea en blanco
        if line.strip() == "":
            i += 1
            continue
        # Parrafo normal
        body.append(para(line))
        i += 1
    return "".join(body)

# ---------- Espaciados (compacto vs amplio) ----------
if COMPACT:
    SP = dict(def_after=40, def_line=240, q_before=40, q_after=40,
              title_before=40, title_after=60, title_sz=38,
              h1_before=140, h1_after=50, h1_sz=28,
              h2_before=90, h2_after=30, h2_sz=24)
else:
    SP = dict(def_after=120, def_line=264, q_before=60, q_after=60,
              title_before=120, title_after=120, title_sz=50,
              h1_before=280, h1_after=120, h1_sz=34,
              h2_before=200, h2_after=80, h2_sz=26)

# ---------- styles.xml ----------
STYLES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr>
<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>
<w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="es-ES"/>
</w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="{def_after}" w:line="{def_line}" w:lineRule="auto"/></w:pPr></w:pPrDefault>
</w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/>
<w:pPr><w:spacing w:before="{title_before}" w:after="{title_after}"/><w:jc w:val="center"/></w:pPr>
<w:rPr><w:rFonts w:ascii="Calibri Light" w:hAnsi="Calibri Light"/><w:b/>
<w:color w:val="{c_title}"/><w:sz w:val="{title_sz}"/><w:szCs w:val="{title_sz}"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>
<w:pPr><w:keepNext/><w:spacing w:before="{h1_before}" w:after="{h1_after}"/>
<w:pBdr><w:bottom w:val="single" w:sz="18" w:space="4" w:color="{c_h1_line}"/></w:pBdr></w:pPr>
<w:rPr><w:rFonts w:ascii="Calibri Light" w:hAnsi="Calibri Light"/><w:b/>
<w:color w:val="{c_h1}"/><w:sz w:val="{h1_sz}"/><w:szCs w:val="{h1_sz}"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>
<w:pPr><w:keepNext/><w:spacing w:before="{h2_before}" w:after="{h2_after}"/></w:pPr>
<w:rPr><w:b/><w:color w:val="{c_h2}"/><w:sz w:val="{h2_sz}"/><w:szCs w:val="{h2_sz}"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Quote"><w:name w:val="Quote"/>
<w:basedOn w:val="Normal"/><w:rPr><w:i/><w:color w:val="404040"/></w:rPr></w:style>
</w:styles>'''.format(c_title=C_TITLE, c_h1_line=C_H1_LINE, c_h1=C_H1, c_h2=C_H2, **SP)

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

def main():
    with open(SRC, encoding="utf-8") as f:
        md = f.read()
    body = convert(md)
    _mar = "720" if COMPACT else "1134"
    sect = ('<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
            '<w:pgMar w:top="%s" w:right="%s" w:bottom="%s" w:left="%s" '
            'w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>' % (_mar, _mar, _mar, _mar))
    document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                '<w:body>%s%s</w:body></w:document>' % (body, sect))
    if os.path.exists(OUT):
        os.remove(OUT)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/_rels/document.xml.rels", DOC_RELS)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/document.xml", document)
    # Validacion XML
    import xml.dom.minidom as M
    M.parseString(document)
    M.parseString(STYLES)
    print("OK ->", OUT, "(%d bytes)" % os.path.getsize(OUT))

if __name__ == "__main__":
    main()
