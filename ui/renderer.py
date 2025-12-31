import pygame
from ui.card_sprite import CardSprite
from ui.button import Button
from config import SCREEN_WIDTH, SCREEN_HEIGHT, GREEN, BLACK, WHITE, CARD_WIDTH, CARD_HEIGHT, CARD_SPACING


class GameRenderer:
    def __init__(self):
        self.card_sprites = []
        self.take_button = Button(50, SCREEN_HEIGHT - 80, 120, 50, "Take")
        self.pass_button = Button(190, SCREEN_HEIGHT - 80, 120, 50, "Pass")

    def draw_game_state(self, surface, game_state):
        surface.fill(GREEN)

        self.card_sprites = []

        self.draw_ai1_hand(surface, game_state.players[1])
        self.draw_ai2_hand(surface, game_state.players[2])
        self.draw_human_hand(surface, game_state.players[0])
        self.draw_table(surface, game_state)
        self.draw_deck(surface, game_state.deck)
        self.draw_buttons(surface, game_state)
        self.draw_info(surface, game_state)

    def draw_ai1_hand(self, surface, ai_player):
        x = 20
        y_start = (SCREEN_HEIGHT - (len(ai_player.hand) * (CARD_HEIGHT + CARD_SPACING))) // 2

        for i, card in enumerate(ai_player.hand):
            y = y_start + i * (CARD_HEIGHT + CARD_SPACING)
            sprite = CardSprite(card, x, y, face_up=False)
            sprite.draw(surface)

    def draw_ai2_hand(self, surface, ai_player):
        x = SCREEN_WIDTH - CARD_WIDTH - 20
        y_start = (SCREEN_HEIGHT - (len(ai_player.hand) * (CARD_HEIGHT + CARD_SPACING))) // 2

        for i, card in enumerate(ai_player.hand):
            y = y_start + i * (CARD_HEIGHT + CARD_SPACING)
            sprite = CardSprite(card, x, y, face_up=False)
            sprite.draw(surface)

    def draw_human_hand(self, surface, human_player):
        x_start = (SCREEN_WIDTH - (len(human_player.hand) * (CARD_WIDTH + CARD_SPACING))) // 2
        y = SCREEN_HEIGHT - CARD_HEIGHT - 120

        for i, card in enumerate(human_player.hand):
            x = x_start + i * (CARD_WIDTH + CARD_SPACING)
            sprite = CardSprite(card, x, y, face_up=True)
            sprite.draw(surface)
            self.card_sprites.append(sprite)

    def draw_table(self, surface, game_state):
        if not game_state.table:
            return

        x_start = (SCREEN_WIDTH - (len(game_state.table) * (CARD_WIDTH * 2 + CARD_SPACING * 2))) // 2
        y = SCREEN_HEIGHT // 2 - CARD_HEIGHT // 2

        for i, (attack_card, defense_card) in enumerate(game_state.table):
            x = x_start + i * (CARD_WIDTH * 2 + CARD_SPACING * 2)

            attack_sprite = CardSprite(attack_card, x, y, face_up=True)
            attack_sprite.draw(surface)

            if defense_card:
                defense_sprite = CardSprite(defense_card, x + CARD_WIDTH + 10, y - 20, face_up=True)
                defense_sprite.draw(surface)

    def draw_deck(self, surface, deck):
        x = SCREEN_WIDTH - CARD_WIDTH - 20
        y = SCREEN_HEIGHT - CARD_HEIGHT - 20

        if deck.cards_remaining() > 0:
            sprite = CardSprite(deck.trump_card, x, y, face_up=True)
            sprite.draw(surface)

            font = pygame.font.SysFont('Arial', 20)
            count_text = font.render(f"Deck: {deck.cards_remaining()}", True, WHITE)
            surface.blit(count_text, (x - 50, y))

    def draw_buttons(self, surface, game_state):
        defender = game_state.get_defender()
        attacker = game_state.get_attacker()

        self.take_button.enabled = (defender.is_human and game_state.phase == 'defending' and game_state.table)
        self.pass_button.enabled = (attacker.is_human and game_state.phase == 'attacking' and game_state.all_attacks_defended())

        self.take_button.draw(surface)
        self.pass_button.draw(surface)

    def draw_info(self, surface, game_state):
        font = pygame.font.SysFont('Arial', 24)

        phase_text = f"Phase: {game_state.phase}"
        phase_surface = font.render(phase_text, True, WHITE)
        phase_rect = phase_surface.get_rect(center=(SCREEN_WIDTH // 2, 20))
        surface.blit(phase_surface, phase_rect)

        attacker = game_state.get_attacker()
        defender = game_state.get_defender()
        info_text = f"Attacker: {attacker.name} | Defender: {defender.name}"
        info_surface = font.render(info_text, True, WHITE)
        info_rect = info_surface.get_rect(center=(SCREEN_WIDTH // 2, 50))
        surface.blit(info_surface, info_rect)

        if game_state.message:
            msg_surface = font.render(game_state.message, True, WHITE)
            msg_rect = msg_surface.get_rect(center=(SCREEN_WIDTH // 2, 80))
            surface.blit(msg_surface, msg_rect)

        if game_state.phase == 'game_over':
            winner_text = f"Game Over! Winner: {game_state.winner.name if game_state.winner else 'Draw'}"
            winner_surface = font.render(winner_text, True, WHITE)
            winner_rect = winner_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            surface.blit(winner_surface, winner_rect)

    def get_clicked_card(self, pos, game_state):
        for i, sprite in enumerate(self.card_sprites):
            if sprite.is_clicked(pos):
                return i
        return None
