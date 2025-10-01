import pygame

def load_images(paths):
    """Carrega uma lista de imagens com transparência."""
    return [pygame.image.load(path).convert_alpha() for path in paths]

def check_collision(rect1, rect2):
    """Verifica colisão entre dois retângulos."""
    return rect1.colliderect(rect2)

def draw_text(screen, text, size, color, x, y, center=True):
    """Desenha texto na tela."""
    font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    screen.blit(text_surface, text_rect)