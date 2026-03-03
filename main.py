from constants import suits, ranks, ranks_suit, suits_dict_mini, suits_dict
from card_utils import render_card

class Card:
    def __init__(self, rank, suit: str):
        self.rank = rank
        self.suit = suit

    def __repr__(self):
        return render_card(self.rank, self.suit, suits_dict, ranks_suit, suits_dict_mini)

class Deck:
    def __init__(self):
        self.deck = []
        for rank in ranks:
            for suit in suits:
                self.deck.append(Card(rank, suit))
        
    def __repr__(self):
        card_strings = [str(card) for card in self.deck]
        return "\n".join(card_strings)


my_deck = Deck()
print(my_deck)