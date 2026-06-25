# -*- coding: utf-8 -*-
"""
Motor mínimo para construir documentos .docx (OOXML) usando solo la
librería estándar de Python. Soporta portada, índice automático (campo TOC),
estilos de título jerárquicos, párrafos, listas, tablas con sombreado y
cuadros tipo "callout" (perlas clínicas, semiotecnia, normal/patológico).
"""
import os
import zipfile
from xml.sax.saxutils import escape as _xesc


def esc(text):
    return _xesc(str(text), {'"': "&quot;", "'": "&apos;"})


# ----------------------------------------------------------------------------
# Paleta de colores (hex sin #)
# ----------------------------------------------------------------------------
C_PRIMARY = "1F4E5F"      # azul petróleo profundo (títulos)
C_ACCENT = "2E7D8A"       # teal
C_H2 = "2E6E7E"
C_H3 = "3B7D5A"           # verde clínico
C_H4 = "8A5A2B"           # marrón
C_TEXT = "222222"
C_MUTED = "5A6B72"

# Colores de cuadros
BOX = {
    "semiotecnia": {"fill": "E8F1F4", "bar": "2E7D8A", "label": "SEMIOTECNIA - Procedimiento práctico"},
    "perla":       {"fill": "FFF6E5", "bar": "C8881B", "label": "PERLA CLÍNICA"},
    "ejemplo":     {"fill": "FDECEC", "bar": "C0392B", "label": "EJEMPLO / CORRELACIÓN CLÍNICA"},
    "teoria":      {"fill": "EEF3EE", "bar": "3B7D5A", "label": "FUNDAMENTO TEÓRICO"},
    "normal":      {"fill": "EAF6EC", "bar": "2E8B57", "label": "HALLAZGOS NORMALES"},
    "patologico":  {"fill": "FBEAEA", "bar": "B03A2E", "label": "HALLAZGOS PATOLÓGICOS"},
    "recuerda":    {"fill": "ECEFF7", "bar": "3B5BA5", "label": "PARA RECORDAR"},
}


