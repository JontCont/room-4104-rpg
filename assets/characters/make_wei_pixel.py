from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT = Path(__file__).parent
W, H = 32, 48

# Deep blue / black-night palette
C = {
    "outline": (5, 8, 14, 255),
    "hair": (13, 17, 27, 255),
    "hair_hi": (62, 83, 116, 255),
    "skin": (216, 191, 165, 255),
    "skin_sh": (169, 138, 114, 255),
    "bag": (122, 105, 105, 255),
    "shirt": (38, 52, 74, 255),
    "shirt_hi": (61, 88, 120, 255),
    "shirt_sh": (24, 34, 52, 255),
    "pants": (36, 45, 62, 255),
    "shoes": (12, 16, 24, 255),
    "badge": (184, 199, 214, 255),
    "torch": (18, 22, 30, 255),
    "lens": (226, 238, 245, 255),
    "shadow": (0, 0, 0, 110),
}

def rect(d, x, y, w, h, color):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=C[color])

def px(d, x, y, color):
    d.point((x, y), fill=C[color])

def poly(d, pts, color):
    d.polygon(pts, fill=C[color])

def draw_legs(d, frame, side=False):
    # frame: -1, 0, 1
    if not side:
        lift_l = 2 if frame == -1 else 0
        lift_r = 2 if frame == 1 else 0
        # trousers
        rect(d, 11, 35, 5, 9 - lift_l, "pants")
        rect(d, 17, 35, 5, 9 - lift_r, "pants")
        rect(d, 11, 35, 1, 9 - lift_l, "outline")
        rect(d, 21, 35, 1, 9 - lift_r, "outline")
        # shoes
        rect(d, 10, 44 - lift_l, 7, 3, "shoes")
        rect(d, 16, 44 - lift_r, 7, 3, "shoes")
        rect(d, 10, 44 - lift_l, 7, 1, "hair_hi")
        rect(d, 16, 44 - lift_r, 7, 1, "hair_hi")
    else:
        # side stride, facing right
        if frame == 0:
            rect(d, 13, 35, 5, 9, "pants")
            rect(d, 18, 35, 5, 9, "pants")
            rect(d, 12, 44, 8, 3, "shoes")
            rect(d, 18, 44, 8, 3, "shoes")
        elif frame == 1:
            poly(d, [(14,35),(19,35),(23,43),(19,44),(15,39)], "pants")
            poly(d, [(13,35),(17,35),(13,43),(9,42),(11,38)], "pants")
            rect(d, 19, 43, 8, 3, "shoes")
            rect(d, 6, 42, 8, 3, "shoes")
        else:
            poly(d, [(14,35),(19,35),(15,43),(11,42),(12,38)], "pants")
            poly(d, [(16,35),(21,35),(25,42),(21,43),(17,39)], "pants")
            rect(d, 8, 42, 8, 3, "shoes")
            rect(d, 21, 42, 8, 3, "shoes")

def draw_torso_front(d, bob, back=False):
    y = 22 + bob
    # shirt body, slightly tapered
    poly(d, [(10,y),(22,y),(23,y+13),(9,y+13)], "shirt")
    rect(d, 9, y+12, 15, 2, "shirt_sh")
    rect(d, 10, y, 2, 13, "shirt_hi")
    rect(d, 21, y, 2, 13, "shirt_sh")
    if not back:
        # collar + skin V
        poly(d, [(13,y),(19,y),(16,y+4)], "skin")
        poly(d, [(12,y),(15,y),(16,y+4),(13,y+3)], "shirt_sh")
        poly(d, [(20,y),(17,y),(16,y+4),(19,y+3)], "shirt_sh")
        # buttons and badge/pocket
        for yy in range(y+5, y+12, 3):
            px(d, 16, yy, "badge")
        rect(d, 19, y+5, 3, 2, "badge")
        rect(d, 10, y+7, 3, 3, "shirt_sh")
    else:
        rect(d, 15, y+2, 2, 11, "shirt_sh")
        rect(d, 11, y+3, 10, 1, "shirt_hi")

