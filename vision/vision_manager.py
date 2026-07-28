from vision.ocr import OCR
from vision.image_analyzer import ImageAnalyzer


class VisionManager:

    def __init__(self):

        self.ocr = OCR()

        self.analyzer = ImageAnalyzer()



    def analyze_image(self, path):

        result = self.analyzer.analyze(
            path
        )

        text = self.ocr.extract_text(
            path
        )


        return {
            "analysis": result,
            "text": text
        }