import pygame
from config import CARD_WIDTH, CARD_HEIGHT, WHITE, BLACK, YELLOW, GRAY, RANK_NAMES, SUIT_SYMBOLS, SUIT_COLORS


class CardSprite:
    def __init__(self, card, x, y, face_up=True):
        self.card = card
        self.rect = pygame.Rect(x, y, CARD_WIDTH, CARD_HEIGHT)
        self.face_up = face_up
        self.selected = False

    def draw(self, surface):
        if self.face_up:
            pygame.draw.rect(surface, WHITE, self.rect)
            pygame.draw.rect(surface, BLACK, self.rect, 2)

            if self.selected:
                pygame.draw.rect(surface, YELLOW, self.rect, 4)

            font = pygame.font.SysFont('Arial', 36)
            rank_text = RANK_NAMES[self.card.rank]
            suit_symbol = SUIT_SYMBOLS[self.card.suit]
            color = SUIT_COLORS[self.card.suit]

            rank_surface = font.render(rank_text, True, color)
            suit_surface = font.render(suit_symbol, True, color)

            surface.blit(rank_surface, (self.rect.x + 10, self.rect.y + 10))
            surface.blit(suit_surface, (self.rect.x + 10, self.rect.y + 45))

            if self.card.is_trump:
                small_font = pygame.font.Font(None, 20)
                trump_surface = small_font.render("T", True, BLACK)
                surface.blit(trump_surface, (self.rect.x + CARD_WIDTH - 20, self.rect.y + 5))
        else:
            pygame.draw.rect(surface, GRAY, self.rect)
            pygame.draw.rect(surface, BLACK, self.rect, 2)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
