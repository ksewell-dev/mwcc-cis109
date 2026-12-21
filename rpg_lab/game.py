import random
from encounter import Encounter
from player_character import PlayerCharacter
from weapons import Scimitar, Shortsword


class Game:
    def __init__(self):
        self.player_character = None
        self.__encounters = []

    def __display_menu(self):
        print('\n--- Game Menu ---')
        print('1. Start random encounter')
        print('2. Save game')
        print('3. Quit')
        print('4. Equip weapon')

    def __display_player_stats(self):
        player = self.player_character
        print('\n--- Player Stats ---')
        print('Name:', player.name)
        print('Level:', player.level)
        print('Hit Points:', player.hit_points)
        print('Armor Class:', player.armor_class)
        if player.equipped_item is None:
            print('Weapon: None')
        else:
            print('Weapon:', player.equipped_item.name)

    def __equip_weapon(self):
        print('\n0. Unarmed')
        for i in range(len(self.player_character.inventory)):
            item = self.player_character.inventory[i]
            print(str(i + 1) + '.', item.name)
        choice = input('Choose a weapon: ')
        if choice.isdigit():
            index = int(choice) - 1
            if -1 <= index < len(self.player_character.inventory):
                self.player_character.equip_item(index)
                return
        print('Invalid weapon selection.')

    def __save(self):
        # Each line of the file stores a different part of the player state.
        data = self.player_character.save_data()
        with open('save.txt', 'w') as file:
            file.write(data['name'] + '\n')
            file.write(str(data['level']) + '\n')
            file.write(str(data['hit_points']) + '\n')
            file.write(str(data['strength']) + '\n')
            file.write(str(data['dexterity']) + '\n')
            file.write(str(data['armor_class']) + '\n')
            file.write(','.join(data['inventory']) + '\n')
            file.write(str(data['equipped_item']) + '\n')
        print('Game saved!')

    def __load(self):
        try:
            with open('save.txt', 'r') as file:
                name = file.readline().strip()
                level = int(file.readline())
                hit_points = int(file.readline())
                strength = int(file.readline())
                dexterity = int(file.readline())
                armor_class = int(file.readline())
                inventory = file.readline().strip().split(',')
                equipped_item = int(file.readline())

            player = PlayerCharacter(name, level, hit_points,
                                     strength, dexterity, armor_class)
            for name in inventory:
                if name == 'Scimitar':
                    player.pickup_item(Scimitar())
                elif name == 'Shortsword':
                    player.pickup_item(Shortsword())
            player.equip_item(equipped_item)
            self.player_character = player
            print('Game loaded!')
        except FileNotFoundError:
            print('No saved game found.')
        except ValueError:
            print('Could not read saved game.')

    def __action(self):
        choice = input('Choose an option: ')
        if choice == '1':
            # Encounter supports levels 1 through 3.
            self.__encounters = []
            level = min(self.player_character.level, 3)
            for i in range(1, level + 1):
                self.__encounters.append(Encounter(i))
            encounter = random.choice(self.__encounters)
            try:
                encounter.start(self.player_character)
            except (ValueError, KeyError):
                print('Invalid target. Returning to the menu.')
        elif choice == '2':
            self.__save()
        elif choice == '3':
            return False
        elif choice == '4':
            self.__equip_weapon()
        else:
            print('Invalid option.')
        return True

    def run(self):
        print(r"""
 ____                                   /\        
|  _ \ _ __ __ _ _ __  ___(_) | __     /  \
| | | | '__/ _` | '_ \/ __| | |/ /    |    |
| |_| | | | (_| | | | \__ \ |   <     |    |
|____/|_|  \__,_|_| |_|___/_|_|\_\    |____|
                                    ===|  |===
           ReLaunched                  |  |
          By Kyle Sewell               |__|
                                        ()
""")
        while self.player_character is None:
            print('1. New game')
            print('2. Load game')
            print('3. Quit')
            choice = input('Choose an option: ')
            if choice == '1':
                name = input('Enter your character name: ')
                self.player_character = PlayerCharacter(name)
                self.player_character.pickup_item(Scimitar())
                self.player_character.pickup_item(Shortsword())
                self.player_character.equip_item(0)
            elif choice == '2':
                self.__load()
            elif choice == '3':
                return
            else:
                print('Invalid option.')

        playing = True
        while playing:
            self.__display_player_stats()
            self.__display_menu()
            playing = self.__action()
        print('Thanks for playing!')
