import os
import datetime

OUTPUT_DIR = "app_storage/protected_screenshots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_image(image):
    name = datetime.datetime.now().strftime("protected_%Y%m%d_%H%M%S.png")
    path = os.path.join(OUTPUT_DIR, name)
    image.save(path)
    print(" Saved:", path)
