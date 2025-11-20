# generate_images.py - Script para generar imágenes de placeholder
from PIL import Image, ImageDraw, ImageFont
import os

def generate_placeholder_images():
    categories = {
        'medicamentos': '#4e73df',
        'vitaminas': '#1cc88a', 
        'cuidado-personal': '#36b9cc',
        'bebes': '#f6c23e',
        'default': '#858796'
    }
    
    sizes = {
        'thumbnail': (150, 150),
        'small': (300, 300),
        'medium': (500, 500),
        'large': (800, 800)
    }
    
    for category, color in categories.items():
        category_path = f'static/images/productos/{category}'
        os.makedirs(category_path, exist_ok=True)
        
        for size_name, size in sizes.items():
            img = Image.new('RGB', size, color)
            draw = ImageDraw.Draw(img)
            
            # Agregar texto
            try:
                font = ImageFont.truetype("arial.ttf", min(size) // 8)
            except:
                font = ImageFont.load_default()
            
            text = f"{category.upper()}\n{size[0]}x{size[1]}"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            position = ((size[0] - text_width) // 2, (size[1] - text_height) // 2)
            draw.text(position, text, fill='white', font=font, align='center')
            
            img.save(f'{category_path}/{size_name}.jpg')
            print(f'Generada: {category_path}/{size_name}.jpg')

if __name__ == '__main__':
    generate_placeholder_images()