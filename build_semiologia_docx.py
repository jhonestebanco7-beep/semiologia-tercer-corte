#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generador de un .docx academico y didactico a partir de un Markdown extendido.

Usa SOLO la biblioteca estandar (zipfile + xml) -> no requiere dependencias.

Sintaxis Markdown admitida:
  # Titulo                  -> 1a vez: portada (Title). Siguientes: Heading1 + salto de pagina
  ## / ### / ####           -> Heading2 / Heading3 / Heading4
  ^^ texto                  -> subtitulo centrado (portada)
  ~~ texto                  -> linea pequena centrada (portada / referencias)
  [[PAGEBREAK]]             -> salto de pagina
  ---                       -> linea horizontal
  - / *  texto              -> vineta (2 niveles segun sangria)
  1. texto                  -> lista numerada
  | a | b |                 -> tabla (con fila de guiones como separador)
  > texto                   -> cita simple
  :::tipo | Titulo          -> inicio de cuadro de color (tipos: teorico, semiotecnia,
  ...contenido...              clinico, perla, normal, patologico, dato)
  :::                       -> fin del cuadro
  Negrita: **texto**  /  Cursiva: *texto*
"""
import re, zipfile, os, sys
import xml.dom.minidom as MD

SRC = sys.argv[1] if len(sys.argv) > 1 else "/projects/sandbox/semiologia-tercer-corte/Semiologia_Osteoarticular_Miembro_Superior.md"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/projects/sandbox/semiologia-tercer-corte/Semiologia_Osteoarticular_Miembro_Superior.docx"

# ---------------- Paleta de colores ----------------
C_TITLE    = "0E4D62"
C_H1        = "11698E"
C_H1_LINE   = "11698E"
C_H2        = "1E7B4F"
C_H3        = "B5651D"
C_H4        = "555555"
C_RULE      = "BFBFBF"
C_TBL_HEAD  = "11698E"
C_TBL_ALT   = "EAF2F5"
C_SUB       = "5A6B73"

# Cuadros: (barra lateral, fondo, color del titulo, etiqueta)
CALLOUTS = {
    "teorico":     ("11698E", "EAF2F5", "0E4D62", "FUNDAMENTO TEORICO"),
    "semiotecnia": ("1E7B4F", "E8F5EC", "14613D", "SEMIOTECNIA / TECNICA"),
    "clinico":     ("C0560E", "FCEFE3", "9A4409", "CORRELACION CLINICA"),
    "perla":       ("6D3DAE", "F1EAFB", "53269B", "PERLA DE EXAMEN"),
    "normal":      ("2E8B57", "EAF7EF", "1E7B4F", "HALLAZGO NORMAL"),
    "patologico":  ("C0392B", "FBEAE8", "97271C", "HALLAZGO PATOLOGICO"),
    "dato":        ("8A6D00", "FFF6E5", "6E5600", "DATO CLAVE"),
}

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def _run(text, bold, italic, color):
    rpr = "<w:rPr>"
    if bold:   rpr += "<w:b/>"
    if italic: rpr += "<w:i/>"
    if color:  rpr += '<w:color w:val="%s"/>' % color
    rpr += "</w:rPr>"
    return '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, esc(text))

def runs_xml(text, force_bold=False, color=None):
    tokens = re.split(r'(\*\*.+?\*\*|\*[^*\s].*?\*)', text)
    out = ""
    for tok in tokens:
        if tok == "":
            continue
        if tok.startswith("**") and tok.endswith("**"):
            out += _run(tok[2:-2], True, False, color)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            out += _run(tok[1:-1], force_bold, True, color)
        else:
            out += _run(tok, force_bold, False, color)
    if out == "":
        out = '<w:r><w:t xml:space="preserve"></w:t></w:r>'
    return out

def para(text, style=None, page_break=False, indent=None, hanging=None,
         force_bold=False, color=None, align=None, before=None, after=None,
         no_runs=False):
    ppr = "<w:pPr>"
    if style:        ppr += '<w:pStyle w:val="%s"/>' % style
    if page_break:   ppr += '<w:pageBreakBefore/>'
    sp = ""
    if before is not None: sp += ' w:before="%d"' % before
    if after is not None:  sp += ' w:after="%d"' % after
    if sp:           ppr += '<w:spacing%s/>' % sp
    if indent is not None:
        h = ' w:hanging="%d"' % hanging if hanging else ""
        ppr += '<w:ind w:left="%d"%s/>' % (indent, h)
    if align:        ppr += '<w:jc w:val="%s"/>' % align
    ppr += "</w:pPr>"
    inner = "" if no_runs else runs_xml(text, force_bold=force_bold, color=color)
    return "<w:p>%s%s</w:p>" % (ppr, inner)

def subtitle_para(text):
    return para(text, align="center", color=C_SUB, before=40, after=40, force_bold=True)

def small_center(text):
    ppr = '<w:pPr><w:jc w:val="center"/><w:spacing w:before="20" w:after="20"/></w:pPr>'
    return '<w:p>%s%s</w:p>' % (ppr, runs_xml(text, color=C_SUB))

def rule_para():
    return ('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="%s"/>'
            '</w:pBdr><w:spacing w:before="40" w:after="120"/></w:pPr></w:p>' % C_RULE)

def quote_para(text):
    ppr = ('<w:pPr><w:shd w:val="clear" w:color="auto" w:fill="F4F6F7"/>'
           '<w:pBdr><w:left w:val="single" w:sz="18" w:space="6" w:color="9AA7AD"/></w:pBdr>'
           '<w:spacing w:before="60" w:after="60"/><w:ind w:left="180"/></w:pPr>')
    return "<w:p>%s%s</w:p>" % (ppr, runs_xml(text, color="404040"))

# ---------------- Cuadros de color (callouts) ----------------
def callout_xml(kind, title, content_lines):
    bar, bg, tcolor, label = CALLOUTS.get(kind, CALLOUTS["teorico"])
    if title:
        head_text = label + " \u2014 " + title
    else:
        head_text = label
    # parrafo titulo
    head_p = ('<w:p><w:pPr><w:spacing w:before="40" w:after="40"/></w:pPr>'
              '%s</w:p>' % runs_xml(head_text, force_bold=True, color=tcolor))
    # parrafos de contenido (soporta vinetas con "- ")
    body_ps = ""
    buff = []
    def flush():
        nonlocal body_ps, buff
        if buff:
            txt = " ".join(buff).strip()
            if txt:
                body_ps += ('<w:p><w:pPr><w:spacing w:before="20" w:after="20"/>'
                            '</w:pPr>%s</w:p>' % runs_xml(txt))
            buff = []
    for ln in content_lines:
        s = ln.strip()
        if s == "":
            flush()
            continue
        mb = re.match(r'^-\s+(.*)$', s)
        if mb:
            flush()
            body_ps += ('<w:p><w:pPr><w:spacing w:before="10" w:after="10"/>'
                        '<w:ind w:left="360" w:hanging="200"/></w:pPr>%s</w:p>'
                        % runs_xml("\u2022  " + mb.group(1)))
        else:
            buff.append(s)
    flush()
    cell_content = head_p + body_ps
    tcpr = ('<w:tcPr><w:tcW w:w="5000" w:type="pct"/>'
            '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
            '<w:tcBorders>'
            '<w:left w:val="single" w:sz="24" w:space="0" w:color="%s"/>'
            '<w:top w:val="single" w:sz="4" w:space="0" w:color="%s"/>'
            '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="%s"/>'
            '<w:right w:val="single" w:sz="4" w:space="0" w:color="%s"/>'
            '</w:tcBorders>'
            '<w:tcMar><w:top w:w="80" w:type="dxa"/><w:left w:w="160" w:type="dxa"/>'
            '<w:bottom w:w="80" w:type="dxa"/><w:right w:w="160" w:type="dxa"/></w:tcMar>'
            '</w:tcPr>' % (bg, bar, bar, bar, bar))
    tbl = ('<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
           '<w:tblLook w:val="04A0"/></w:tblPr><w:tblGrid><w:gridCol/></w:tblGrid>'
           '<w:tr><w:tc>%s%s</w:tc></w:tr></w:tbl>' % (tcpr, cell_content))
    return tbl + '<w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>'

# ---------------- Tablas ----------------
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
        tbl += '<w:tr>'
        if ri == 0:
            tbl += '<w:trPr><w:tblHeader/></w:trPr>'
        for ci in range(ncol):
            cell = row[ci] if ci < len(row) else ""
            shd = ""
            if ri == 0:
                shd = '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % C_TBL_HEAD
            elif ri % 2 == 0:
                shd = '<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % C_TBL_ALT
            tcpr = ('<w:tcPr><w:tcW w:w="0" w:type="auto"/>%s'
                    '<w:tcMar><w:top w:w="40" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
                    '<w:bottom w:w="40" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tcMar>'
                    '<w:vAlign w:val="center"/></w:tcPr>' % shd)
            if ri == 0:
                runs = runs_xml(cell, force_bold=True, color="FFFFFF")
            else:
                runs = runs_xml(cell)
            tbl += ('<w:tc>%s<w:p><w:pPr><w:spacing w:before="20" w:after="20"/>'
                    '</w:pPr>%s</w:p></w:tc>' % (tcpr, runs))
        tbl += '</w:tr>'
    tbl += '</w:tbl>'
    return tbl + '<w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>'

# ---------------- Conversion ----------------
def convert(md):
    lines = md.split("\n")
    body = []
    first_h = True
    i, n = 0, len(lines)
    while i < n:
        line = lines[i].rstrip()
        s = line.strip()

        # Cuadro de color
        m = re.match(r'^:::(\w+)\s*(?:\|\s*(.*))?$', s)
        if m and m.group(1) in CALLOUTS:
            kind = m.group(1)
            title = (m.group(2) or "").strip()
            i += 1
            content = []
            while i < n and lines[i].strip() != ":::":
                content.append(lines[i])
                i += 1
            i += 1  # consume cierre
            body.append(callout_xml(kind, title, content))
            continue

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

        # Tokens especiales
        if s == "[[PAGEBREAK]]":
            body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
            i += 1; continue
        if line.startswith("^^ "):
            body.append(subtitle_para(line[3:].strip())); i += 1; continue
        if line.startswith("~~ "):
            body.append(small_center(line[3:].strip())); i += 1; continue
        if s == "---":
            body.append(rule_para()); i += 1; continue
        if line.startswith(">"):
            txt = line[1:].strip()
            if txt: body.append(quote_para(txt))
            i += 1; continue

        # Encabezados
        if line.startswith("#### "):
            body.append(para(line[5:].strip(), style="Heading4")); i += 1; continue
        if line.startswith("### "):
            body.append(para(line[4:].strip(), style="Heading3")); i += 1; continue
        if line.startswith("## "):
            body.append(para(line[3:].strip(), style="Heading2")); i += 1; continue
        if line.startswith("# "):
            txt = line[2:].strip()
            if first_h:
                body.append(para(txt, style="Title", align="center"))
                first_h = False
            else:
                body.append(para(txt, style="Heading1", page_break=True))
            i += 1; continue

        # Lista numerada
        m = re.match(r'^(\s*)(\d+)\.\s+(.*)$', line)
        if m:
            lead = len(m.group(1))
            indent = 360 + (360 if lead >= 2 else 0)
            body.append(para("%s. %s" % (m.group(2), m.group(3)), indent=indent, hanging=360))
            i += 1; continue

        # Vineta
        m = re.match(r'^(\s*)[-*]\s+(.*)$', line)
        if m:
            lead = len(m.group(1))
            indent = 360 + (360 if lead >= 2 else 0)
            bullet = "\u25AB  " if lead >= 2 else "\u2022  "
            body.append(para(bullet + m.group(2), indent=indent, hanging=300))
            i += 1; continue

        if s == "":
            i += 1; continue

        body.append(para(line))
        i += 1
    return "".join(body)

# ---------------- Partes fijas del paquete ----------------
STYLES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr>
<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>
<w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="es-ES"/>
</w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/>
<w:jc w:val="both"/></w:pPr></w:pPrDefault>
</w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/>
<w:pPr><w:spacing w:before="120" w:after="120"/><w:jc w:val="center"/></w:pPr>
<w:rPr><w:rFonts w:ascii="Calibri Light" w:hAnsi="Calibri Light"/><w:b/>
<w:color w:val="%s"/><w:sz w:val="52"/><w:szCs w:val="52"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
<w:pPr><w:keepNext/><w:spacing w:before="240" w:after="140"/><w:jc w:val="left"/>
<w:shd w:val="clear" w:color="auto" w:fill="EAF2F5"/>
<w:pBdr><w:bottom w:val="single" w:sz="18" w:space="4" w:color="%s"/></w:pBdr></w:pPr>
<w:rPr><w:rFonts w:ascii="Calibri Light" w:hAnsi="Calibri Light"/><w:b/>
<w:color w:val="%s"/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
<w:pPr><w:keepNext/><w:spacing w:before="220" w:after="80"/><w:jc w:val="left"/></w:pPr>
<w:rPr><w:b/><w:color w:val="%s"/><w:sz w:val="27"/><w:szCs w:val="27"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
<w:pPr><w:keepNext/><w:spacing w:before="160" w:after="60"/><w:jc w:val="left"/></w:pPr>
<w:rPr><w:b/><w:color w:val="%s"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading4"><w:name w:val="heading 4"/>
<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
<w:pPr><w:keepNext/><w:spacing w:before="120" w:after="40"/><w:jc w:val="left"/></w:pPr>
<w:rPr><w:b/><w:i/><w:color w:val="%s"/><w:sz w:val="23"/><w:szCs w:val="23"/></w:rPr></w:style>
</w:styles>''' % (C_TITLE, C_H1_LINE, C_H1, C_H2, C_H3, C_H4)

FOOTER = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:p><w:pPr><w:pBdr><w:top w:val="single" w:sz="4" w:space="4" w:color="BFBFBF"/></w:pBdr>
<w:jc w:val="center"/><w:spacing w:before="40" w:after="0"/></w:pPr>
<w:r><w:rPr><w:color w:val="7A7A7A"/><w:sz w:val="16"/></w:rPr>
<w:t xml:space="preserve">Semiologia Medica - Tercer Corte | Aparato locomotor: columna y miembro superior | pag. </w:t></w:r>
<w:r><w:rPr><w:color w:val="7A7A7A"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>
<w:r><w:rPr><w:color w:val="7A7A7A"/><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>
<w:r><w:rPr><w:color w:val="7A7A7A"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>
</w:p></w:ftr>'''

CONTENT_TYPES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>'''

RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>'''

DOC_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>
</Relationships>'''

CORE = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<dc:title>Semiologia del Aparato Locomotor - Columna y Miembro Superior</dc:title>
<dc:creator>Material de estudio - Semiologia Medica</dc:creator>
<cp:keywords>semiologia, osteoarticular, columna, hombro, codo, mano, Argente, Cediel</cp:keywords>
</cp:coreProperties>'''

APP = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">
<Application>Kiro DocBuilder</Application></Properties>'''

def main():
    with open(SRC, encoding="utf-8") as f:
        md = f.read()
    body = convert(md)
    sect = ('<w:sectPr>'
            '<w:footerReference w:type="default" r:id="rId2"/>'
            '<w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" '
            'w:header="567" w:footer="567" w:gutter="0"/></w:sectPr>')
    document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
                '<w:body>%s%s</w:body></w:document>' % (body, sect))
    if os.path.exists(OUT):
        os.remove(OUT)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/_rels/document.xml.rels", DOC_RELS)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/footer1.xml", FOOTER)
        z.writestr("word/document.xml", document)
        z.writestr("docProps/core.xml", CORE)
        z.writestr("docProps/app.xml", APP)
    # Validacion XML de las partes
    for part in (document, STYLES, FOOTER, CONTENT_TYPES, RELS, DOC_RELS, CORE, APP):
        MD.parseString(part)
    print("OK ->", OUT, "(%d bytes)" % os.path.getsize(OUT))

if __name__ == "__main__":
    main()