class Doc:
    def __init__(self):
        self.body = []          # lista de fragmentos XML
        self._num_defs = []     # definiciones de numeración adicionales

    # --- elementos de bajo nivel -------------------------------------------
    def raw(self, xml):
        self.body.append(xml)

    def _run(self, text, *, b=False, i=False, color=None, sz=None, font=None):
        rpr = []
        if font:
            rpr.append(f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}"/>')
        if b:
            rpr.append('<w:b/>')
        if i:
            rpr.append('<w:i/>')
        if color:
            rpr.append(f'<w:color w:val="{color}"/>')
        if sz:
            rpr.append(f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>')
        rpr_xml = f'<w:rPr>{"".join(rpr)}</w:rPr>' if rpr else ''
        # soporta saltos de línea con \n
        parts = str(text).split("\n")
        t = ""
        for idx, p in enumerate(parts):
            if idx:
                t += '<w:br/>'
            t += f'<w:t xml:space="preserve">{esc(p)}</w:t>'
        return f'<w:r>{rpr_xml}{t}</w:r>'

    def runs_from_segments(self, segments):
        """segments: lista de (texto, dict_props)"""
        out = []
        for seg in segments:
            if isinstance(seg, tuple):
                txt, props = seg
            else:
                txt, props = seg, {}
            out.append(self._run(txt, **props))
        return "".join(out)

    # --- bloques de alto nivel ---------------------------------------------
    def title(self, text, subtitle=None):
        self.body.append(
            f'<w:p><w:pPr><w:spacing w:before="2400" w:after="120"/>'
            f'<w:jc w:val="center"/></w:pPr>'
            f'{self._run(text, b=True, color=C_PRIMARY, sz=64, font="Calibri Light")}</w:p>'
        )
        if subtitle:
            self.body.append(
                f'<w:p><w:pPr><w:spacing w:after="240"/><w:jc w:val="center"/></w:pPr>'
                f'{self._run(subtitle, color=C_ACCENT, sz=30, font="Calibri Light")}</w:p>'
            )

    def centered(self, text, *, b=False, i=False, color=C_TEXT, sz=22, before=0, after=120):
        self.body.append(
            f'<w:p><w:pPr><w:spacing w:before="{before}" w:after="{after}"/>'
            f'<w:jc w:val="center"/></w:pPr>{self._run(text, b=b, i=i, color=color, sz=sz)}</w:p>'
        )

    def hr(self, color=C_ACCENT):
        self.body.append(
            f'<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="12" w:space="1" '
            f'w:color="{color}"/></w:pBdr></w:pPr></w:p>'
        )

    def page_break(self):
        self.body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

    def h1(self, text):
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>'
            f'{self._run(text)}</w:p>'
        )

    def h2(self, text):
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading2"/></w:pPr>{self._run(text)}</w:p>'
        )

    def h3(self, text):
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading3"/></w:pPr>{self._run(text)}</w:p>'
        )

    def h4(self, text):
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading4"/></w:pPr>{self._run(text)}</w:p>'
        )

    def p(self, text=None, *, segments=None, after=120, justify=True):
        jc = '<w:jc w:val="both"/>' if justify else ''
        if segments is not None:
            inner = self.runs_from_segments(segments)
        else:
            inner = self._run(text)
        self.body.append(
            f'<w:p><w:pPr><w:spacing w:after="{after}" w:line="276" w:lineRule="auto"/>{jc}</w:pPr>{inner}</w:p>'
        )

    def bullet(self, text=None, *, segments=None, level=0):
        if segments is not None:
            inner = self.runs_from_segments(segments)
        else:
            inner = self._run(text)
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="ListParagraph"/>'
            f'<w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="1"/></w:numPr>'
            f'<w:spacing w:after="60"/><w:jc w:val="both"/></w:pPr>{inner}</w:p>'
        )

    def numbered(self, text=None, *, segments=None, level=0):
        if segments is not None:
            inner = self.runs_from_segments(segments)
        else:
            inner = self._run(text)
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="ListParagraph"/>'
            f'<w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="2"/></w:numPr>'
            f'<w:spacing w:after="60"/><w:jc w:val="both"/></w:pPr>{inner}</w:p>'
        )

    # --- cuadro callout -----------------------------------------------------
    def box(self, kind, lines, title=None):
        """lines: lista de str o de (texto, props) o listas de segmentos."""
        cfg = BOX[kind]
        fill = cfg["fill"]
        bar = cfg["bar"]
        label = title or cfg["label"]
        # construir párrafos internos
        paras = []
        # etiqueta
        paras.append(
            f'<w:p><w:pPr><w:spacing w:after="40"/></w:pPr>'
            f'{self._run(label, b=True, color=bar, sz=18)}</w:p>'
        )
        for ln in lines:
            if isinstance(ln, list):  # lista de segmentos
                inner = self.runs_from_segments(ln)
            elif isinstance(ln, tuple):
                inner = self._run(ln[0], **ln[1])
            else:
                inner = self._run(ln)
            paras.append(
                f'<w:p><w:pPr><w:spacing w:after="40"/><w:jc w:val="both"/></w:pPr>{inner}</w:p>'
            )
        cell = "".join(paras)
        self.body.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
            f'<w:tblBorders>'
            f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{bar}"/>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{fill}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{fill}"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{fill}"/>'
            f'</w:tblBorders>'
            f'<w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="160" w:type="dxa"/>'
            f'<w:bottom w:w="80" w:type="dxa"/><w:right w:w="160" w:type="dxa"/></w:tblCellMar>'
            f'<w:tblLook w:val="0000"/></w:tblPr>'
            f'<w:tr><w:tc><w:tcPr><w:tcW w:w="5000" w:type="pct"/>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>{cell}</w:tc></w:tr>'
            f'</w:tbl>'
            f'<w:p><w:pPr><w:spacing w:after="120"/></w:pPr></w:p>'
        )

    # --- tabla --------------------------------------------------------------
    def table(self, headers, rows, *, widths=None, caption=None, header_fill=C_PRIMARY,
              first_col_bold=False):
        ncol = len(headers)
        if widths is None:
            widths = [round(9000 / ncol)] * ncol
        if caption:
            self.body.append(
                f'<w:p><w:pPr><w:spacing w:before="60" w:after="40"/></w:pPr>'
                f'{self._run(caption, b=True, color=C_PRIMARY, sz=20)}</w:p>'
            )
        grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
        # header row
        hcells = []
        for i, h in enumerate(headers):
            hcells.append(
                f'<w:tc><w:tcPr><w:tcW w:w="{widths[i]}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="{header_fill}"/>'
                f'<w:vAlign w:val="center"/></w:tcPr>'
                f'<w:p><w:pPr><w:spacing w:before="20" w:after="20"/><w:jc w:val="center"/></w:pPr>'
                f'{self._run(h, b=True, color="FFFFFF", sz=19)}</w:p></w:tc>'
            )
        hrow = f'<w:tr><w:trPr><w:tblHeader/></w:trPr>{"".join(hcells)}</w:tr>'
        # body rows
        brows = []
        for r_idx, row in enumerate(rows):
            shade = "F2F6F8" if r_idx % 2 == 0 else "FFFFFF"
            cells = []
            for c_idx, val in enumerate(row):
                bold = first_col_bold and c_idx == 0
                # val puede ser str con saltos
                cells.append(
                    f'<w:tc><w:tcPr><w:tcW w:w="{widths[c_idx]}" w:type="dxa"/>'
                    f'<w:shd w:val="clear" w:color="auto" w:fill="{shade}"/>'
                    f'<w:vAlign w:val="center"/></w:tcPr>'
                    f'<w:p><w:pPr><w:spacing w:before="20" w:after="20"/></w:pPr>'
                    f'{self._run(val, b=bold, sz=18, color=(C_PRIMARY if bold else C_TEXT))}</w:p></w:tc>'
                )
            brows.append(f'<w:tr>{"".join(cells)}</w:tr>')
        self.body.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/>'
            f'<w:tblBorders>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="BFD3DA"/>'
            f'<w:left w:val="single" w:sz="4" w:space="0" w:color="BFD3DA"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="BFD3DA"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="BFD3DA"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="BFD3DA"/>'
            f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="BFD3DA"/>'
            f'</w:tblBorders>'
            f'<w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
            f'<w:bottom w:w="40" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar>'
            f'<w:tblLook w:val="04A0"/></w:tblPr>'
            f'<w:tblGrid>{grid}</w:tblGrid>{hrow}{"".join(brows)}</w:tbl>'
            f'<w:p><w:pPr><w:spacing w:after="160"/></w:pPr></w:p>'
        )

    # --- índice (TOC) -------------------------------------------------------
    def toc(self):
        self.body.append(
            '<w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr>'
            '<w:r><w:t>Índice de contenidos</w:t></w:r></w:p>'
            '<w:p><w:pPr><w:spacing w:after="120"/></w:pPr>'
            '<w:r><w:rPr><w:i/><w:color w:val="5A6B72"/><w:sz w:val="18"/></w:rPr>'
            '<w:t xml:space="preserve">(Si el índice aparece vacío, haz clic derecho sobre él y elige "Actualizar campos", o selecciónalo y pulsa F9.)</w:t></w:r></w:p>'
            '<w:sdt><w:sdtPr><w:docPartObj><w:docPartGallery w:val="Table of Contents"/>'
            '<w:docPartUnique/></w:docPartObj></w:sdtPr><w:sdtContent>'
            '<w:p><w:pPr><w:pStyle w:val="TOC1"/><w:tabs>'
            '<w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs>'
            '<w:rPr><w:noProof/></w:rPr></w:pPr>'
            '<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
            '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
            '<w:r><w:rPr><w:noProof/></w:rPr><w:t>Actualiza este campo para generar el índice.</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>'
            '</w:sdtContent></w:sdt>'
        )

    # --- ensamblado del paquete --------------------------------------------
    def save(self, path):
        body_xml = "".join(self.body)
        sect = (
            '<w:sectPr>'
            '<w:headerReference w:type="default" r:id="rIdHdr"/>'
            '<w:footerReference w:type="default" r:id="rIdFtr"/>'
            '<w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1440" w:right="1320" w:bottom="1440" w:left="1320" '
            'w:header="708" w:footer="708" w:gutter="0"/>'
            '<w:cols w:space="708"/><w:docGrid w:linePitch="360"/>'
            '</w:sectPr>'
        )
        document_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<w:body>{body_xml}{sect}</w:body></w:document>'
        )

        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", CONTENT_TYPES)
            z.writestr("_rels/.rels", RELS_ROOT)
            z.writestr("word/_rels/document.xml.rels", DOC_RELS)
            z.writestr("word/document.xml", document_xml)
            z.writestr("word/styles.xml", STYLES_XML)
            z.writestr("word/numbering.xml", NUMBERING_XML)
            z.writestr("word/settings.xml", SETTINGS_XML)
            z.writestr("word/fontTable.xml", FONT_TABLE_XML)
            z.writestr("word/header1.xml", HEADER_XML)
            z.writestr("word/footer1.xml", FOOTER_XML)
            z.writestr("docProps/core.xml", CORE_XML)
            z.writestr("docProps/app.xml", APP_XML)
        return path


