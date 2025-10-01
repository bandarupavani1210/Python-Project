# imports module
from reportlab.platypus import SimpleDocTemplate, Table, Paragraph, TableStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

# Ask user how many records they want
n = int(input("Enter number of items: "))

# Table header
DATA = [["Date", "Name", "Subscription", "Price (Rs.)"]]

# Take runtime input for each row
for i in range(n):
    print(f"\nEnter details for item {i+1}:")
    date = input("Date (DD/MM/YYYY): ")
    name = input("Name of course/item: ")
    subscription = input("Subscription type: ")
    price = input("Price (Rs.): ")
    DATA.append([date, name, subscription, price])

# Ask for subtotal, discount, total
subtotal = input("\nEnter Sub Total: ")
discount = input("Enter Discount: ")
total = input("Enter Final Total: ")

# Add summary rows
DATA.append(["Sub Total", "", "", subtotal])
DATA.append(["Discount", "", "", discount])
DATA.append(["Total", "", "", total])

# creating a Base Document Template of page size A4
pdf = SimpleDocTemplate("receipt.pdf", pagesize=A4)

# standard stylesheet defined within reportlab itself
styles = getSampleStyleSheet()

# fetching the style of Top level heading (Heading1)
title_style = styles["Heading1"]

# 0: left, 1: center, 2: right
title_style.alignment = 1

# creating the paragraph with the heading text and passing the styles of it
title = Paragraph("Receipt", title_style)

# creates a Table Style object
style = TableStyle(
    [
        ("BOX", (0, 0), (-1, -1), 1, colors.black),
        ("GRID", (0, 0), (4, 4), 1, colors.black),
        ("BACKGROUND", (0, 0), (3, 0), colors.white),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BACKGROUND", (0, 1), (-1, -1), colors.white),
    ]
)

# creates a table object and passes the style to it
table = Table(DATA, style=style)

# final step which builds the actual pdf
pdf.build([title, table])

print("\n✅ Receipt generated successfully as 'receipt.pdf'")
