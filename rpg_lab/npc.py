from character import Character


class NPC(Character):
    def __init__(self, name, strength=8, dexterity=8, hit_points=6, armor_class=8):
        super().__init__(name, strength, dexterity, hit_points, armor_class)


class Goblin(NPC):
    def __init__(self, name):
        super().__init__(name)
