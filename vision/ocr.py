import pytesseract

from core.config import Config


class OCR:

    def __init__(self):

        pytesseract.pytesseract.tesseract_cmd = Config.TESSERACT_PATH


    def extract_text(self, image_path):

        try:

            text = pytesseract.image_to_string(
                image_path,
                lang="eng"
            )

            return text.strip()


        except Exception as e:

            return f"Eroare OCR: {e}"