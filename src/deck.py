import collections

Card = collections.namedtuple("Card", ["rank", "suit"])

class FrenchDeck:
    ranks = [str(n) for n in range(2, 11)] + list('JQKA')
    suits = "spades diamonds clubs hearts".split()

    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

    def __len__(self) -> int:
        return len(self._cards)

    def __getitem__(self, position:int):
        return self._cards[position]

    def __str__(self) -> str:
        return f"{self._cards}"

if __name__ == '__main__':
    f = FrenchDeck()
    print(f"Items are {f}")
    print(f"Length is {len(f)}")
    print(f"Item at position 10 is {f[10]}")
    
