# Константы
suits = ["spades", "diamonds", "hearts", "clubs"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king", "ace"]
ranks_short = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
ranks_suit = dict(zip(ranks, ranks_short))
suits_dict_mini = {"hearts": "♥", "spades": "♠", "diamonds": "♦", "clubs": "♣"}

CARD_WIDTH = 21
CARD_HEIGHT_PADDING = 3

suits_dict = {
    "hearts": """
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
"""
}