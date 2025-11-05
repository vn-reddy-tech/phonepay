from PIL import Image, ImageDraw, ImageFont
import os

def create_icon():
    img = Image.new('RGB', (512, 512), color=(95, 37, 159))
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 200)
    except:
        font = ImageFont.load_default()
    
    text = "₹"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (512 - text_width) / 2 - bbox[0]
    y = (512 - text_height) / 2 - bbox[1]
    
    draw.text((x, y), text, fill=(255, 255, 255), font=font)
    img.save('assets/images/icon.png')
    print('Icon created')

def create_favicon():
    img = Image.new('RGB', (48, 48), color=(95, 37, 159))
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 32)
    except:
        font = ImageFont.load_default()
    
    text = "₹"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (48 - text_width) / 2 - bbox[0]
    y = (48 - text_height) / 2 - bbox[1]
    
    draw.text((x, y), text, fill=(255, 255, 255), font=font)
    img.save('assets/images/favicon.png')
    print('Favicon created')

create_icon()
create_favicon()
