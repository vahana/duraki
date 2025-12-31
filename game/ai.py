class SimpleAI:
    @staticmethod
    def select_attack(player, game_state):
        if not player.hand:
            return None

        valid_attacks = game_state.get_valid_attacks(player)
        if not valid_attacks:
            return None

        return min(valid_attacks, key=lambda c: c.rank)

    @staticmethod
    def select_defense(player, attacking_card, trump_suit):
        if not player.hand:
            return None

        valid_defenses = []
        for card in player.hand:
            if card.can_beat(attacking_card, trump_suit):
                valid_defenses.append(card)

        if not valid_defenses:
            return None

        return min(valid_defenses, key=lambda c: (c.is_trump, c.rank))
