"""Executive PDF report: designed cover, KPI band and styled report sections."""

import re
from datetime import date

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

PAGE_W, PAGE_H = A4
MARGIN_X = 22 * mm
MARGIN_TOP = 28 * mm
MARGIN_BOTTOM = 26 * mm
FRAME_W = PAGE_W - 2 * MARGIN_X

INK = colors.HexColor("#101828")
BODY = colors.HexColor("#475467")
MUTED = colors.HexColor("#98A2B3")
LINE = colors.HexColor("#E4E7EC")
ACCENT = colors.HexColor("#4F46E5")
ACCENT_SOFT = colors.HexColor("#EEF2FF")
TEAL = colors.HexColor("#0E9488")
AMBER = colors.HexColor("#B54708")

TILE_GAP = 10


def _styles():
    return {
        "h1": ParagraphStyle(
            "if-h1",
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=19,
            textColor=INK,
            spaceBefore=18,
            spaceAfter=4,
            alignment=TA_LEFT,
        ),
        "h2": ParagraphStyle(
            "if-h2",
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=15,
            textColor=INK,
            spaceBefore=10,
            spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "if-body",
            fontName="Helvetica",
            fontSize=10,
            leading=16,
            textColor=BODY,
            spaceAfter=8,
            allowWidows=0,
            allowOrphans=0,
        ),
        "bullet": ParagraphStyle(
            "if-bullet",
            fontName="Helvetica",
            fontSize=10,
            leading=15.5,
            textColor=BODY,
            leftIndent=14,
            firstLineIndent=-14,
            spaceAfter=7,
            allowWidows=0,
            allowOrphans=0,
        ),
        "numbered": ParagraphStyle(
            "if-numbered",
            fontName="Helvetica",
            fontSize=10,
            leading=15.5,
            textColor=BODY,
            leftIndent=18,
            firstLineIndent=-14,
            spaceAfter=7,
            allowWidows=0,
            allowOrphans=0,
        ),
        "callout": ParagraphStyle(
            "if-callout",
            fontName="Helvetica-Bold",
            fontSize=11.5,
            leading=18,
            textColor=colors.HexColor("#1E1B4B"),
        ),
        "kpi_label": ParagraphStyle(
            "if-kpi-label",
            fontName="Helvetica-Bold",
            fontSize=7.5,
            leading=10,
            textColor=MUTED,
        ),
        "kpi_value": ParagraphStyle(
            "if-kpi-value",
            fontName="Helvetica-Bold",
            fontSize=17,
            leading=22,
            textColor=INK,
            spaceBefore=5,
        ),
        "kpi_note": ParagraphStyle(
            "if-kpi-note",
            fontName="Helvetica",
            fontSize=8,
            leading=11,
            textColor=MUTED,
            spaceBefore=2,
        ),
    }


