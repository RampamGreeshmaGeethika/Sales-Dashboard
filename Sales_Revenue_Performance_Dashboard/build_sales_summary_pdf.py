from __future__ import annotations

import json
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)


ROOT = Path(r"C:\Users\Greeshma\Documents\Power Bi Project\Sales_Revenue_Performance_Dashboard")
OUT = ROOT / "docs" / "sales_dashboard_full_briefing.pdf"


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_relationships(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    rows = [line.split(",") for line in lines[1:]]
    return rows


def parse_dictionary(text: str):
    sections = []
    current = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("## "):
            current = {"title": line[3:], "items": []}
            sections.append(current)
        elif line.startswith("- ") and current is not None:
            current["items"].append(line[2:])
    return sections


def parse_dax(text: str):
    measures = []
    current = []
    for line in text.splitlines():
        if line.strip() == "":
            if current:
                measures.append(current)
                current = []
            continue
        current.append(line.rstrip())
    if current:
        measures.append(current)
    parsed = []
    for block in measures:
        if "=" in block[0]:
            name, expr = block[0].split("=", 1)
            parsed.append((name.strip(), expr.strip(), len(block) > 1))
    return parsed


def money(value):
    return f"${value:,.2f}"


def pct(value):
    return f"{value * 100:.2f}%"


def build_doc():
    summary = json.loads(load_text(ROOT / "project_summary.json"))
    blueprint = load_text(ROOT / "docs" / "dashboard_blueprint.md")
    dictionary = parse_dictionary(load_text(ROOT / "docs" / "data_dictionary.md"))
    dax_text = load_text(ROOT / "powerbi" / "recommended_dax_measures.txt")
    dax_measures = parse_dax(dax_text)
    relationships = parse_relationships(ROOT / "powerbi" / "relationships.csv")

    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="TitleCustom",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=27,
            textColor=colors.HexColor("#16324F"),
            alignment=TA_LEFT,
            spaceAfter=12,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Subhead",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=colors.HexColor("#16324F"),
            spaceBefore=10,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodySmall",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=12.5,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BulletCustom",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=12.5,
            leftIndent=14,
            bulletIndent=6,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Mini",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8.5,
            leading=11,
            textColor=colors.HexColor("#4A4A4A"),
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="KPI",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=12,
            textColor=colors.HexColor("#16324F"),
            spaceAfter=4,
        )
    )

    doc = BaseDocTemplate(
        str(OUT),
        pagesize=LETTER,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.7 * inch,
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=draw_header_footer)])

    story = []

    story.append(Paragraph("Sales & Revenue Performance Dashboard", styles["TitleCustom"]))
    story.append(Paragraph("Page-by-page briefing and data summary", styles["Subhead"]))
    story.append(
        Paragraph(
            "This PDF gives you a concise briefing of every report page, the data model behind the dashboard, and the measures used to drive the visuals.",
            styles["BodySmall"],
        )
    )

    kpi_table = Table(
        [
            [
                Paragraph("<b>Total revenue</b>", styles["Mini"]),
                Paragraph("<b>Total profit</b>", styles["Mini"]),
                Paragraph("<b>Profit margin</b>", styles["Mini"]),
                Paragraph("<b>Total orders</b>", styles["Mini"]),
            ],
            [
                Paragraph(money(summary["metrics"]["total_revenue"]), styles["KPI"]),
                Paragraph(money(summary["metrics"]["total_profit"]), styles["KPI"]),
                Paragraph(pct(summary["metrics"]["profit_margin"]), styles["KPI"]),
                Paragraph(f"{summary['metrics']['total_orders']:,}", styles["KPI"]),
            ],
            [
                Paragraph("<b>Average order value</b>", styles["Mini"]),
                Paragraph("<b>Return rate</b>", styles["Mini"]),
                Paragraph("<b>Returned amount</b>", styles["Mini"]),
                Paragraph("<b>Best month</b>", styles["Mini"]),
            ],
            [
                Paragraph(money(summary["metrics"]["avg_order_value"]), styles["KPI"]),
                Paragraph(pct(summary["metrics"]["return_rate"]), styles["KPI"]),
                Paragraph(money(summary["metrics"]["total_returns"]), styles["KPI"]),
                Paragraph(f"{summary['metrics']['best_month'][0]}", styles["KPI"]),
            ],
        ],
        colWidths=[doc.width / 4.0] * 4,
    )
    kpi_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE6F1")),
                ("BACKGROUND", (0, 2), (-1, 2), colors.HexColor("#DCE6F1")),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#A8B8CC")),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C6D2E0")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(kpi_table)
    story.append(Spacer(1, 0.18 * inch))

    story.append(Paragraph("Dashboard page briefings", styles["Subhead"]))
    pages = [
        (
            "1. Executive Overview",
            "The opening page is the business summary. It should show top-line KPI cards, a monthly revenue-versus-target trend, revenue by region, revenue by category, and slicers for year, region, segment, category, and sales channel.",
        ),
        (
            "2. Revenue Trends",
            "This page explains performance over time. Use line and area visuals to compare monthly revenue, YoY growth, and YTD progression, plus a waterfall or variance visual to show the gap to target.",
        ),
        (
            "3. Product Performance",
            "This page drills into product mix and profitability. Include a category-to-product matrix, a treemap or bar chart for category revenue, and a Top 10 products chart to surface the highest-value items.",
        ),
        (
            "4. Customer & Region Analysis",
            "This page focuses on where demand comes from. Use a regional map or bubble map, segment-level revenue bars, and a top customers table to identify the customers and geographies driving sales.",
        ),
        (
            "5. Returns & Profitability",
            "This page highlights leakage and margin quality. Show returned amount, return reasons, revenue versus profit by product, and a profitability matrix by region and category.",
        ),
    ]
    for title, desc in pages:
        story.append(Paragraph(title, styles["Subhead"]))
        story.append(Paragraph(desc, styles["BodySmall"]))

    story.append(PageBreak())
    story.append(Paragraph("What data was used", styles["TitleCustom"]))
    story.append(Paragraph("Source tables and purpose", styles["Subhead"]))
    for section in dictionary:
        story.append(Paragraph(section["title"], styles["Subhead"]))
        for item in section["items"]:
            story.append(Paragraph(item, styles["BulletCustom"], bulletText="-"))

    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("Model relationships", styles["Subhead"]))
    rel_table_data = [[
        Paragraph("<b>From</b>", styles["Mini"]),
        Paragraph("<b>Column</b>", styles["Mini"]),
        Paragraph("<b>To</b>", styles["Mini"]),
        Paragraph("<b>Column</b>", styles["Mini"]),
        Paragraph("<b>Cardinality</b>", styles["Mini"]),
    ]]
    for row in relationships:
        rel_table_data.append([Paragraph(cell, styles["Mini"]) for cell in row[:5]])
    rel_table = Table(rel_table_data, colWidths=[1.7 * inch, 1.1 * inch, 1.6 * inch, 1.05 * inch, 1.0 * inch])
    rel_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE6F1")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#A8B8CC")),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C6D2E0")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.append(rel_table)

    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph("Core measures used in the report", styles["Subhead"]))
    for name, expr, is_multiline in dax_measures:
        if name in {
            "Total Revenue",
            "Total Profit",
            "Profit Margin %",
            "Total Orders",
            "Average Order Value",
            "Revenue Target",
            "Revenue Variance",
            "YoY Revenue",
            "YTD Revenue",
            "Return Rate %",
        }:
            story.append(Paragraph(f"<b>{name}</b>: {expr}", styles["Mini"]))
        elif not is_multiline and len(name) < 30:
            story.append(Paragraph(f"<b>{name}</b>: {expr}", styles["Mini"]))

    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph("Build notes", styles["Subhead"]))
    build_notes = [
        "Import all seven CSV files into Power BI Desktop.",
        "Rename queries to match the model names used by the DAX measures.",
        "Set date, number, and decimal types in Power Query before loading the model.",
        "Create the relationships from the model table above.",
        "Mark Calendar as the date table.",
        "Apply the theme JSON and then build the five report pages from the blueprint.",
    ]
    for item in build_notes:
        story.append(Paragraph(item, styles["BulletCustom"], bulletText="-"))

    story.append(Spacer(1, 0.12 * inch))
    story.append(Paragraph("Coverage summary", styles["Subhead"]))
    coverage = [
        "Sales performance: revenue, cost, profit, margin, and average order value.",
        "Commercial goals: revenue, profit, and order targets plus variance to target.",
        "Time intelligence: monthly trend, YoY revenue, MTD, and YTD performance.",
        "Customer and market: segment, region, state, and city analysis.",
        "Product economics: product and category mix, profitability, and top sellers.",
        "Returns analysis: returned amount, reason, and return rate impact.",
    ]
    for item in coverage:
        story.append(Paragraph(item, styles["BulletCustom"], bulletText="-"))

    doc.build(story)


def draw_header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#C6D2E0"))
    canvas.setLineWidth(0.6)
    canvas.line(doc.leftMargin, LETTER[1] - 0.55 * inch, LETTER[0] - doc.rightMargin, LETTER[1] - 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#5A6B7D"))
    canvas.drawString(doc.leftMargin, 0.4 * inch, "Sales & Revenue Performance Dashboard Briefing")
    canvas.drawRightString(LETTER[0] - doc.rightMargin, 0.4 * inch, f"Page {doc.page}")
    canvas.restoreState()


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    build_doc()
    print(f"Wrote {OUT}")
