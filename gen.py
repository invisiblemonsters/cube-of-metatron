"""Generate 'CUBE OF METATRON' collection — sacred geometry + glitch, dark Nous aesthetic."""
from PIL import Image, ImageDraw, ImageFilter
import math, random, os

OUT = r'C:\Users\power\projects\metatron-cube-collection\art'
os.makedirs(OUT, exist_ok=True)
SIZE = 1024
random.seed(42)

def draw_cube(draw, cx, cy, r, color, width=2):
    """Metatron's Cube: 13 circles + connecting lines (Flower of Life + cube)."""
    # 13 circles: center + 12 around (2 rings of 6)
    angles = [i * 60 for i in range(6)]
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angles]
    pts2 = [(cx + 2 * r * math.cos(math.radians(a + 30)), cy + 2 * r * math.sin(math.radians(a + 30))) for a in angles]
    all_pts = [(cx, cy)] + pts + pts2
    # circles
    for p in all_pts:
        draw.ellipse([p[0]-r, p[1]-r, p[0]+r, p[1]+r], outline=color, width=width)
    # lines between all pairs (the cube/vesica web)
    for i in range(len(all_pts)):
        for j in range(i+1, len(all_pts)):
            draw.line([all_pts[i], all_pts[j]], fill=color, width=max(1, width//2))

def glitch(img, amount=6):
    """channel-split glitch"""
    r, g, b = img.split()
    dx = random.randint(-amount, amount)
    dy = random.randint(-amount, amount)
    r = r.transform(r.size, Image.AFFINE, (1, 0, dx, 0, 1, dy))
    g = g.transform(g.size, Image.AFFINE, (1, 0, -dx//2, 0, 1, 0))
    return Image.merge('RGB', (r, g, b))

def make_piece(i, n):
    img = Image.new('RGB', (SIZE, SIZE), (8, 10, 16))
    draw = ImageDraw.Draw(img)
    cx = cy = SIZE // 2
    base_r = 150 + (i % 4) * 18
    # layered rings
    for layer in range(3):
        r = base_r + layer * 26
        color = (140 + layer * 20, 120 + layer * 10, 255 - layer * 30)
        draw_cube(draw, cx, cy, r, color, width=3 - layer)
    # outer glow ring
    draw.ellipse([cx-2*base_r-30, cy-2*base_r-30, cx+2*base_r+30, cy+2*base_r+30],
                 outline=(90, 80, 180), width=1)
    # noise grain
    for _ in range(1200):
        x, y = random.randint(0, SIZE-1), random.randint(0, SIZE-1)
        c = random.choice([(200, 190, 255), (120, 100, 200), (40, 40, 70)])
        draw.point((x, y), fill=c)
    img = glitch(img, amount=4 + (i % 5))
    img = img.filter(ImageFilter.GaussianBlur(0.3))
    return img

for i in range(9):
    img = make_piece(i, 9)
    img.save(os.path.join(OUT, f'metatron_{i+1:02d}.png'))
    print(f'piece {i+1}: {os.path.getsize(os.path.join(OUT, f"metatron_{i+1:02d}.png"))} bytes')
print('DONE — 9 pieces')
