import easyocr

reader = easyocr.Reader(['en'], gpu=False)

image_path = "data/sample_invoice_01.png"

results = reader.readtext(image_path)

for result in results:
    print(result[1])