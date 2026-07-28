from PIL import Image


class ImageAnalyzer:

    def analyze(self, image_path):

        try:
            image = Image.open(image_path)

            width, height = image.size

            return (
                f"Imagine analizată.\n"
                f"Dimensiune: {width}x{height} pixeli."
            )

        except Exception as e:
            return f"Eroare la analizarea imaginii: {e}"