from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_invoice(invoice_number, customer_name, customer_address, items, tax_rate=0.18):
    file_name = f"Invoice_{invoice_number}.pdf"
    c = canvas.Canvas(file_name, pagesize=LETTER)
    width, height = LETTER

    # Header
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, "INVOICE")

    # Company info
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, "Your Company Name")
    c.drawString(50, height - 100, "123, Business Street")
    c.drawString(50, height - 115, "City, State - ZIP")
    c.drawString(50, height - 130, "Phone: 1234567890")

    # Invoice info
    c.drawString(350, height - 80, f"Invoice #: {invoice_number}")
    c.drawString(350, height - 100, f"Date: {datetime.now().strftime('%d-%m-%Y')}")

    # Customer info
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 170, "Bill To:")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 185, customer_name)
    c.drawString(50, height - 200, customer_address)

    # Table headers
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 230, "Item")
    c.drawString(250, height - 230, "Quantity")
    c.drawString(330, height - 230, "Unit Price")
    c.drawString(420, height - 230, "Total")

    # Table content
    c.setFont("Helvetica", 12)
    y = height - 250
    subtotal = 0

    for item in items:
        name, qty, unit_price = item
        total = qty * unit_price
        subtotal += total

        c.drawString(50, y, name)
        c.drawString(250, y, str(qty))
        c.drawString(330, y, f"₹{unit_price:.2f}")
        c.drawString(420, y, f"₹{total:.2f}")
        y -= 20

    # Totals
    tax = subtotal * tax_rate
    grand_total = subtotal + tax

    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(330, y, "Subtotal:")
    c.drawString(420, y, f"₹{subtotal:.2f}")

    y -= 20
    c.drawString(330, y, f"Tax ({int(tax_rate * 100)}%):")
    c.drawString(420, y, f"₹{tax:.2f}")

    y -= 20
    c.drawString(330, y, "Grand Total:")
    c.drawString(420, y, f"₹{grand_total:.2f}")

    # Footer
    c.setFont("Helvetica", 10)
    c.drawString(50, 50, "Thank you for your business!")

    c.save()
    print(f"Invoice saved as '{file_name}'")

# 🧪 Example usage:
invoice_number = "001"
customer_name = "Rahul Sharma"
customer_address = "A-12, Model Town, Delhi"
items = [
    ("Website Design", 1, 12000),
    ("Hosting (1 year)", 1, 3000),
    ("Domain Registration", 1, 800)
]

generate_invoice(invoice_number, customer_name, customer_address, items)