class _NumberedCanvas(pdfcanvas.Canvas):
    """Canvas that can print 'Page N of M' after the total page count is known."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_pages = []

    def showPage(self):
        self._saved_pages.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved_pages)
        for state in self._saved_pages:
            self.__dict__.update(state)
            if self._pageNumber > 1:
                self._draw_footer(total)
            super().showPage()
        super().save()

    def _draw_footer(self, total):
        self.saveState()
        self.setStrokeColor(LINE)
        self.setLineWidth(0.6)
        self.line(MARGIN_X, 46, PAGE_W - MARGIN_X, 46)
        self.setFont("Helvetica", 7.5)
        self.setFillColor(MUTED)
        self.drawString(MARGIN_X, 35, "Prepared with InsightFlow AI")
        self.drawRightString(
            PAGE_W - MARGIN_X, 35, f"Page {self._pageNumber} of {total}"
        )
        self.restoreState()


def _draw_cover(canvas, doc, dataset_name, generated):
    canvas.saveState()

    canvas.linearGradient(
        0,
        0,
        PAGE_W,
        PAGE_H,
        (colors.HexColor("#312E81"), colors.HexColor("#4F46E5"), colors.HexColor("#6D5AE6")),
        (0, 0.55, 1),
        extend=True,
    )

    canvas.setFillColor(colors.white)
    canvas.setFillAlpha(0.07)
    canvas.circle(PAGE_W * 0.88, PAGE_H * 0.87, 135, stroke=0, fill=1)
    canvas.circle(PAGE_W * 0.10, PAGE_H * 0.16, 95, stroke=0, fill=1)
    canvas.setFillAlpha(1)

    canvas.setFillColor(colors.HexColor("#E9E6FF"))
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(MARGIN_X, PAGE_H - 80, "INSIGHTFLOW AI")

    canvas.setFillColor(colors.white)
    canvas.setFillAlpha(0.45)
    canvas.rect(MARGIN_X, PAGE_H - 96, 38, 1.2, stroke=0, fill=1)
    canvas.setFillAlpha(1)

    canvas.setFont("Helvetica-Bold", 30)
    canvas.drawString(MARGIN_X, PAGE_H * 0.58, "Executive Business")
    canvas.drawString(MARGIN_X, PAGE_H * 0.58 - 36, "Report")

    canvas.setFillColor(colors.HexColor("#E0E7FF"))
    canvas.setFont("Helvetica", 11.5)
    canvas.drawString(
        MARGIN_X, PAGE_H * 0.58 - 66, "Performance, risks and recommended actions"
    )

    canvas.setFillColor(colors.white)
    canvas.setFillAlpha(0.35)
    canvas.rect(MARGIN_X, 205, FRAME_W, 0.8, stroke=0, fill=1)
    canvas.setFillAlpha(1)

    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawString(MARGIN_X, 178, "SOURCE DATASET")
    canvas.setFillColor(colors.HexColor("#E0E7FF"))
    canvas.setFont("Helvetica", 10.5)
    canvas.drawString(MARGIN_X, 158, dataset_name)

    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawString(MARGIN_X, 122, "GENERATED")
    canvas.setFillColor(colors.HexColor("#E0E7FF"))
    canvas.setFont("Helvetica", 10.5)
    canvas.drawString(MARGIN_X, 102, generated)

    canvas.setFillColor(colors.white)
    canvas.setFillAlpha(0.55)
    canvas.setFont("Helvetica", 8.5)
    canvas.drawString(MARGIN_X, 56, "Confidential analysis prepared for internal review")
    canvas.restoreState()


def _draw_header(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.6)
    y = PAGE_H - MARGIN_TOP + 22
    canvas.line(MARGIN_X, y, PAGE_W - MARGIN_X, y)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(MARGIN_X, y + 6, "INSIGHTFLOW AI")
    canvas.drawRightString(PAGE_W - MARGIN_X, y + 6, "Executive Business Report")
    canvas.restoreState()


def _inline(text):
    """Escape for reportlab markup and keep bold/italic emphasis."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("`", "").replace("■", "").replace("***", "")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
    return text


def _plain(text):
    return text.replace("*", "").replace("#", "").replace("`", "").replace("■", "").strip()


def _section_color(section):
    if "strength" in section:
        return TEAL
    if "weakness" in section or "risk" in section:
        return AMBER
    return ACCENT


def _present(schema, metrics, key):
    """A metric counts as available when its source column exists."""
    if key == "Total Orders":
        return True
    if schema is None:
        return metrics.get(key) is not None
    concept = {"Total Sales": "sales", "Total Profit": "profit", "Total Quantity": "quantity"}[
        key
    ]
    return bool(schema.get(concept))


def _kpi_tiles(metrics, schema):
    tiles = []
    if _present(schema, metrics, "Total Sales"):
        tiles.append(("TOTAL SALES", f"${metrics['Total Sales']:,.2f}", "revenue in selection"))
    if _present(schema, metrics, "Total Profit"):
        tiles.append(("TOTAL PROFIT", f"${metrics['Total Profit']:,.2f}", "net of discounts"))
    if _present(schema, metrics, "Total Orders"):
        tiles.append(("TOTAL ORDERS", f"{metrics['Total Orders']:,.0f}", "rows analysed"))
    if _present(schema, metrics, "Total Quantity"):
        tiles.append(("TOTAL UNITS", f"{metrics['Total Quantity']:,.0f}", "units sold"))
    return tiles


def _kpi_block(metrics, schema, styles):
    tiles = _kpi_tiles(metrics, schema)
    if not tiles:
        return []

    tile_w = (FRAME_W - TILE_GAP) / 2
    flow = []

    def tile(label, value, note):
        inner = Table(
            [
                [Paragraph(label, styles["kpi_label"])],
                [Paragraph(value, styles["kpi_value"])],
                [Paragraph(note, styles["kpi_note"])],
            ],
            colWidths=[tile_w - 24],
        )
        inner.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                    ("BOX", (0, 0), (-1, -1), 0.75, LINE),
                    ("LINEABOVE", (0, 0), (-1, 0), 2.5, ACCENT),
                    ("LEFTPADDING", (0, 0), (-1, -1), 12),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                    ("TOPPADDING", (0, 0), (-1, -1), 9),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )
        return inner

    for start in range(0, len(tiles), 2):
        pair = tiles[start : start + 2]
        cells = [tile(*pair[0]), "", tile(*pair[1]) if len(pair) > 1 else ""]
        row = Table([cells], colWidths=[tile_w, TILE_GAP, tile_w], hAlign="LEFT")
        row.setStyle(
            TableStyle(
                [
                    ("LEFTPADDING", (0, 0), (-1, -1), 0),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                    ("TOPPADDING", (0, 0), (-1, -1), 0),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ]
            )
        )
        flow.append(row)
        flow.append(Spacer(1, TILE_GAP))

    return flow


