from PIL import Image
import pytesseract
import os
import sys

# 👇 FIX for EXE + normal run
def get_tesseract_path():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.getcwd()

    return os.path.join(base_path, "tesseract", "tesseract.exe")

pytesseract.pytesseract.tesseract_cmd = get_tesseract_path()

def extract_text(image_path):
    image = Image.open(image_path)

    data = pytesseract.image_to_data(
        image,
        output_type=pytesseract.Output.DICT
    )

    return data