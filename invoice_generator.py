import os
from datetime import datetime
from openpyxl import load_workbook
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

workbook = load_workbook("orders.xlsx")
sheet = workbook.active

os.makedirs("invoices", exist_ok=True)

invoice_number = 1001

for row in sheet.iter_rows(min_row=2, values_only=True):
    customer, product, price = row

    filename = f"invoices/{customer}.pdf"

    pdf = canvas.Canvas(filename)

    pdf.setTitle(f"Invoice {invoice_number}")

    pdf.setFont("Helvetica-Bold", 24)
    pdf.drawString(2*cm, 27*cm, "INVOICE")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(2*cm, 26*cm, f"Invoice #: {invoice_number}")
    pdf.drawString(2*cm, 25.3*cm, f"Date: {datetime.now().strftime('%Y-%m-%d')}")

    pdf.line(2*cm, 24.8*cm, 18*cm, 24.8*cm)

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(2*cm, 23.5*cm, "Customer")
    pdf.setFont("Helvetica", 13)
    pdf.drawString(6*cm, 23.5*cm, customer)

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(2*cm, 22.2*cm, "Product")
    pdf.setFont("Helvetica", 13)
    pdf.drawString(6*cm, 22.2*cm, product)

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(2*cm, 20.9*cm, "Price")
    pdf.setFont("Helvetica", 13)
    pdf.drawString(6*cm, 20.9*cm, f"${price}")

    pdf.line(2*cm, 20.2*cm, 18*cm, 20.2*cm)

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(2*cm, 18.8*cm, f"TOTAL: ${price}")

    pdf.setFont("Helvetica-Oblique", 12)
    pdf.drawString(2*cm, 16.5*cm, "Thank you for your business!")

    pdf.save()

    invoice_number += 1

print("✅ Professional invoices created successfully!")