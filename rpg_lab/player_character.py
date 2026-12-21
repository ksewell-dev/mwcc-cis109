from character import Character


class PlayerCharacter(Character):
    def __init__(self, name='Hero', level=1, hit_points=20, strength=10, dexterity=10, armor_class=10):
        super().__init__(name, strength, dexterity, hit_points, armor_class)
        self._state['level'] = level

    @property
    def level(self):
        return self._state['level']

    def level_up(self):
        self._state['level'] += 1
        self._state['strength'] += 1
        self._state['hit_points'] = 20 + (self.level - 1) * 5
        print(f'Level up! You are now level {self.level}.')

    def save_data(self):
        # Save weapon names instead of the actual Item objects.
        data = self._state.copy()
        data['inventory'] = []
        for item in self.inventory:
            data['inventory'].append(item.name)
        data['equipped_item'] = -1
        if self.equipped_item is not None:
            data['equipped_item'] = self.inventory.index(self.equipped_item)
        return data
