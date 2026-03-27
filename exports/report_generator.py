import io
from datetime import datetime

def generate_pdf_report(df, perf: dict, info: dict, ticker: str) -> bytes:
    """
    Generate a PDF analysis report.
    Uses reportlab if available, falls back to a plain-text PDF skeleton.
    """
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
        from reportlab.lib.enums import TA_CENTER, TA_LEFT

        buf = io.BytesIO()
        doc = SimpleDocTemplate(buf, pagesize=A4,
                                rightMargin=0.75*inch, leftMargin=0.75*inch,
                                topMargin=0.75*inch, bottomMargin=0.75*inch)

        styles = getSampleStyleSheet()
        story  = []

        # Title
        title_style = ParagraphStyle("Title", parent=styles["Normal"],
            fontSize=22, fontName="Helvetica-Bold",
            textColor=colors.HexColor("#0a0e1a"), alignment=TA_CENTER, spaceAfter=4)
        sub_style = ParagraphStyle("Sub", parent=styles["Normal"],
            fontSize=10, fontName="Helvetica",
            textColor=colors.HexColor("#64748b"), alignment=TA_CENTER, spaceAfter=20)
        section_style = ParagraphStyle("Section", parent=styles["Normal"],
            fontSize=12, fontName="Helvetica-Bold",
            textColor=colors.HexColor("#7c3aed"), spaceBefore=14, spaceAfter=8)
        body_style = ParagraphStyle("Body", parent=styles["Normal"],
            fontSize=10, fontName="Helvetica",
            textColor=colors.HexColor("#1e293b"), spaceAfter=6)

        story.append(Paragraph(f"StockPulse Pro — Analysis Report", title_style))
        story.append(Paragraph(f"{ticker.upper()} · {info.get('shortName','')}", sub_style))
        story.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}", sub_style))
        story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#e2e8f0")))
        story.append(Spacer(1, 12))

        # Company Overview
        story.append(Paragraph("Company Overview", section_style))
        overview_data = [
            ["Field", "Value"],
            ["Sector",     info.get("sector", "N/A")],
            ["Industry",   info.get("industry", "N/A")],
            ["Exchange",   info.get("exchange", "N/A")],
            ["Country",    info.get("country", "N/A")],
            ["Employees",  str(info.get("fullTimeEmployees", "N/A"))],
        ]
        t = Table(overview_data, colWidths=[2.5*inch, 4*inch])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#7c3aed")),
            ("TEXTCOLOR",  (0,0), (-1,0), colors.white),
            ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
            ("FONTSIZE",   (0,0), (-1,-1), 9),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.HexColor("#f8fafc"), colors.white]),
            ("GRID",       (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
            ("LEFTPADDING", (0,0), (-1,-1), 8),
            ("RIGHTPADDING",(0,0), (-1,-1), 8),
            ("TOPPADDING",  (0,0), (-1,-1), 5),
            ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ]))
        story.append(t)
        story.append(Spacer(1, 10))

        # Performance Summary
        story.append(Paragraph("Performance Summary", section_style))
        perf_rows = [["Metric", "Value"]] + [[k, str(v)] for k, v in perf.items()]
        t2 = Table(perf_rows, colWidths=[3*inch, 3.5*inch])
        t2.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0a0e1a")),
            ("TEXTCOLOR",  (0,0), (-1,0), colors.HexColor("#00d4ff")),
            ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
            ("FONTSIZE",   (0,0), (-1,-1), 9),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.HexColor("#f8fafc"), colors.white]),
            ("GRID",       (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
            ("LEFTPADDING", (0,0), (-1,-1), 8),
            ("RIGHTPADDING",(0,0), (-1,-1), 8),
            ("TOPPADDING",  (0,0), (-1,-1), 5),
            ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ]))
        story.append(t2)
        story.append(Spacer(1, 10))

        # Disclaimer
        story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e2e8f0")))
        story.append(Spacer(1, 8))
        disclaimer = ParagraphStyle("Disc", parent=styles["Normal"],
            fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#94a3b8"), alignment=TA_CENTER)
        story.append(Paragraph(
            "This report is for informational purposes only and does not constitute financial advice. "
            "Past performance is not indicative of future results. Always do your own research.",
            disclaimer
        ))

        doc.build(story)
        return buf.getvalue()

    except ImportError:
        # Fallback: return simple text as bytes
        content = f"""StockPulse Pro - Analysis Report
================================
Ticker: {ticker.upper()}
Company: {info.get('shortName', 'N/A')}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

PERFORMANCE SUMMARY
-------------------
"""
        for k, v in perf.items():
            content += f"{k}: {v}\n"
        content += "\n\nNote: Install reportlab for full PDF reports: pip install reportlab"
        return content.encode("utf-8")
