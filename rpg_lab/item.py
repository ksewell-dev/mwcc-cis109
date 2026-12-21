import random


class Item:
    def __init__(self, name, min_damage, max_damage, damage_modifier):
        self.name = name
        self.__min_damage = min_damage
        self.__max_damage = max_damage
        self.__damage_modifier = damage_modifier

    @property
    def damage(self):
        return random.randint(self.__min_damage, self.__max_damage) + self.__damage_modifier
