from PIL import Image
from collections import Counter

def get_gold_colors(image_path, num_colors=10):
    try:
        image = Image.open(image_path)
        # image = image.resize((150, 150))  # Don't resize too much to miss text
        pixels = list(image.getdata())
        
        gold_pixels = []
        for p in pixels:
            r, g, b = p[0], p[1], p[2]
            # Simple heuristic for gold-ish colors: High Red, Medium Green, Low Blue
            # And not too bright (white) or too dark (black)
            if r > 160 and g > 120 and b < 100 and r > b + 40:
                gold_pixels.append(p)
        
        if not gold_pixels:
            return []

        counts = Counter(gold_pixels)
        common = counts.most_common(num_colors)
        return common
    except Exception as e:
        print(f"Error: {e}")
        return []

colors = get_gold_colors('Mom and baby cover.png')
for color, count in colors:
    if len(color) == 4:
         print(f"Color: {color}, Count: {count}, Hex: #{color[0]:02x}{color[1]:02x}{color[2]:02x}")
    else:
         print(f"Color: {color}, Count: {count}, Hex: #{color[0]:02x}{color[1]:02x}{color[2]:02x}")
