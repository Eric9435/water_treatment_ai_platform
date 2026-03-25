from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas


def build_pdf_report(title: str, sections: dict[str, list[str]]) -> bytes:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    pdf.setFillColor(colors.darkblue)
    pdf.rect(0, height - 70, width, 70, fill=1, stroke=0)

    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(40, height - 45, title)

    y = height - 95
    pdf.setFillColor(colors.black)

    for section_title, lines in sections.items():
        if y < 100:
            pdf.showPage()
            y = height - 50

        pdf.setFont("Helvetica-Bold", 12)
        pdf.setFillColor(colors.darkblue)
        pdf.drawString(40, y, section_title)
        y -= 18

        pdf.setFont("Helvetica", 10)
        pdf.setFillColor(colors.black)

        for line in lines:
            if y < 70:
                pdf.showPage()
                y = height - 50
            pdf.drawString(50, y, f"- {str(line)[:110]}")
            y -= 14

        y -= 8

    pdf.save()
    buffer.seek(0)
    return buffer.read()
