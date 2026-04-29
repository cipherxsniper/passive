from PIL import Image, ImageDraw, ImageFont
import random

def create_thumbnail(text, path):
    img = Image.new("RGB", (1280, 720), color=(random.randint(0,255),50,80))

    draw = ImageDraw.Draw(img)

    draw.text((100, 300), text[:60], fill="white")

    img.save(path)

    return path
