import random
from game.card import Card
from config import RANKS, SUITS


class Deck:
    def __init__(self):
        self.cards = []
        self.trump_suit = None
        self.trump_card = None
        self._initialize_deck()

    def _initialize_deck(self):
        for suit in SUITS:
            for rank in RANKS:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)
        if self.cards:
            self.trump_card = self.cards[0]
            self.trump_suit = self.trump_card.suit
            for card in self.cards:
                card.is_trump = (card.suit == self.trump_suit)

    def draw(self):
        if self.cards:
            return self.cards.pop()
        return None

    def cards_remaining(self):
        return len(self.cards)
