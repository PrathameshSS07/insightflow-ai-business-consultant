from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.drawRightString(560, 20, f"Page {doc.page}")
    canvas.restoreState()

def generate_pdf(metrics, report_text, filename="Executive_Report.pdf"):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    heading_style = styles["Heading1"]

    body_style = styles["BodyText"]

    story = []

    story.append(Paragraph("InsightFlow AI", title_style))
    story.append(Paragraph("Executive Business Report", heading_style))
    story.append(Spacer(1, 6))

    story.append(HRFlowable(width="100%"))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>Business Overview</b>", heading_style))

    table_data = [
        ["Metric", "Value"],
        ["Total Sales", f"${metrics['Total Sales']:,.2f}"],
        ["Total Profit", f"${metrics['Total Profit']:,.2f}"],
        ["Total Orders", str(metrics["Total Orders"])],
        ["Total Quantity", str(metrics["Total Quantity"])]
    ]

    table = Table(table_data, colWidths=[180, 220])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1F4E78")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),

        ("BACKGROUND", (0,1), (-1,-1), colors.beige),

        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),

        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),

        ("BOTTOMPADDING", (0,0), (-1,0), 10),

        ("TOPPADDING", (0,1), (-1,-1), 8),

        ("BOTTOMPADDING", (0,1), (-1,-1), 8),
    ]))

    story.append(table)

    story.append(Spacer(1, 20))
    story.append(HRFlowable(width="100%"))
    story.append(Spacer(1, 15))

    for line in report_text.split("\n"):
        if not line.strip():
            continue

        if line.startswith("##"):
            story.append(
                Paragraph(line.replace("#", ""), styles["Heading2"])
            )

        elif line.startswith("#"):
            story.append(
                Paragraph(line.replace("#", ""), styles["Heading1"])
            )

        elif line.strip().startswith("*"):

            bullet = line.strip()

            bullet = bullet.lstrip("*").strip()
            bullet = bullet.replace("**", "")
            bullet = bullet.replace("`", "")

            story.append(
                Paragraph(f"• {bullet}", styles["BodyText"])
            )

        else:

            line = (
                line.replace("**", "")
                .replace("■", "")
                .replace("#", "")
                .replace("`", "")
            )

            story.append(
                Paragraph(line, styles["BodyText"])
            )

    doc.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    return filename