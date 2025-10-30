class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        opponent.health -= self.attack_power
        print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    def heal(self):
        heal_amount = 20
        if self.health < self.max_health:
            self.health = min(self.max_health, self.health + heal_amount)
            print(f"{self.name} heals for {heal_amount}. Current health: {self.health}")
        else:
            print(f"{self.name}'s health is already full!")

class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=20)
        self.evade_next = False

    def quick_shot(self, opponent):
        print(f"{self.name} uses Quick Shot!")
        opponent.health -= self.attack_power * 2
        print(f"{opponent.name} takes {self.attack_power * 2} damage!")

    def evade(self):
        self.evade_next = True
        print(f"{self.name} prepares to evade the next attack!")

class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=20)
        self.shield_active = False

    def holy_strike(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage
        print(f"{self.name} uses Holy Strike for {damage} damage!")

    def divine_shield(self):
        self.shield_active = True
        print(f"{self.name} raises a Divine Shield to block the next attack!")

class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)

    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)

        elif choice == '2':
            if isinstance(player, Archer):
                ability_choice = input("Choose ability: (1) Quick Shot or (2) Evade: ")
                if ability_choice == '1':
                    player.quick_shot(wizard)
                elif ability_choice == '2':
                    player.evade()
                else:
                    print("Invalid choice.")

            elif isinstance(player, Paladin):
                ability_choice = input("Choose ability: (1) Holy Strike or (2) Divine Shield: ")
                if ability_choice == '1':
                    player.holy_strike(wizard)
                elif ability_choice == '2':
                    player.divine_shield()
                else:
                    print("Invalid choice.")

            elif isinstance(player, Warrior):
                print(f"{player.name} uses Battle Cry! Attack Power temporarily increased!")
                player.attack_power += 5

            elif isinstance(player, Mage):
                print(f"{player.name} casts Fireball!")
                wizard.health -= player.attack_power * 2
                print(f"The wizard takes {player.attack_power * 2} damage!")

        elif choice == '3':
            player.heal()

        elif choice == '4':
            player.display_stats()

        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()

            if isinstance(player, Archer) and player.evade_next:
                print(f"{player.name} evades the wizard's attack!")
                player.evade_next = False

            elif isinstance(player, Paladin) and player.shield_active:
                print(f"{player.name}'s Divine Shield blocks the attack!")
                player.shield_active = False

            else:
                wizard.attack(player)

        if player.health <= 0:
            print(f"\n💀 {player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"\n🎉 Victory! {player.name} has defeated {wizard.name}!")
    else:
        print(f"\n💀 Defeat... The dark wizard {wizard.name} was too strong.")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()
