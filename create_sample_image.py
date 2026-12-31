import fitz

pdf = fitz.open("data/sample_invoice_01.pdf")

page = pdf[0]

pix = page.get_pixmap(dpi=200)

pix.save("data/sample_invoice_01.png")

pdf.close()

print("Sample invoice image created!")