import pygame
from config import WHITE, BLACK, GRAY


class Button:
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.enabled = True

    def draw(self, surface):
        color = WHITE if self.enabled else GRAY
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 2)

        font = pygame.font.Font(None, 36)
        text_color = BLACK if self.enabled else GRAY
        text_surface = font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.enabled and self.rect.collidepoint(pos)
