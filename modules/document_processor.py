import fitz
import cv2
import numpy as np


# Initialize OCR reader only once
_reader = None


def get_ocr_reader():

    global _reader

    if _reader is None:
        import easyocr
        _reader = easyocr.Reader(['en'], gpu=False)
    return _reader


def preprocess_image(image):

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Reduce noise
    denoised = cv2.GaussianBlur(gray, (3, 3), 0)

    # Improve text visibility
    processed = cv2.adaptiveThreshold(
        denoised,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    return processed


def extract_text_from_image(image_file):

    try:
        image_bytes = np.frombuffer(
            image_file.read(),
            np.uint8
        )

        image = cv2.imdecode(
            image_bytes,
            cv2.IMREAD_COLOR
        )

        if image is None:
            return "Error: Unable to read image."

        processed_image = preprocess_image(image)

        reader = get_ocr_reader()

        results = reader.readtext(processed_image)

        extracted_text = "\n".join(
            [result[1] for result in results]
        )

        return extracted_text

    except Exception as e:
        return f"Image OCR error: {str(e)}"


def extract_text_from_pdf(pdf_file):

    try:
        document = fitz.open(
            stream=pdf_file.read(),
            filetype="pdf"
        )

        extracted_text = ""

        reader = None

        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text().strip()

            # If no digital text exists, use OCR
            if not page_text:

                if reader is None:
                    reader = get_ocr_reader()

                pix = page.get_pixmap(dpi=200)

                image_bytes = np.frombuffer(
                    pix.tobytes("png"),
                    np.uint8
                )

                image = cv2.imdecode(
                    image_bytes,
                    cv2.IMREAD_COLOR
                )

                processed_image = preprocess_image(image)

                results = reader.readtext(processed_image)

                page_text = "\n".join(
                    [result[1] for result in results]
                )

            extracted_text += (
                f"\n--- Page {page_number} ---\n"
                f"{page_text}\n"
            )

        document.close()

        return extracted_text.strip()

    except Exception as e:
        return f"PDF extraction error: {str(e)}"