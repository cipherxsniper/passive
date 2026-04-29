import random
import uuid
import os
import time

W, H = 90, 30
BOX_W = W // 3

COLORS = ["🔵","🔴","🟡","🟢","🟣","⚪"," "]

class Particle:
    def __init__(self, x, y, box=0, parent=None, color="🔵"):
        self.id = str(uuid.uuid4())[:5]
        self.x = x
        self.y = y
        self.vx = random.choice([-1,0,1])
        self.vy = random.choice([-1,0,1])
        self.box = box
        self.color = color

    def move(self):
        self.x += self.vx
        self.y += self.vy

        left = self.box * BOX_W
        right = left + BOX_W

        if self.x < left+1 or self.x > right-1:
            self.vx *= -1

        if self.y < 1 or self.y > H-2:
            self.vy *= -1


def validate(p):
    r = random.random()
    if r < 0.2:
        p.color = "🔴"
    elif r < 0.4:
        p.color = "🟡"
    elif r < 0.6:
        p.color = "🟢"
    elif r < 0.8:
        p.color = "🟣"
    else:
        p.color = "⚪"


particles = [Particle(W//6, H//2, 0)]

def step():
    new = []

    for p in particles:
        p.move()

        # BOX 1 → 2
        if p.box == 0 and random.random() < 0.05:
            p.box = 1
            validate(p)

        # BOX 2 → SPLIT
        if p.box == 1 and random.random() < 0.08:
            p.box = 2
            new.append(Particle(p.x,p.y,2,color=p.color))
            new.append(Particle(p.x,p.y,2,color=p.color))

        # BOX 3 → REENTRY
        if p.box == 2 and random.random() < 0.02:
            p.box = random.choice([0,1])
            validate(p)

    particles.extend(new)


def render():
    grid = [[" " for _ in range(W)] for _ in range(H)]

    for p in particles:
        if 0 <= p.x < W and 0 <= p.y < H:
            grid[p.y][p.x] = p.color

    os.system("clear")

    print("OMEGA REAL-TIME FIELD ENGINE\n")

    for row in grid:
        print("".join(row))

    print("\nParticles:", len(particles))


while True:
    step()
    render()
    time.sleep(0.1)