def _callout(text, styles):
    box = Table([[Paragraph(_inline(text), styles["callout"])]], colWidths=[FRAME_W])
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), ACCENT_SOFT),
                ("LINEBEFORE", (0, 0), (0, -1), 3, ACCENT),
                ("LEFTPADDING", (0, 0), (-1, -1), 14),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14),
                ("TOPPADDING", (0, 0), (-1, -1), 13),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
            ]
        )
    )
    return box


def _report_flowables(report_text, styles):
    flow = []
    buffer = []
    section = ""
    expect_callout = False

    def flush():
        nonlocal buffer, expect_callout
        if not buffer:
            return
        text = " ".join(part.strip() for part in buffer).strip()
        buffer = []
        if not text:
            return
        if expect_callout:
            flow.append(_callout(text, styles))
            flow.append(Spacer(1, 12))
            expect_callout = False
        else:
            flow.append(Paragraph(_inline(text), styles["body"]))

    for raw in report_text.split("\n"):
        line = raw.strip()

        if not line or line in {"---", "***", "___"}:
            flush()
            continue
        if line.lower().startswith("generated by insightflow"):
            flush()
            continue

        if line.startswith("#"):
            flush()
            title = _plain(line)
            if not title:
                continue
            section = title.lower()
            color = _section_color(section)
            flow.append(Paragraph(_inline(title), styles["h1"]))
            flow.append(
                HRFlowable(
                    width=42,
                    thickness=2.2,
                    color=color,
                    spaceBefore=1,
                    spaceAfter=9,
                    hAlign="LEFT",
                )
            )
            expect_callout = "executive summary" in section
            continue

        if re.fullmatch(r"\*\*[^*]+\*\*:?", line):
            flush()
            title = _plain(line).rstrip(":")
            section = title.lower()
            flow.append(Paragraph(_inline(title), styles["h2"]))
            continue

        if re.match(r"\d+[.)]\s", line):
            flush()
            flow.append(Paragraph(_inline(line), styles["numbered"]))
            continue

        if line[0] in "*•-–" and len(line) > 1:
            flush()
            body = _plain(re.sub(r"^[\*•\-–]+\s*", "", line))
            if not body:
                continue
            color = _section_color(section)
            html = f'<font color="#{color.hexval()[2:]}">•</font>&nbsp;&nbsp;'
            flow.append(Paragraph(html + _inline(body), styles["bullet"]))
            continue

        buffer.append(line)

    flush()
    return flow


def generate_pdf(
    metrics,
    report_text,
    filename="Executive_Report.pdf",
    schema=None,
    dataset_name=None,
):
    styles = _styles()
    dataset_name = dataset_name or "Uploaded dataset"
    generated = date.today().strftime("%d %B %Y")

    doc = BaseDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title="InsightFlow AI — Executive Business Report",
        author="InsightFlow AI",
        subject="Executive business analysis",
    )

    body_frame = Frame(
        MARGIN_X,
        MARGIN_BOTTOM,
        FRAME_W,
        PAGE_H - MARGIN_TOP - MARGIN_BOTTOM,
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )

    doc.addPageTemplates(
        [
            PageTemplate(
                id="cover",
                frames=[body_frame],
                onPage=lambda canvas, doc: _draw_cover(canvas, doc, dataset_name, generated),
            ),
            PageTemplate(id="body", frames=[body_frame], onPage=_draw_header),
        ]
    )

    story = [NextPageTemplate("body"), PageBreak()]

    story.append(Paragraph("Business overview", styles["h1"]))
    story.append(
        HRFlowable(
            width=42, thickness=2.2, color=ACCENT, spaceBefore=1, spaceAfter=10, hAlign="LEFT"
        )
    )
    story.append(
        Paragraph(
            "Figures below cover the current selection of the dataset.",
            styles["body"],
        )
    )
    story.append(Spacer(1, 4))
    story.extend(_kpi_block(metrics, schema, styles))
    story.extend(_report_flowables(report_text, styles))

    doc.build(story, canvasmaker=_NumberedCanvas)
    return filename