def draw_arms_front(d, frame, bob, back=False):
    y = 23 + bob
    swing = frame
    # left arm
    rect(d, 6, y, 4, 10 + swing, "shirt")
    rect(d, 6, y, 1, 10 + swing, "shirt_hi")
    rect(d, 6, y+10+swing, 4, 3, "skin")
    # right arm holding torch lower
    rect(d, 23, y, 4, 10 - swing, "shirt")
    rect(d, 26, y, 1, 10 - swing, "shirt_sh")
    rect(d, 23, y+10-swing, 4, 3, "skin")
    # flashlight in right hand, lens toward viewer/down
    ty = y + 11 - swing
    rect(d, 24, ty-1, 6, 6, "torch")
    rect(d, 29, ty, 3, 4, "lens")
    px(d, 30, ty+1, "badge")

def draw_head_front(d, bob):
    y = bob
    # ears and face
    rect(d, 7, 13+y, 3, 5, "skin_sh")
    rect(d, 23, 13+y, 3, 5, "skin_sh")
    poly(d, [(10,7+y),(22,7+y),(24,11+y),(23,19+y),(20,23+y),(12,23+y),(9,19+y),(8,11+y)], "skin")
    rect(d, 21, 12+y, 2, 8, "skin_sh")
    # messy black hair, based on existing character art
    poly(d, [(8,12+y),(7,6+y),(10,3+y),(12,6+y),(15,2+y),(17,5+y),(20,2+y),(22,5+y),(25,4+y),(24,8+y),(26,11+y),(23,10+y),(22,13+y),(20,10+y),(18,12+y),(16,9+y),(13,12+y),(11,9+y),(9,13+y)], "hair")
    # rim light / hair strands
    for x, yy in [(10,5),(14,4),(19,4),(23,7),(9,9),(24,10)]:
        px(d, x, yy+y, "hair_hi")
    rect(d, 9, 11+y, 2, 5, "hair")
    rect(d, 22, 11+y, 2, 5, "hair")
    # tired eyes, brows, eye bags
    rect(d, 11, 14+y, 4, 1, "outline")
    rect(d, 18, 14+y, 4, 1, "outline")
    rect(d, 12, 16+y, 2, 2, "outline")
    rect(d, 19, 16+y, 2, 2, "outline")
    rect(d, 11, 19+y, 4, 1, "bag")
    rect(d, 18, 19+y, 4, 1, "bag")
    px(d, 16, 19+y, "skin_sh")
    rect(d, 14, 21+y, 4, 1, "skin_sh")

def draw_head_back(d, bob):
    y = bob
    rect(d, 7, 13+y, 3, 5, "skin_sh")
    rect(d, 23, 13+y, 3, 5, "skin_sh")
    poly(d, [(9,5+y),(23,5+y),(25,10+y),(24,19+y),(21,23+y),(11,23+y),(8,19+y),(7,10+y)], "hair")
    # messy spikes
    for pts in [[(9,6+y),(7,2+y),(12,4+y)],[(14,4+y),(15,1+y),(18,4+y)],[(20,4+y),(24,2+y),(24,7+y)],[(8,12+y),(5,10+y),(8,16+y)],[(24,12+y),(27,10+y),(24,16+y)]]:
        poly(d, pts, "hair")
    for x, yy in [(11,6),(16,5),(21,7),(10,12),(22,13)]:
        px(d, x, yy+y, "hair_hi")
    rect(d, 12, 21+y, 8, 2, "skin_sh")

