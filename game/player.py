class Player:
    def __init__(self, name, is_human=False):
        self.name = name
        self.is_human = is_human
        self.hand = []

    def add_cards(self, cards):
        if isinstance(cards, list):
            self.hand.extend(cards)
        else:
            self.hand.append(cards)
        self.sort_hand()

    def remove_card(self, card):
        if card in self.hand:
            self.hand.remove(card)
            return True
        return False

    def sort_hand(self):
        self.hand.sort(key=lambda c: (c.suit, c.rank))

    def __str__(self):
        return f"{self.name}: {len(self.hand)} cards"


class HumanPlayer(Player):
    def __init__(self):
        super().__init__("Human", is_human=True)


class AIPlayer(Player):
    def __init__(self):
        super().__init__("AI", is_human=False)
