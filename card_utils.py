import textwrap
from wcwidth import wcswidth
from constants import CARD_WIDTH, CARD_HEIGHT_PADDING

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