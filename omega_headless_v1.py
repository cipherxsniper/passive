import random
import uuid
import os

# =========================================================
# CONFIG
# =========================================================
W, H = 900, 300
BOX_W = W // 3
FRAMES = 120
OUT_DIR = "frames"

os.makedirs(OUT_DIR, exist_ok=True)

COLORS = {
    "blue": (0,150,255),
    "red": (255,60,60),
    "yellow": (255,220,0),
    "green": (0,255,120),
    "purple": (180,0,255),
    "white": (240,240,240)
}

# =========================================================
# PARTICLE
# =========================================================
class Particle:
    def __init__(self, x, y, box=0, parent=None, color="blue"):
        self.id = str(uuid.uuid4())[:6]
        self.x = x
        self.y = y
        self.vx = random.uniform(-2,2)
        self.vy = random.uniform(-1.5,1.5)
        self.box = box
        self.color = color
        self.radius = 4

    def update(self):
        self.x += self.vx
        self.y += self.vy

        left = self.box * BOX_W
        right = left + BOX_W

        if self.x < left+5 or self.x > right-5:
            self.vx *= -1

        if self.y < 5 or self.y > H-5:
            self.vy *= -1

# =========================================================
# VALIDATION
# =========================================================
def validate(p):
    r = random.random()
    if r < 0.2:
        p.color = "red"
    elif r < 0.4:
        p.color = "yellow"
    elif r < 0.6:
        p.color = "green"
    elif r < 0.8:
        p.color = "purple"
    else:
        p.color = "white"

# =========================================================
# INIT
# =========================================================
particles = [Particle(BOX_W//2, H//2, 0)]

def step():
    global particles
    new = []

    for p in particles:
        p.update()

        if p.box == 0 and random.random() < 0.03:
            p.box = 1
            validate(p)

        if p.box == 1 and random.random() < 0.05:
            p.box = 2
            new.append(Particle(p.x,p.y,2,p,p.color))
            new.append(Particle(p.x,p.y,2,p,p.color))

        if p.box == 2 and random.random() < 0.01:
            p.box = random.choice([0,1])
            validate(p)

    particles.extend(new)

# =========================================================
# RENDER (FIXED FIELD-BASED DRAWING)
# =========================================================
def render(i):
    file = f"{OUT_DIR}/frame_{i:04d}.ppm"

    with open(file,"w") as f:
        f.write(f"P3\n{W} {H}\n255\n")

        for y in range(H):
            for x in range(W):

                box = x // BOX_W
                col = (20,20,20)

                for p in particles:
                    dx = p.x - x
                    dy = p.y - y

                    if dx*dx + dy*dy < 36:
                        col = COLORS[p.color]
                        break

                f.write(f"{col[0]} {col[1]} {col[2]} ")
            f.write("\n")

# =========================================================
# RUN
# =========================================================
for i in range(FRAMES):
    step()
    render(i)

print("DONE: frames generated")
