import textwrap
from wcwidth import wcswidth


CARD_WIDTH = 21
CARD_HEIGHT_PADDING = 3


def visual_width(s):
    return wcswidth(s)


def center_block(lines, width):
    max_width = max(visual_width(line) for line in lines)
    left_padding = (width - max_width) // 2

    result = []
    for line in lines:
        inner_padding = max_width - visual_width(line)
        line = line + " " * inner_padding
        result.append(" " * left_padding + line)

    return result


def render_card(rank, suit_name, suits_dict, ranks_suit, suits_dict_mini):
    suit_art_raw = suits_dict[suit_name]

    suit_clean = textwrap.dedent(suit_art_raw).strip("\n")
    suit_lines = suit_clean.splitlines()

    suit_centered = center_block(suit_lines, CARD_WIDTH)

    card = []
    card.append("┌" + "─" * CARD_WIDTH + "┐")

    # верхний угол
    rank_label = f"{ranks_suit[rank]} {suits_dict_mini[suit_name]}"
    card.append(f"│ {rank_label}" + " " * (CARD_WIDTH - len(rank_label) - 1) + "│")

    # верхние отступы
    for _ in range(CARD_HEIGHT_PADDING):
        card.append("│" + " " * CARD_WIDTH + "│")

    # рисунок масти
    for line in suit_centered:
        card.append("│" + line.ljust(CARD_WIDTH) + "│")

    # нижние отступы
    for _ in range(CARD_HEIGHT_PADDING):
        card.append("│" + " " * CARD_WIDTH + "│")

    # нижний угол
    card.append(f"│" + " " * (CARD_WIDTH - len(rank_label) - 1) + f"{rank_label} │")

    card.append("└" + "─" * CARD_WIDTH + "┘")

    return "\n".join(card)


suits = ["spades", "diamonds", "hearts", "clubs"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king", "ace"]
ranks_short = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
ranks_suit = dict(zip(ranks, ranks_short))
suits_dict_mini = {"hearts": "♥", "spades": "♠", "diamonds": "♦", "clubs": "♣"}
suits_dict = {"hearts": 
         """
           ⢰⣿⣿⣿⣿⣦⣾⣿⣿⣿⣿⡀
           ⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃
            ⠙⢿⣿⣿⣿⣿⣿⣿⡿⠃
             ⠈⠻⣿⣿⣿⡿⠟⠁
                ⠙⠋⠀""", 
            "diamonds": """
              ⢀⣾⣿⣿⣦⡀
             ⣴⣿⣿⣿⣿⣿⣿⣄
            ⠺⣿⣿⣿⣿⣿⣿⣿⣿⠗
             ⠙⢿⣿⣿⣿⣿⡿⠁
               ⠻⣿⣿⠋
                ⠈⠁""", 
                
                "spades": """
                        ⠀⣠⣾⣷⣄⠀
                       ⣠⣾⣿⣿⣿⣿⣷⣄
                      ⣴⣿⣿⣿⣿⣿⣿⣿⣿⣆
                      ⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿
                      ⠈⠛⠿⠛⣿⣿⡛⠿⠛⠁
                         ⣼⣿⣿⣧
                """, 



                "clubs": """
    ⣴⣿⣿⣶⡄
    ⣿⣿⣿⣿⡿
 ⢠⣶⣿⣿⣿⣿⣿⣿⣷⣄
 ⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿
 ⠈⠛⠿⠿⣿⣿⡻⠿⠟⠁
    ⣸⣿⣿⣷⡀
"""}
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



    

