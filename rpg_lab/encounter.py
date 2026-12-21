import random
from player_character import PlayerCharacter
from npc import Goblin

class Encounter():
    
    def __init__(self, level):
        self.__hostiles = []

        match level:
            case 1:
                self.__hostiles.append(Goblin("Goblin 1"))
            case 2:
                self.__hostiles.append(Goblin("Goblin 1"))
                self.__hostiles.append(Goblin("Goblin 2"))
            case 3:
                self.__hostiles.append(Goblin("Goblin 1"))
                self.__hostiles.append(Goblin("Goblin 2"))
                self.__hostiles.append(Goblin("Goblin 3"))

    def start(self, player_character):
        print("\n***RANDOM ENCOUNTER! ***")
        print("You encounter the following hostiles:")

        # Display the hostiles!
        for hostile in self.__hostiles:
            print(f"  {hostile.name}")
        print("Rolling for initiative!")

        # Player rolls for initiative.
        combatants = {
            random.randint(1, 20): player_character
        }
        
        # Each of the hostiles roll for initiative.
        for hostile in self.__hostiles:
            combatants[random.randint(1, 20)] = hostile

        # Order the combatants by their initiative roll.
        combatants = dict(sorted(combatants.items()))

        # Re-Key the Dictionary
        combatants = {
            i: value
            for i, value in enumerate(combatants.values())
        }

        hostile_casualties = 0

        # Continue the encounter until either the hostiles or player character die.
        while player_character.hit_points > 0 and hostile_casualties != len(combatants) - 1:

            for combatant in combatants.values():

                # If it's the Player Character's turn...
                if type(combatant) == PlayerCharacter:
                    print("\n*** Player Character's Turn ***")

                    # Prompt the player for a target.
                    for key, target in combatants.items():
                        print(f"  {key + 1}. {target.name} ({target.hit_points} HP)")

                    selection = int(input("Which target will you attack? "))
                    target = combatants[selection - 1]
                    player_character.attack(target)

                    # Check Target's Hit Points
                    if target.hit_points <= 0:
                        hostile_casualties += 1

                else:
                    # If it's a hostile's turn, attack!
                    if combatant.hit_points > 0:
                        print(f"\n*** {combatant.name}'s Turn ***")
                        combatant.attack(player_character)

                        if player_character.hit_points <= 0:
                            print(f"\n{player_character.name} DIED! GAME OVER!")
                            exit()

        if player_character.hit_points > 0:
            # Encounter Completed Successfully!
            print(f"{player_character.name} survived the encounter!")

            # Level-Up the Player Character!
            player_character.level_up()