def draw_side(d, frame):
    bob = -1 if frame != 0 else 0
    # shadow
    d.ellipse([5,43,27,47], fill=C["shadow"])
    draw_legs(d, frame, side=True)
    y = 22 + bob
    # torso in profile
    poly(d, [(12,y),(21,y),(22,y+13),(11,y+13)], "shirt")
    rect(d, 12, y, 2, 13, "shirt_hi")
    rect(d, 20, y, 2, 13, "shirt_sh")
    rect(d, 11, y+12, 12, 2, "shirt_sh")
    rect(d, 18, y+5, 3, 2, "badge")
    # rear arm
    rect(d, 10, y+1, 4, 10, "shirt_sh")
    rect(d, 10, y+11, 4, 3, "skin_sh")
    # front arm reaching forward with torch
    poly(d, [(19,y+2),(24,y+5),(27,y+9),(24,y+11),(19,y+7)], "shirt")
    rect(d, 24, y+8, 4, 3, "skin")
    rect(d, 26, y+6, 5, 6, "torch")
    rect(d, 31, y+7, 1, 4, "lens")
    # head profile facing right
    hy = bob
    poly(d, [(11,7+hy),(21,7+hy),(24,11+hy),(25,15+hy),(23,16+hy),(23,20+hy),(20,23+hy),(13,23+hy),(10,19+hy),(10,11+hy)], "skin")
    px(d, 25, 15+hy, "skin")  # nose tip
    rect(d, 20, 18+hy, 3, 1, "bag")
    rect(d, 20, 15+hy, 2, 2, "outline")
    rect(d, 19, 13+hy, 4, 1, "outline")
    rect(d, 21, 21+hy, 3, 1, "skin_sh")
    # messy hair sweeping back
    poly(d, [(9,13+hy),(8,6+hy),(11,3+hy),(13,6+hy),(16,2+hy),(18,5+hy),(21,3+hy),(23,6+hy),(25,5+hy),(23,9+hy),(24,12+hy),(20,10+hy),(18,12+hy),(15,9+hy),(12,12+hy),(11,16+hy)], "hair")
    poly(d, [(10,10+hy),(5,8+hy),(9,15+hy)], "hair")
    for x, yy in [(12,5),(17,4),(21,7),(10,11)]:
        px(d, x, yy+hy, "hair_hi")
    rect(d, 10, 12+hy, 3, 7, "hair")

def make_sprite(direction, frame):
    img = Image.new("RGBA", (W, H), (0,0,0,0))
    d = ImageDraw.Draw(img, "RGBA")
    if direction in ("down", "up"):
        d.ellipse([5,43,27,47], fill=C["shadow"])
        bob = -1 if frame != 0 else 0
        draw_legs(d, frame)
        draw_torso_front(d, bob, back=(direction == "up"))
        draw_arms_front(d, frame, bob, back=(direction == "up"))
        if direction == "down":
            draw_head_front(d, bob)
        else:
            draw_head_back(d, bob)
    elif direction == "right":
        draw_side(d, frame)
    elif direction == "left":
        img = make_sprite("right", frame).transpose(Image.FLIP_LEFT_RIGHT)
    return img

# Transparent sprite sheet: rows down/left/right/up, frames -1/0/1
sheet = Image.new("RGBA", (W*3, H*4), (0,0,0,0))
for r, direction in enumerate(["down", "left", "right", "up"]):
    for c, frame in enumerate([-1, 0, 1]):
        sheet.alpha_composite(make_sprite(direction, frame), (c*W, r*H))
sheet.save(OUT / "wei-sprite-sheet.png")

# Presentation sample on deep-blue night background
scale = 4
cell_w, cell_h = 176, 232
label_w = 92
sample = Image.new("RGB", (label_w + cell_w*3, cell_h*4), (7, 11, 20))
sd = ImageDraw.Draw(sample, "RGBA")
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
except Exception:
    font = ImageFont.load_default()
    small = font

labels = ["DOWN", "LEFT", "RIGHT", "UP"]
for r, direction in enumerate(["down", "left", "right", "up"]):
    y0 = r * cell_h
    sd.rectangle([0, y0, sample.width, y0+cell_h-1], fill=(8,13,24))
    sd.text((14, y0+92), labels[r], font=font, fill=(184,199,214))
    sd.text((14, y0+124), "walk", font=small, fill=(95,127,166))
    for c, frame in enumerate([-1, 0, 1]):
        x0 = label_w + c * cell_w
        # floor tiles
        sd.rectangle([x0+8, y0+8, x0+cell_w-9, y0+cell_h-9], fill=(13,22,38), outline=(35,54,82))
        for gx in range(x0+8, x0+cell_w-8, 32):
            sd.line([(gx,y0+8),(gx,y0+cell_h-9)], fill=(20,34,56))
        for gy in range(y0+8, y0+cell_h-8, 32):
            sd.line([(x0+8,gy),(x0+cell_w-9,gy)], fill=(20,34,56))
        # cold light pool
        sd.ellipse([x0+28,y0+34,x0+cell_w-28,y0+cell_h-24], fill=(35,58,92,72))
        sprite = make_sprite(direction, frame).resize((W*scale, H*scale), Image.NEAREST)
        sample.paste(sprite, (x0 + (cell_w-W*scale)//2, y0 + 18), sprite)

sample.save(OUT / "wei-pixel-sample.png")
print(OUT / "wei-pixel-sample.png", sample.size)
print(OUT / "wei-sprite-sheet.png", sheet.size)
