import pygame
from settings import DOG_SPRITES, GROUND_Y

class DogPlayer:
    def __init__(self):
        self.frames = [pygame.image.load(path).convert_alpha() for path in DOG_SPRITES]
        self.frame_index = 0
        self.frame_timer = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(midbottom=(100, GROUND_Y))
        self.gravity = 0
        self.jump_strength = -12
        self.is_jumping = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and not self.is_jumping:
            self.gravity = self.jump_strength
            self.is_jumping = True

    def apply_gravity(self):
        self.gravity += 0.5
        self.rect.y += self.gravity
        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.gravity = 0
            self.is_jumping = False

    def animate(self):
        self.frame_timer += 1
        if self.frame_timer >= 10:
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.frame_timer = 0
        self.image = self.frames[self.frame_index]

    def update(self):
        self.handle_input()
        self.apply_gravity()
        self.animate()

    def draw(self, screen):
        screen.blit(self.image, self.rect)