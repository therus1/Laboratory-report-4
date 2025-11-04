import random


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def getRank(self):
        return self.rank

    def getSuit(self):
        return self.suit

    def value(self):
        # blackjack values:
        # ace = 1, 2–10 = face value, jack/Queen/king = 10
        if self.rank == 1:
            return 1
        elif self.rank >= 11:
            return 10
        else:
            return self.rank

    def __str__(self):
        rank_names = {
            1: "Ace",
            11: "Jack",
            12: "Queen",
            13: "King"
        }
        suit_names = {
            "d": "Diamonds",
            "c": "Clubs",
            "h": "Hearts",
            "s": "Spades"
        }

        rank_str = rank_names.get(self.rank, str(self.rank))
        suit_str = suit_names.get(self.suit, "?")

        return f"{rank_str} of {suit_str}"


if __name__ == "__main__":
    n = int(input("How many random cards do you want? "))
    suits = ["d", "c", "h", "s"]

    used_cards = []

    while len(used_cards) < n:
        rank = random.randint(1, 13)
        suit = random.choice(suits)
        card_check = (rank, suit)
        if card_check in used_cards:
            continue
        used_cards.append(card_check)
        card = Card(rank, suit)
        print(f"{card} → Blackjack value: {card.value()}")
        #print(len(used_cards))


# testing
# c = Card(5, "s")
# print(c)
