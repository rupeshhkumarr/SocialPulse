import os
import io
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak

def create_pdf_report(metrics: dict, chart_paths: dict, insights: dict) -> bytes:
    """
    Generates a professional PDF report containing the KPIs, Charts, and AI Insights.
    Returns the PDF as a byte stream in memory.
    """
    buffer = io.BytesIO()
    
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        name='TitleStyle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor("#1A365D"),
        spaceAfter=20,
        alignment=1 # Center
    )
    
    heading_style = ParagraphStyle(
        name='HeadingStyle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor("#2B6CB0"),
        spaceAfter=10,
        spaceBefore=15
    )
    
    normal_style = styles['Normal']
    normal_style.fontSize = 11
    normal_style.spaceAfter = 8
    normal_style.leading = 14
    
    elements = []
    
    # 1. Cover / Title
    elements.append(Spacer(1, 100))
    elements.append(Paragraph("SocialPulse Analytics Report", title_style))
    elements.append(Paragraph("AI-Powered Social Media Performance Summary", styles['Title']))
    elements.append(PageBreak())
    
    # 2. Executive Summary
    elements.append(Paragraph("Executive Summary", heading_style))
    elements.append(Paragraph(insights.get("Executive Summary", "No summary provided."), normal_style))
    elements.append(Spacer(1, 15))
    
    # 3. KPI Summary Table
    elements.append(Paragraph("Key Performance Indicators", heading_style))
    
    kpi_data = [
        ["Metric", "Value"],
        ["Total Reach", f"{metrics.get('Total Reach', 0):,}"],
        ["Total Engagement", f"{metrics.get('Total Engagement', 0):,}"],
        ["Engagement Rate", f"{metrics.get('Engagement Rate', 0)}%"],
        ["Average Engagement/Post", f"{metrics.get('Average Engagement Per Post', 0)}"],
        ["Top Platform", str(metrics.get('Top Platform', 'N/A'))],
        ["Growth Percentage", f"{metrics.get('Growth Percentage', 0)}%"]
    ]
    
    kpi_table = Table(kpi_data, colWidths=[250, 150])
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#2B6CB0")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor("#EBF8FF")),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ('FONTSIZE', (0, 1), (-1, -1), 11),
        ('PADDING', (0, 1), (-1, -1), 8),
    ]))
    
    elements.append(kpi_table)
    elements.append(Spacer(1, 20))
    
    # 4. Key Insights & Recommendations
    elements.append(Paragraph("Key Insights", heading_style))
    # Replace markdown bullets with bullet points or just text
    insights_text = insights.get("Key Insights", "").replace('*', '•')
    elements.append(Paragraph(insights_text, normal_style))
    
    elements.append(Paragraph("Recommendations", heading_style))
    recs_text = insights.get("Recommendations", "").replace('*', '•')
    elements.append(Paragraph(recs_text, normal_style))
    elements.append(PageBreak())
    
    # 5. Charts Section
    elements.append(Paragraph("Performance Visualizations", title_style))
    
    if os.path.exists(chart_paths.get("reach_trend", "")):
        elements.append(Paragraph("Reach Trend", heading_style))
        elements.append(Image(chart_paths["reach_trend"], width=450, height=225))
        elements.append(Spacer(1, 20))
        
    if os.path.exists(chart_paths.get("engagement_trend", "")):
        elements.append(Paragraph("Engagement Trend", heading_style))
        elements.append(Image(chart_paths["engagement_trend"], width=450, height=225))
        elements.append(PageBreak())
        
    if os.path.exists(chart_paths.get("platform_comparison", "")):
        elements.append(Paragraph("Platform Comparison", heading_style))
        elements.append(Image(chart_paths["platform_comparison"], width=450, height=225))

    doc.build(elements)
    
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
