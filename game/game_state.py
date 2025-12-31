from game.deck import Deck
from game.player import HumanPlayer, AIPlayer
from config import INITIAL_HAND_SIZE


class GameState:
    def __init__(self):
        self.deck = Deck()
        self.players = [HumanPlayer(), AIPlayer(), AIPlayer()]
        self.players[1].name = "AI 1"
        self.players[2].name = "AI 2"
        self.attacker_idx = 0
        self.defender_idx = 1
        self.table = []
        self.phase = 'attacking'
        self.winner = None
        self.message = ""

    def setup_game(self):
        self.deck.shuffle()
        for _ in range(INITIAL_HAND_SIZE):
            for player in self.players:
                card = self.deck.draw()
                if card:
                    player.add_cards(card)

    def get_attacker(self):
        return self.players[self.attacker_idx]

    def get_defender(self):
        return self.players[self.defender_idx]

    def play_attack_card(self, card):
        attacker = self.get_attacker()
        if card not in attacker.hand:
            return False

        if self.table:
            table_ranks = set()
            for attack_card, defense_card in self.table:
                table_ranks.add(attack_card.rank)
                if defense_card:
                    table_ranks.add(defense_card.rank)
            if card.rank not in table_ranks:
                return False

        if len(self.table) >= len(self.get_defender().hand):
            return False

        attacker.remove_card(card)
        self.table.append([card, None])
        self.phase = 'defending'
        return True

    def play_defense_card(self, card, attack_idx):
        defender = self.get_defender()
        if card not in defender.hand:
            return False

        if attack_idx < 0 or attack_idx >= len(self.table):
            return False

        attack_card, defense_card = self.table[attack_idx]
        if defense_card is not None:
            return False

        if not card.can_beat(attack_card, self.deck.trump_suit):
            return False

        defender.remove_card(card)
        self.table[attack_idx][1] = card
        self.phase = 'attacking'
        return True

    def defender_takes_cards(self):
        defender = self.get_defender()
        for attack_card, defense_card in self.table:
            defender.add_cards(attack_card)
            if defense_card:
                defender.add_cards(defense_card)

        self.table = []
        self.attacker_idx = (self.attacker_idx + 1) % 3
        self.defender_idx = (self.defender_idx + 1) % 3
        self.phase = 'attacking'
        self.message = f"{defender.name} takes the cards!"

    def end_turn(self):
        if not all(defense for _, defense in self.table):
            return False

        self.table = []
        self.attacker_idx, self.defender_idx = self.defender_idx, self.attacker_idx
        self.refill_hands()
        self.phase = 'attacking'
        return True

    def refill_hands(self):
        attacker_idx = self.attacker_idx
        defender_idx = self.defender_idx
        third_idx = (self.attacker_idx + 2) % 3

        for idx in [attacker_idx, defender_idx, third_idx]:
            player = self.players[idx]
            while len(player.hand) < INITIAL_HAND_SIZE and self.deck.cards_remaining() > 0:
                card = self.deck.draw()
                if card:
                    player.add_cards(card)

    def check_win_condition(self):
        if self.deck.cards_remaining() == 0:
            for player in self.players:
                if len(player.hand) == 0:
                    self.winner = player
                    self.phase = 'game_over'
                    return True
        return False

    def get_valid_attacks(self, player):
        if not self.table:
            return player.hand[:]

        table_ranks = set()
        for attack_card, defense_card in self.table:
            table_ranks.add(attack_card.rank)
            if defense_card:
                table_ranks.add(defense_card.rank)

        valid = [card for card in player.hand if card.rank in table_ranks]
        return valid

    def get_undefended_attack(self):
        for i, (attack_card, defense_card) in enumerate(self.table):
            if defense_card is None:
                return i
        return None

    def all_attacks_defended(self):
        if not self.table:
            return False
        return all(defense is not None for _, defense in self.table)
