import pygame
import random
import math
import uuid
from collections import deque

# =========================================================
# 🧠 CONFIG
# =========================================================
WIDTH, HEIGHT = 1200, 600
FPS = 60

BOX_W = WIDTH // 3

# Colors
COLORS = {
    "blue": (0, 150, 255),
    "red": (255, 60, 60),
    "yellow": (255, 220, 0),
    "green": (0, 255, 120),
    "purple": (180, 0, 255),
    "white": (240, 240, 240),
    "trail": (200, 200, 200)
}

# =========================================================
# 🧬 PARTICLE
# =========================================================
class Particle:
    def __init__(self, x, y, box_id=0, parent=None, color="blue"):
        self.id = str(uuid.uuid4())[:8]
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.radius = 6
        self.box_id = box_id
        self.color = color
        self.dna = {
            "speed": random.uniform(0.5, 2.0),
            "mutation_rate": random.random(),
            "growth_bias": random.random()
        }
        self.lineage = [parent.id if parent else None]
        self.trail = deque(maxlen=15)

    def update(self):
        self.trail.append((self.x, self.y))

        # movement
        self.x += self.vx * self.dna["speed"]
        self.y += self.vy * self.dna["speed"]

        # wall bounce inside box
        left = self.box_id * BOX_W
        right = left + BOX_W

        if self.x < left + self.radius or self.x > right - self.radius:
            self.vx *= -1

        if self.y < self.radius or self.y > HEIGHT - self.radius:
            self.vy *= -1

    def draw(self, screen):
        # trail particles (small fading dots)
        for i, (tx, ty) in enumerate(self.trail):
            alpha = int(255 * (i / len(self.trail)))
            pygame.draw.circle(screen, COLORS["trail"], (int(tx), int(ty)), 2)

        pygame.draw.circle(
            screen,
            COLORS[self.color],
            (int(self.x), int(self.y)),
            self.radius
        )

# =========================================================
# 🧪 VALIDATOR (BOX 2 ENGINE)
# =========================================================
class Validator:
    def validate(self, particle):
        # assign unique evolution signature
        particle.id = str(uuid.uuid4())[:8]

        # mutate DNA
        mutation_factor = random.uniform(0.8, 1.3)
        particle.dna["speed"] *= mutation_factor

        # lineage expansion
        particle.lineage.append(particle.id)

        # color evolution logic
        r = random.random()

        if r < 0.2:
            particle.color = "red"
        elif r < 0.4:
            particle.color = "yellow"
        elif r < 0.6:
            particle.color = "green"
        elif r < 0.8:
            particle.color = "purple"
        else:
            particle.color = "white"

        return particle

# =========================================================
# 🌌 SYSTEM
# =========================================================
class Universe:
    def __init__(self):
        self.particles = []
        self.validator = Validator()

        # start with ONE particle in box 1
        self.particles.append(Particle(BOX_W // 2, HEIGHT // 2, box_id=0))

    def transfer_logic(self, p):
        # Box 1 → Box 2 (validator trigger)
        if p.box_id == 0 and random.random() < 0.01:
            p.box_id = 1
            self.validator.validate(p)

        # Box 2 → split into Box 3
        elif p.box_id == 1 and random.random() < 0.03:
            p.box_id = 2

            # SPLIT into 2 particles
            child1 = Particle(p.x, p.y, box_id=2, parent=p, color=p.color)
            child2 = Particle(p.x, p.y, box_id=2, parent=p, color=p.color)

            # mutate divergence
            child1.vx += random.uniform(-2, 2)
            child2.vx += random.uniform(-2, 2)

            self.particles.append(child1)
            self.particles.append(child2)

        # Box 3 → re-entry cycle (quantum loop)
        elif p.box_id == 2 and random.random() < 0.005:
            target = random.choice([0, 1])
            p.box_id = target
            self.validator.validate(p)

    def update(self):
        for p in self.particles:
            p.update()
            self.transfer_logic(p)

# =========================================================
# 🎮 RENDER ENGINE
# =========================================================
def draw_boxes(screen):
    pygame.draw.rect(screen, (30, 30, 30), (0, 0, BOX_W, HEIGHT))
    pygame.draw.rect(screen, (40, 40, 40), (BOX_W, 0, BOX_W, HEIGHT))
    pygame.draw.rect(screen, (50, 50, 50), (BOX_W * 2, 0, BOX_W, HEIGHT))

    # labels
    font = pygame.font.SysFont(None, 24)
    screen.blit(font.render("BOX 1: REALITY", True, (200, 200, 200)), (20, 20))
    screen.blit(font.render("BOX 2: VALIDATOR", True, (200, 200, 200)), (BOX_W + 20, 20))
    screen.blit(font.render("BOX 3: EXPANSION", True, (200, 200, 200)), (BOX_W * 2 + 20, 20))

# =========================================================
# 🚀 MAIN LOOP
# =========================================================
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    universe = Universe()

    running = True
    while running:
        screen.fill((10, 10, 10))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        universe.update()
        draw_boxes(screen)

        for p in universe.particles:
            p.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
