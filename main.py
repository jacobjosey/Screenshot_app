from modules.detector import start_detection
from modules.ocr_reader import extract_text
from modules.sensitive_detector import detect_sensitive
from modules.image_masker import mask_image
from modules.storage import save_image

SCREENSHOT_FOLDER = r"C:\Users\jacob\OneDrive\Pictures\Screenshots"

def process_screenshot(image_path):
    print(" Processing:", image_path)

    text_data = extract_text(image_path)
    sensitive_boxes = detect_sensitive(text_data)

    if not sensitive_boxes:
        print("ℹ No sensitive data found\n")
        return

    masked_image = mask_image(image_path, sensitive_boxes)
    save_image(masked_image)

    print(" Screenshot protected\n")

if __name__ == "__main__":
    start_detection(SCREENSHOT_FOLDER, process_screenshot)