# ----------------------------------------------------------------------------
# Plantillas XML del paquete
# ----------------------------------------------------------------------------
CONTENT_TYPES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
<Override PartName="/word/fontTable.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/>
<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>'''

RELS_ROOT = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>'''

DOC_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
<Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/fontTable" Target="fontTable.xml"/>
<Relationship Id="rIdHdr" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>
<Relationship Id="rIdFtr" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>
</Relationships>'''

SETTINGS_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:updateFields w:val="true"/>
<w:defaultTabStop w:val="708"/>
<w:characterSpacingControl w:val="doNotCompress"/>
</w:settings>'''

FONT_TABLE_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:fonts xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:font w:name="Calibri"><w:family w:val="swiss"/></w:font>
<w:font w:name="Calibri Light"><w:family w:val="swiss"/></w:font>
<w:font w:name="Cambria"><w:family w:val="roman"/></w:font>
</w:fonts>'''

CORE_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<dc:title>Semiología del Aparato Locomotor - Miembro Inferior y Columna</dc:title>
<dc:subject>Semiología Médica</dc:subject>
<dc:creator>Documento de estudio</dc:creator>
<cp:keywords>semiología, aparato locomotor, columna, cadera, rodilla, pie, tobillo</cp:keywords>
</cp:coreProperties>'''

