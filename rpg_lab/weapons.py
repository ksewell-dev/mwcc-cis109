from item import Item


class Scimitar(Item):
    def __init__(self):
        super().__init__('Scimitar', 3, 6, 1)


class Shortsword(Item):
    def __init__(self):
        super().__init__('Shortsword', 2, 5, 0)
