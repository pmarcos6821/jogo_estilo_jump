import pygame
import random
from settings import SKY_BLUE, WHITE, GRASS_GREEN, BROWN, DARK_GREEN, HOUSE_RED, HOUSE_BEIGE, ANIMAL_GRAY, HEIGHT, WIDTH

class Background:
    def __init__(self):
        # Elementos móveis
        self.clouds = [[random.randint(0, WIDTH), random.randint(20, 100)] for _ in range(5)]
        self.trees = []
        self.houses = []
        self.animals = []

    def update(self):
        # Movimento das nuvens
        for cloud in self.clouds:
            cloud[0] -= 0.5
            if cloud[0] < -100:
                cloud[0] = WIDTH + random.randint(0, 200)
                cloud[1] = random.randint(20, 100)

        # Geração controlada
        if random.randint(0, 100) < 1:
            self.trees.append([WIDTH + random.randint(0, 100), random.randint(260, 300)])
        if random.randint(0, 100) < 1:
            self.houses.append([WIDTH + random.randint(0, 100), 270])
        if random.randint(0, 100) < 2:
            kind = random.choice(["cow", "horse", "chicken"])
            self.animals.append([WIDTH + random.randint(0, 100), 310, kind])

        # Movimento dos elementos
        for tree in self.trees:
            tree[0] -= 1.2
        for house in self.houses:
            house[0] -= 1.2
        for animal in self.animals:
            animal[0] -= 2

    def draw(self, screen):
        # Céu
        screen.fill(SKY_BLUE)

        # Nuvens
        for x, y in self.clouds:
            self.draw_cloud(screen, x, y)

        # Campo
        pygame.draw.rect(screen, GRASS_GREEN, (0, 250, WIDTH, HEIGHT - 250))

        # Árvores
        for x, y in self.trees:
            if x > -50:
                self.draw_tree(screen, x, y)

        # Casas
        for x, y in self.houses:
            if x > -50:
                self.draw_house(screen, x, y)

        # Animais
        for x, y, kind in self.animals:
            if x > -50:
                self.draw_animal(screen, x, y, kind)

        # Pista
        pygame.draw.rect(screen, BROWN, (0, 330, WIDTH, 70))
        pygame.draw.line(screen, (100, 50, 20), (0, 330), (WIDTH, 330), 3)

    def draw_cloud(self, screen, x, y):
        pygame.draw.ellipse(screen, WHITE, (x, y, 60, 30))
        pygame.draw.ellipse(screen, WHITE, (x + 20, y - 10, 50, 40))
        pygame.draw.ellipse(screen, WHITE, (x + 40, y, 60, 30))

    def draw_tree(self, screen, x, y):
        pygame.draw.rect(screen, BROWN, (x + 10, y, 10, 30))
        pygame.draw.circle(screen, DARK_GREEN, (x + 15, y), 20)

    def draw_house(self, screen, x, y):
        pygame.draw.rect(screen, HOUSE_BEIGE, (x, y, 40, 30))
        pygame.draw.polygon(screen, HOUSE_RED, [(x, y), (x + 20, y - 20), (x + 40, y)])

    def draw_animal(self, screen, x, y, kind):
        if kind == "cow":
            pygame.draw.rect(screen, ANIMAL_GRAY, (x, y, 30, 20))
            pygame.draw.circle(screen, (0, 0, 0), (x + 5, y + 5), 3)
        elif kind == "horse":
            pygame.draw.rect(screen, (160, 82, 45), (x, y, 25, 20))
            pygame.draw.circle(screen, (0, 0, 0), (x + 5, y + 5), 3)
        elif kind == "chicken":
            pygame.draw.circle(screen, (255, 255, 0), (x + 10, y + 10), 8)
            pygame.draw.circle(screen, (255, 0, 0), (x + 10, y + 5), 3)