APP_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">
<Application>Kiro DocGen</Application>
</Properties>'''

HEADER_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="2" w:color="2E7D8A"/></w:pBdr>
<w:jc w:val="right"/></w:pPr>
<w:r><w:rPr><w:color w:val="5A6B72"/><w:sz w:val="16"/></w:rPr>
<w:t>Semiología del Aparato Locomotor - Miembro Inferior y Columna</w:t></w:r></w:p>
</w:hdr>'''

FOOTER_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:p><w:pPr><w:pBdr><w:top w:val="single" w:sz="6" w:space="2" w:color="2E7D8A"/></w:pBdr>
<w:jc w:val="center"/></w:pPr>
<w:r><w:rPr><w:color w:val="5A6B72"/><w:sz w:val="16"/></w:rPr>
<w:t xml:space="preserve">Material de estudio - Página </w:t></w:r>
<w:r><w:rPr><w:color w:val="5A6B72"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>
<w:r><w:rPr><w:color w:val="5A6B72"/><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>
<w:r><w:rPr><w:color w:val="5A6B72"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>
</w:p>
</w:ftr>'''

def _style_heading(sid, name, size, color, before, after, outline):
    return (
        f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/>'
        f'<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
        f'<w:pPr><w:keepNext/><w:keepLines/>'
        f'<w:spacing w:before="{before}" w:after="{after}"/>'
        f'<w:outlineLvl w:val="{outline}"/></w:pPr>'
        f'<w:rPr><w:rFonts w:ascii="Calibri Light" w:hAnsi="Calibri Light"/>'
        f'<w:b/><w:color w:val="{color}"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/></w:rPr></w:style>'
    )

STYLES_XML = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:docDefaults><w:rPrDefault><w:rPr>'
    '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>'
    '<w:color w:val="222222"/><w:sz w:val="22"/><w:szCs w:val="22"/>'
    '<w:lang w:val="es-ES"/></w:rPr></w:rPrDefault>'
    '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault>'
    '</w:docDefaults>'
    '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
    + _style_heading("Heading1", "heading 1", 36, C_PRIMARY, 360, 120, 0)
    + _style_heading("Heading2", "heading 2", 28, C_H2, 280, 100, 1)
    + _style_heading("Heading3", "heading 3", 24, C_H3, 220, 80, 2)
    + _style_heading("Heading4", "heading 4", 22, C_H4, 180, 60, 3)
    +
    '<w:style w:type="paragraph" w:styleId="TOCHeading"><w:name w:val="TOC Heading"/>'
    '<w:basedOn w:val="Heading1"/><w:next w:val="Normal"/><w:qFormat/>'
    '<w:pPr><w:outlineLvl w:val="9"/></w:pPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="TOC1"><w:name w:val="toc 1"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:spacing w:after="60"/></w:pPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="TOC2"><w:name w:val="toc 2"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:spacing w:after="40"/><w:ind w:left="220"/></w:pPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="TOC3"><w:name w:val="toc 3"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:spacing w:after="40"/><w:ind w:left="440"/></w:pPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/>'
    '<w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:ind w:left="360"/></w:pPr></w:style>'
    '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
    '<w:rPr><w:color w:val="2E7D8A"/><w:u w:val="single"/></w:rPr></w:style>'
    '</w:styles>'
)

NUMBERING_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:abstractNum w:abstractNumId="0">
<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="&#8226;"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="260"/></w:pPr><w:rPr><w:rFonts w:ascii="Symbol" w:hAnsi="Symbol"/><w:color w:val="2E7D8A"/></w:rPr></w:lvl>
<w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="&#9702;"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="260"/></w:pPr><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:color w:val="3B7D5A"/></w:rPr></w:lvl>
<w:lvl w:ilvl="2"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="&#9642;"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="1080" w:hanging="260"/></w:pPr></w:lvl>
</w:abstractNum>
<w:abstractNum w:abstractNumId="1">
<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="360"/></w:pPr><w:rPr><w:b/><w:color w:val="1F4E5F"/></w:rPr></w:lvl>
<w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="lowerLetter"/><w:lvlText w:val="%2)"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr></w:lvl>
<w:lvl w:ilvl="2"><w:start w:val="1"/><w:numFmt w:val="lowerRoman"/><w:lvlText w:val="%3."/><w:lvlJc w:val="right"/><w:pPr><w:ind w:left="1080" w:hanging="360"/></w:pPr></w:lvl>
</w:abstractNum>
<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>
<w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num>
</w:numbering>'''



# ----------------------------------------------------------------------------
# Helpers de segmentos de texto enriquecido
# ----------------------------------------------------------------------------
def B(t):
    return (t, {"b": True})


def I(t):
    return (t, {"i": True})


def T(t):
    return (t, {})


def BI(t):
    return (t, {"b": True, "i": True})
