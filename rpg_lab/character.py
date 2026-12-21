class Character:
    def __init__(self, name, strength, dexterity, hit_points, armor_class):
        self._state = {
            'name': name,
            'strength': strength,
            'dexterity': dexterity,
            'hit_points': hit_points,
            'armor_class': armor_class,
            'inventory': [],
            'equipped_item': None
        }

    @property
    def name(self):
        return self._state['name']

    @property
    def hit_points(self):
        return self._state['hit_points']

    @property
    def armor_class(self):
        return self._state['armor_class']

    @property
    def inventory(self):
        return self._state['inventory']

    @property
    def equipped_item(self):
        return self._state['equipped_item']

    def take_damage(self, hit_points):
        self._state['hit_points'] -= hit_points
        if self.hit_points < 0:
            self._state['hit_points'] = 0

    def pickup_item(self, item):
        self.inventory.append(item)

    def drop_item(self, index):
        if 0 <= index < len(self.inventory):
            item = self.inventory.pop(index)
            if item == self.equipped_item:
                self._state['equipped_item'] = None

    def equip_item(self, index):
        if index == -1:
            self._state['equipped_item'] = None
        elif 0 <= index < len(self.inventory):
            self._state['equipped_item'] = self.inventory[index]

    def attack(self, target):
        damage = 1
        if self.equipped_item is not None:
            damage = self.equipped_item.damage
        target.take_damage(damage)
        print(f'{self.name} attacks {target.name} for {damage} damage!')
