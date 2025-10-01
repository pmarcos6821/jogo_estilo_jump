import os
import sys

# Define o diretório base como o da pasta do projeto
base_path = os.path.dirname(os.path.abspath(__file__))
os.chdir(base_path)

import pygame
from settings import WIDTH, HEIGHT, FPS, SKY_BLUE
from player import DogPlayer
from background import Background
from obstacles import ObstacleManager
from utils import draw_text



pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cão Correndo - Jump Game")
clock = pygame.time.Clock()

# Instâncias dos componentes
dog = DogPlayer()
background = Background()
obstacles = ObstacleManager()

# Estado do jogo
game_active = True
score = 0
font_color = (0, 0, 0)

# Loop principal
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    if game_active:
        # Atualizações
        background.update()
        dog.update()
        collision = obstacles.update(dog.rect)

        # Verifica colisão
        if collision:
            game_active = False

        # Desenhos
        background.draw(screen)
        dog.draw(screen)
        obstacles.draw(screen)

        # Pontuação
        score += 1
        draw_text(screen, f"Score: {score}", 30, font_color, WIDTH - 100, 30, center=False)

    else:
        # Tela de Game Over
        draw_text(screen, "Game Over", 60, (255, 0, 0), WIDTH // 2, HEIGHT // 2)
        draw_text(screen, f"Score final: {score}", 40, font_color, WIDTH // 2, HEIGHT // 2 + 50)
        draw_text(screen, "Pressione ESPAÇO para reiniciar", 30, font_color, WIDTH // 2, HEIGHT // 2 + 100)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            dog = DogPlayer()
            obstacles = ObstacleManager()
            score = 0
            game_active = True

    pygame.display.update()
    clock.tick(FPS)