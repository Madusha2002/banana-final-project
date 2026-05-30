from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, ListFlowable, 
    ListItem, Image, Table, TableStyle, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import os


PRIMARY_GREEN = colors.HexColor("#065f46")  
ACCENT_GREEN = colors.HexColor("#ecfdf5")   
TEXT_GREY = colors.HexColor("#374151")     
BORDER_GREY = colors.HexColor("#e5e7eb")   

PDF_DIR = "app/uploads/reports"
os.makedirs(PDF_DIR, exist_ok=True)

def generate_fruit_report_pdf(user_id, disease, confidence, details, ai_precautions, image_path):
    file_path = f"{PDF_DIR}/fruit_report_user_{user_id}.pdf"
    doc = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )

    styles = getSampleStyleSheet()
    
   
    title_style = ParagraphStyle(
        "ModernTitle",
        parent=styles["Title"],
        fontSize=24,
        textColor=PRIMARY_GREEN,
        spaceAfter=20,
        alignment=TA_LEFT,
        fontName="Helvetica-Bold"
    )

    section_style = ParagraphStyle(
        "ModernSection",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=PRIMARY_GREEN,
        spaceBefore=15,
        spaceAfter=8,
        fontName="Helvetica-Bold",
        borderPadding=(0, 0, 2, 0),
    )

    body_style = ParagraphStyle(
        "ModernBody",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        textColor=TEXT_GREY,
        fontName="Helvetica"
    )

    story = []

   
    header_data = [[ " BANANA HEALTH ANALYSIS REPORT", ""]]
    header_table = Table(header_data, colWidths=[14*cm, 4*cm])
    header_table.setStyle(TableStyle([
        ('TEXTCOLOR', (0,0), (-1,-1), PRIMARY_GREEN),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 16),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LINEBELOW', (0,0), (-1,0), 2, PRIMARY_GREEN),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 20))

   
    img = None
    if os.path.exists(image_path):
        
        img = Image(image_path, width=5*cm, height=5*cm, kind='proportional')

    # Confidence calculation for the UI
    conf_color = colors.green if confidence > 75 else colors.orange
    
    summary_data = [
        [Paragraph(f"<b>Detected Condition:</b><br/><font size=14 color={PRIMARY_GREEN}>{disease.replace('_', ' ').title()}</font>", body_style)],
        [Paragraph(f"<b>Confidence Score:</b> {confidence}%", body_style)],
        [Spacer(1, 5)],
        # Mini Confidence Bar
        [Table([[""]], colWidths=[(confidence/100)*4*cm], rowHeights=[4], 
               style=[('BACKGROUND', (0,0), (-1,-1), conf_color), ('ROUNDEDCORNERS', [2,2,2,2])])]
    ]
    
    summary_col = Table(summary_data, colWidths=[8*cm])
    
    
    main_table = Table([[img, summary_col]], colWidths=[6*cm, 10*cm])
    main_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), ACCENT_GREEN),
        ('ROUNDEDCORNERS', [10, 10, 10, 10]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 15),
        ('TOPPADDING', (0,0), (-1,-1), 15),
        ('BOTTOMPADDING', (0,0), (-1,-1), 15),
    ]))
    story.append(main_table)
    story.append(Spacer(1, 20))

    
    story.append(Paragraph("Diagnostic Overview", section_style))
    story.append(Paragraph(details.get("description", "No description available."), body_style))
    story.append(Spacer(1, 15))

    
    def create_list_section(title, items):
        p_title = Paragraph(f"<b>{title}</b>", body_style)
        if not items:
            items = ["No specific data available"]
        
        list_items = [ListItem(Paragraph(item, body_style), leftIndent=10, bulletColor=PRIMARY_GREEN) for item in items]
        return [p_title, ListFlowable(list_items, bulletType='bullet', leftIndent=20)]

    
    story.append(Paragraph("Action Plan", section_style))
    
    treatment_data = [
        [create_list_section(" Natural Solutions", details.get("natural_remedies", [])),
         create_list_section(" Chemical Control", details.get("chemical_treatment", []))]
    ]
    
    t_table = Table(treatment_data, colWidths=[9*cm, 9*cm])
    t_table.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_table)

    
    story.append(Spacer(1, 15))
    story.append(Paragraph("🤖 AI Intelligence Recommendations", section_style))
    
    ai_box = Table([[Paragraph(ai_precautions.replace("\n", "<br/>"), body_style)]], colWidths=[17.5*cm])
    ai_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.whitesmoke),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_GREY),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(ai_box)

    
    story.append(Spacer(1, 30))
    disclaimer_style = ParagraphStyle("Disclaimer", parent=body_style, fontSize=8, textColor=colors.grey, alignment=TA_CENTER)
    story.append(Paragraph("<b>Disclaimer:</b> This AI-generated report is for educational purposes and decision support. Always consult with an agricultural specialist for critical crop management.", disclaimer_style))

    doc.build(story)
    return file_path