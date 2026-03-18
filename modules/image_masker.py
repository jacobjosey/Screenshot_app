from PIL import Image, ImageDraw

def mask_image(image_path, boxes):
    image = Image.open(image_path)
    draw = ImageDraw.Draw(image)

    for box in boxes:
        x, y, w, h = box.values()
        draw.rectangle([x, y, x+w, y+h], fill="black")

    return image
