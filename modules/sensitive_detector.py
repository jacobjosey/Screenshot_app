import re

PHONE = re.compile(r'\b[6-9]\d{9}\b')
EMAIL = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}')
OTP = re.compile(r'\b\d{4,6}\b')

def detect_sensitive(data):
    boxes = []

    for i, word in enumerate(data["text"]):
        word = word.strip()

        if PHONE.search(word) or EMAIL.search(word) or OTP.search(word):
            boxes.append({
                "x": data["left"][i],
                "y": data["top"][i],
                "w": data["width"][i],
                "h": data["height"][i]
            })

    return boxes
