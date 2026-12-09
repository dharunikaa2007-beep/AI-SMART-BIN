import os
import random
from PIL import Image, ImageDraw
from tqdm import tqdm

# Create folders for the 4 categories
categories = ['organic', 'paper', 'plastic', 'metal']
for cat in categories:
    os.makedirs(f"dataset/{cat}", exist_ok=True)

def create_synthetic_waste(category, save_path):
    # Dark gray background (inside of a bin)
    img = Image.new('RGB', (224, 224), color=(40, 40, 40))
    draw = ImageDraw.Draw(img)
    
    # Logic for different types of waste
    if category == 'organic': # Brown/Greenish blobs
        color = (random.randint(70, 110), random.randint(50, 90), 30)
        draw.chord([50, 50, 170, 170], start=0, end=random.randint(180, 360), fill=color)
    elif category == 'paper': # White squares/rectangles
        color = (240, 240, 240)
        draw.rectangle([60, 60, 160, 140], fill=color)
    elif category == 'plastic': # Blue/Clear circles
        color = (100, 150, 255)
        draw.ellipse([70, 70, 150, 150], fill=color)
    elif category == 'metal': # Silver/Gray squares
        color = (192, 192, 192)
        draw.polygon([(112, 40), (180, 112), (112, 184), (44, 112)], fill=color)

    img.save(save_path)

print("Generating 2,000 synthetic images...")
for cat in categories:
    for i in tqdm(range(500)):
        create_synthetic_waste(cat, f"dataset/{cat}/{cat}_{i}.jpg")