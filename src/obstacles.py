import pygame
import random
from settings import BROWN, GROUND_Y, HEIGHT, WIDTH

class Obstacle:
    def __init__(self):
        self.width = random.randint(30, 50)
        self.height = random.randint(30, 60)
        self.x = WIDTH + random.randint(0, 200)
        self.y = GROUND_Y - self.height
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.color = (120, 60, 20)  # cor do obstáculo

    def update(self):
        self.rect.x -= 5  # velocidade do obstáculo

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)

    def off_screen(self):
        return self.rect.right < 0

    def collides_with(self, player_rect):
        return self.rect.colliderect(player_rect)


class ObstacleManager:
    def __init__(self):
        self.obstacles = []

    def update(self, player_rect):
        # Geração controlada
        if random.randint(0, 100) < 2:
            self.obstacles.append(Obstacle())

        # Atualizar e remover obstáculos
        for obstacle in self.obstacles:
            obstacle.update()
        self.obstacles = [obs for obs in self.obstacles if not obs.off_screen()]

        # Verificar colisão
        for obstacle in self.obstacles:
            if obstacle.collides_with(player_rect):
                return True  # colisão detectada
        return False

    def draw(self, screen):
        for obstacle in self.obstacles:
            obstacle.draw(screen)