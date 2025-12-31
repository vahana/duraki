class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.is_trump = False

    def can_beat(self, other_card, trump_suit):
        if self.suit == other_card.suit:
            return self.rank > other_card.rank
        elif self.suit == trump_suit:
            return True
        else:
            return False

    def __str__(self):
        from config import RANK_NAMES, SUIT_SYMBOLS
        return f"{RANK_NAMES[self.rank]}{SUIT_SYMBOLS[self.suit]}"

    def __repr__(self):
        return self.__str__()
