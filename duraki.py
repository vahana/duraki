#!/usr/bin/env -S pipenv run python
import pygame
from game.game_state import GameState
from game.ai import SimpleAI
from ui.renderer import GameRenderer
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Durak")
    clock = pygame.time.Clock()

    game_state = GameState()
    game_state.setup_game()
    renderer = GameRenderer()
    ai = SimpleAI()

    running = True
    selected_card_idx = None

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and game_state.phase != 'game_over':
                pos = event.pos

                if renderer.take_button.is_clicked(pos):
                    game_state.defender_takes_cards()
                    game_state.refill_hands()

                elif renderer.pass_button.is_clicked(pos):
                    if game_state.end_turn():
                        game_state.message = "Turn ended!"

                else:
                    attacker = game_state.get_attacker()
                    defender = game_state.get_defender()

                    if attacker.is_human and game_state.phase == 'attacking':
                        card_idx = renderer.get_clicked_card(pos, game_state)
                        if card_idx is not None and card_idx < len(attacker.hand):
                            card = attacker.hand[card_idx]
                            if game_state.play_attack_card(card):
                                game_state.message = f"Attack with {card}"
                                selected_card_idx = None
                            else:
                                game_state.message = "Invalid attack!"

                    elif defender.is_human and game_state.phase == 'defending':
                        card_idx = renderer.get_clicked_card(pos, game_state)
                        if card_idx is not None and card_idx < len(defender.hand):
                            undefended_idx = game_state.get_undefended_attack()
                            if undefended_idx is not None:
                                card = defender.hand[card_idx]
                                if game_state.play_defense_card(card, undefended_idx):
                                    game_state.message = f"Defended with {card}"
                                else:
                                    game_state.message = "Cannot beat that card!"

        if game_state.phase != 'game_over':
            attacker = game_state.get_attacker()
            defender = game_state.get_defender()

            if not attacker.is_human and game_state.phase == 'attacking':
                if not game_state.table or game_state.all_attacks_defended():
                    card = ai.select_attack(attacker, game_state)
                    if card:
                        game_state.play_attack_card(card)
                        game_state.message = f"AI attacks with {card}"
                    else:
                        if game_state.all_attacks_defended() and game_state.table:
                            game_state.end_turn()
                            game_state.message = "AI passes"

            elif not defender.is_human and game_state.phase == 'defending':
                undefended_idx = game_state.get_undefended_attack()
                if undefended_idx is not None:
                    attack_card = game_state.table[undefended_idx][0]
                    card = ai.select_defense(defender, attack_card, game_state.deck.trump_suit)
                    if card:
                        game_state.play_defense_card(card, undefended_idx)
                        game_state.message = f"AI defends with {card}"
                    else:
                        game_state.defender_takes_cards()
                        game_state.refill_hands()

            game_state.check_win_condition()

        renderer.draw_game_state(screen, game_state)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
