"""
Generador minimalista de archivos .docx usando solo la libreria estandar.
Un .docx es un ZIP que contiene XML (WordprocessingML).
"""
import zipfile
from xml.sax.saxutils import escape

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
R = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'

# Paleta de colores
C_PRIMARY = "1F4E79"   # azul oscuro
C_ACCENT = "2E74B5"    # azul medio
C_GREEN = "385723"     # verde (hallazgos normales)
C_RED = "9C2B2B"       # rojo (alarmas)
C_GREY = "44546A"


class Doc:
    def __init__(self):
        self.body = []
        self.images = []   # lista de (filename, bytes)
        self._img_seq = 0

    # ---------- helpers de runs ----------
    def _run(self, text, bold=False, italic=False, color=None, size=None, sub=False, sup=False, underline=False):
        rpr = []
        if bold:
            rpr.append("<w:b/>")
        if italic:
            rpr.append("<w:i/>")
        if color:
            rpr.append(f'<w:color w:val="{color}"/>')
        if size:
            rpr.append(f'<w:sz w:val="{size*2}"/>')
        if underline:
            rpr.append('<w:u w:val="single"/>')
        if sub:
            rpr.append('<w:vertAlign w:val="subscript"/>')
        if sup:
            rpr.append('<w:vertAlign w:val="superscript"/>')
        rprx = f"<w:rPr>{''.join(rpr)}</w:rPr>" if rpr else ""
        return f'<w:r>{rprx}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'

    def _runs_from_segments(self, segments):
        """segments: lista de (texto, dict_props) o str."""
        out = []
        for seg in segments:
            if isinstance(seg, str):
                out.append(self._run(seg))
            else:
                text, props = seg
                out.append(self._run(text, **props))
        return "".join(out)

    # ---------- bloques ----------
    def title(self, text, subtitle=None):
        self.body.append(
            f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="120" w:after="60"/></w:pPr>'
            f'{self._run(text, bold=True, color=C_PRIMARY, size=22)}</w:p>'
        )
        if subtitle:
            self.body.append(
                f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="200"/></w:pPr>'
                f'{self._run(subtitle, italic=True, color=C_GREY, size=12)}</w:p>'
            )

    def h1(self, text):
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:spacing w:before="320" w:after="120"/>'
            f'<w:pBdr><w:bottom w:val="single" w:sz="12" w:space="2" w:color="{C_ACCENT}"/></w:pBdr></w:pPr>'
            f'{self._run(text, bold=True, color=C_PRIMARY, size=16)}</w:p>'
        )

    def h2(self, text):
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading2"/><w:spacing w:before="220" w:after="80"/></w:pPr>'
            f'{self._run(text, bold=True, color=C_ACCENT, size=13)}</w:p>'
        )

    def h3(self, text):
        self.body.append(
            f'<w:p><w:pPr><w:spacing w:before="140" w:after="40"/></w:pPr>'
            f'{self._run(text, bold=True, color=C_GREY, size=11)}</w:p>'
        )

    def para(self, segments, after=80):
        if isinstance(segments, str):
            runs = self._run(segments)
        else:
            runs = self._runs_from_segments(segments)
        self.body.append(
            f'<w:p><w:pPr><w:spacing w:after="{after}"/><w:jc w:val="both"/></w:pPr>{runs}</w:p>'
        )

    def bullets(self, items, color_marker=C_ACCENT):
        for it in items:
            if isinstance(it, str):
                runs = self._run(it)
            else:
                runs = self._runs_from_segments(it)
            self.body.append(
                f'<w:p><w:pPr><w:spacing w:after="40"/>'
                f'<w:ind w:left="360" w:hanging="240"/></w:pPr>'
                f'{self._run("•  ", bold=True, color=color_marker)}{runs}</w:p>'
            )

    def steps(self, items):
        for i, it in enumerate(items, 1):
            if isinstance(it, str):
                runs = self._run(it)
            else:
                runs = self._runs_from_segments(it)
            self.body.append(
                f'<w:p><w:pPr><w:spacing w:after="50"/>'
                f'<w:ind w:left="420" w:hanging="420"/></w:pPr>'
                f'{self._run(f"{i}.  ", bold=True, color=C_ACCENT)}{runs}</w:p>'
            )

    def callout(self, title, segments, color=C_ACCENT, fill="EAF1FB"):
        """Caja sombreada de una sola celda."""
        if isinstance(segments, str):
            body_runs = self._run(segments)
        else:
            body_runs = self._runs_from_segments(segments)
        inner = (
            f'<w:p><w:pPr><w:spacing w:after="20"/></w:pPr>{self._run(title, bold=True, color=color)}</w:p>'
            f'<w:p><w:pPr><w:spacing w:after="0"/><w:jc w:val="both"/></w:pPr>{body_runs}</w:p>'
        )
        self.body.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
            f'<w:tblBorders>'
            f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{color}"/>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'</w:tblBorders>'
            f'<w:tblCellMar><w:left w:w="160" w:type="dxa"/><w:right w:w="160" w:type="dxa"/>'
            f'<w:top w:w="80" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/></w:tblCellMar>'
            f'</w:tblPr>'
            f'<w:tr><w:tc><w:tcPr><w:tcW w:w="5000" w:type="pct"/>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>{inner}</w:tc></w:tr></w:tbl>'
            f'<w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>'
        )

    def table(self, headers, rows, widths=None):
        n = len(headers)
        if widths is None:
            widths = [int(5000 / n)] * n
        # grid
        grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
        # header row
        hdr_cells = ""
        for j, htxt in enumerate(headers):
            hdr_cells += (
                f'<w:tc><w:tcPr><w:tcW w:w="{widths[j]}" w:type="pct"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="{C_PRIMARY}"/>'
                f'<w:vAlign w:val="center"/></w:tcPr>'
                f'<w:p><w:pPr><w:spacing w:after="0"/></w:pPr>'
                f'{self._run(htxt, bold=True, color="FFFFFF")}</w:p></w:tc>'
            )
        rows_xml = f'<w:tr><w:trPr><w:tblHeader/></w:trPr>{hdr_cells}</w:tr>'
        for ri, row in enumerate(rows):
            fill = "F2F6FC" if ri % 2 == 0 else "FFFFFF"
            cells = ""
            for j, cell in enumerate(row):
                if isinstance(cell, tuple):
                    text, props = cell
                    run = self._run(text, **props)
                else:
                    run = self._run(str(cell))
                cells += (
                    f'<w:tc><w:tcPr><w:tcW w:w="{widths[j]}" w:type="pct"/>'
                    f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>'
                    f'<w:p><w:pPr><w:spacing w:after="0"/></w:pPr>{run}</w:p></w:tc>'
                )
            rows_xml += f'<w:tr>{cells}</w:tr>'
        self.body.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
            f'<w:tblBorders>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="BBBBBB"/>'
            f'<w:left w:val="single" w:sz="4" w:space="0" w:color="BBBBBB"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="BBBBBB"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="BBBBBB"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/>'
            f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/>'
            f'</w:tblBorders>'
            f'<w:tblCellMar><w:left w:w="100" w:type="dxa"/><w:right w:w="100" w:type="dxa"/>'
            f'<w:top w:w="40" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/></w:tblCellMar>'
            f'</w:tblPr><w:tblGrid>{grid}</w:tblGrid>{rows_xml}</w:tbl>'
            f'<w:p><w:pPr><w:spacing w:after="80"/></w:pPr></w:p>'
        )

    def image(self, png_path, width_px, height_px, caption=None, max_width_px=620):
        """Embebe una imagen PNG inline, centrada. Escala si excede max_width_px."""
        with open(png_path, "rb") as f:
            data = f.read()
        self._img_seq += 1
        fname = f"image{self._img_seq}.png"
        self.images.append((fname, data))
        rid = f"rIdImg{self._img_seq}"
        did = 1000 + self._img_seq
        # escalar manteniendo proporcion
        w, h = width_px, height_px
        if w > max_width_px:
            ratio = max_width_px / float(w)
            w = max_width_px
            h = int(height_px * ratio)
        EMU = 9525  # por pixel a 96 dpi
        cx = int(w * EMU)
        cy = int(h * EMU)
        drawing = (
            '<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="60" w:after="40"/></w:pPr>'
            '<w:r><w:drawing>'
            '<wp:inline distT="0" distB="0" distL="0" distR="0" '
            'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
            f'<wp:extent cx="{cx}" cy="{cy}"/>'
            '<wp:effectExtent l="0" t="0" r="0" b="0"/>'
            f'<wp:docPr id="{did}" name="Diagrama {self._img_seq}"/>'
            '<wp:cNvGraphicFramePr>'
            '<a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>'
            '</wp:cNvGraphicFramePr>'
            '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:nvPicPr>'
            f'<pic:cNvPr id="{did}" name="{fname}"/>'
            '<pic:cNvPicPr/>'
            '</pic:nvPicPr>'
            '<pic:blipFill>'
            f'<a:blip r:embed="{rid}"/>'
            '<a:stretch><a:fillRect/></a:stretch>'
            '</pic:blipFill>'
            '<pic:spPr>'
            f'<a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            '</pic:spPr>'
            '</pic:pic>'
            '</a:graphicData></a:graphic>'
            '</wp:inline></w:drawing></w:r></w:p>'
        )
        self.body.append(drawing)
        if caption:
            self.body.append(
                f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="160"/></w:pPr>'
                f'{self._run(caption, italic=True, color=C_GREY, size=9)}</w:p>'
            )

    # ---------- campos rellenables (para plantillas) ----------
    def _line_paragraph(self, before=300):
        return (f'<w:p><w:pPr><w:spacing w:before="{before}" w:after="0" w:line="240" w:lineRule="auto"/>'
                f'<w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="9AA4B2"/></w:pBdr>'
                f'</w:pPr></w:p>')

    def write_lines(self, n=2, before=300):
        for _ in range(n):
            self.body.append(self._line_paragraph(before))

    def field(self, label, instruction=None, lines=2, before=300):
        seg = self._run(label, bold=True, color=C_PRIMARY)
        if instruction:
            seg += self._run("   " + instruction, italic=True, color=C_GREY, size=9)
        self.body.append(
            f'<w:p><w:pPr><w:spacing w:before="120" w:after="20"/></w:pPr>{seg}</w:p>')
        self.write_lines(lines, before)

    def _inline_field_p(self, label, blank=46):
        run = (self._run(label + " ", bold=True, color=C_PRIMARY) +
               self._run(" " * blank, underline=True))
        return f'<w:p><w:pPr><w:spacing w:after="80"/></w:pPr>{run}</w:p>'

    def inline_field(self, label, blank=46):
        self.body.append(self._inline_field_p(label, blank))

    def two_col_fields(self, pairs):
        """pairs: lista de (label, blank_len). Dos por fila, sin bordes."""
        rows = ""
        for i in range(0, len(pairs), 2):
            chunk = pairs[i:i + 2]
            cells = ""
            for (label, blank) in chunk:
                cells += (f'<w:tc><w:tcPr><w:tcW w:w="2500" w:type="pct"/></w:tcPr>'
                          f'{self._inline_field_p(label, blank)}</w:tc>')
            if len(chunk) == 1:
                cells += '<w:tc><w:tcPr><w:tcW w:w="2500" w:type="pct"/></w:tcPr><w:p/></w:tc>'
            rows += f'<w:tr>{cells}</w:tr>'
        self.body.append(
            '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
            '<w:tblCellMar><w:left w:w="40" w:type="dxa"/><w:right w:w="120" w:type="dxa"/>'
            '<w:top w:w="20" w:type="dxa"/><w:bottom w:w="20" w:type="dxa"/></w:tblCellMar>'
            '</w:tblPr>'
            '<w:tblGrid><w:gridCol w:w="2500"/><w:gridCol w:w="2500"/></w:tblGrid>'
            f'{rows}</w:tbl>'
            '<w:p><w:pPr><w:spacing w:after="40"/></w:pPr></w:p>'
        )

    def fill_box(self, title, instruction=None, lines=2, color=C_ACCENT, fill="F4F8FD", before=300):
        inner = (f'<w:p><w:pPr><w:spacing w:after="20"/></w:pPr>'
                 f'{self._run(title, bold=True, color=color)}</w:p>')
        if instruction:
            inner += (f'<w:p><w:pPr><w:spacing w:after="40"/></w:pPr>'
                      f'{self._run(instruction, italic=True, color=C_GREY, size=9)}</w:p>')
        for _ in range(lines):
            inner += self._line_paragraph(before)
        self.body.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/>'
            f'<w:tblBorders>'
            f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{color}"/>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'</w:tblBorders>'
            f'<w:tblCellMar><w:left w:w="160" w:type="dxa"/><w:right w:w="160" w:type="dxa"/>'
            f'<w:top w:w="60" w:type="dxa"/><w:bottom w:w="120" w:type="dxa"/></w:tblCellMar>'
            f'</w:tblPr>'
            f'<w:tr><w:tc><w:tcPr><w:tcW w:w="5000" w:type="pct"/>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>{inner}</w:tc></w:tr></w:tbl>'
            f'<w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>'
        )

    def spacer(self, after=120):
        self.body.append(f'<w:p><w:pPr><w:spacing w:after="{after}"/></w:pPr></w:p>')

    def pagebreak(self):
        self.body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

    # ---------- ensamblado ----------
    def _document_xml(self):
        body = "".join(self.body)
        sect = (
            '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" '
            'w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>'
        )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document {W} {R}><w:body>{body}{sect}</w:body></w:document>'
        )

    def _styles_xml(self):
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:styles {W}>'
            '<w:docDefaults><w:rPrDefault><w:rPr>'
            '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>'
            '<w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr></w:rPrDefault>'
            '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault>'
            '</w:docDefaults>'
            '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
            '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/>'
            '<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
            '<w:pPr><w:keepNext/><w:outlineLvl w:val="0"/></w:pPr></w:style>'
            '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/>'
            '<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
            '<w:pPr><w:keepNext/><w:outlineLvl w:val="1"/></w:pPr></w:style>'
            '</w:styles>'
        )

    def save(self, path):
        content_types = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Default Extension="png" ContentType="image/png"/>'
            '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
            '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
            '</Types>'
        )
        rels = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
            '</Relationships>'
        )
        img_rels = "".join(
            f'<Relationship Id="rIdImg{i+1}" '
            f'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
            f'Target="media/{fname}"/>'
            for i, (fname, _) in enumerate(self.images)
        )
        doc_rels = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
            f'{img_rels}'
            '</Relationships>'
        )
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", content_types)
            z.writestr("_rels/.rels", rels)
            z.writestr("word/_rels/document.xml.rels", doc_rels)
            z.writestr("word/document.xml", self._document_xml())
            z.writestr("word/styles.xml", self._styles_xml())
            for fname, data in self.images:
                z.writestr(f"word/media/{fname}", data)
