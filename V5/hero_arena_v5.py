import random

class Character:
    classes = {
                            1: {
                                "class": "Bandit",
                                "hp": 50,
                            },

                            2: {
                                "class": "Samurai",
                                "hp": 30,
                            },

                            3: {
                                "class": "Knight",
                                "hp": 80,
                            }
                        }
    def __init__(self):
        self.name = ""
        self.class_character = ""
        self.hp = 0
        self.weapon = None
        self.inventory = Inventory()
        
    def character_class(self , number):
        data = self.classes[number]
        self.class_character = data["class"]
        self.hp = data["hp"]     
        
    def attack(self, target):
        target.hp -= self.weapon.damage
        self.weapon.attack_effect()
        print(f"{target.name} get damage by the {self.weapon.name}\n")
            
    def is_dead(self):
        
        if self.hp <= 0 :
            print(f"The {self.name} has died\n")
            return "The game is ended"
        else:
            print(f'The {self.name} has {self.hp} hp')
    
    def use_potion(self, index):
        
        potion = self.inventory.use_potion(index)
        
        potion.use(self)
                
    def show_status(self):
        
        print(f"Name: {self.name}\n"
              f"Class: {self.class_character}\n"
              f"HP: {self.hp}\n"
              f"Damage: {self.weapon.damage}\n"                            
              f"Inventory:" , end=" ")
        self.inventory.show_items() 

        
class Item:

    def __init__(self, name):
        self.name = name

class Inventory:

    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_items(self):

        if not self.items:
            print("Inventory is Empty")
            return

        for i, item in enumerate(self.items, start=1):
            print(f"{i}) {item.name} | HP +{item.hp} | Power +{item.power_weapon}")

    def use_potion(self, index):
        
        return self.items.pop(index)
        
class Potion(Item):

    def __init__(self, name, hp, power_weapon):
        super().__init__(name)
        self.hp = hp
        self.power_weapon = power_weapon

    def use(self, character):
        
        character.hp += self.hp
        character.weapon.damage += self.power_weapon
        print(f"The {character.name} use {self.name} potion and get +{self.hp} hp " 
              f"and +{self.power_weapon} power weapon")
        

class PotionFactory:
    
    def __init__(self):
            
        self.potions = [Swallow , Shrike , Blizzard]
    
    def create_potion(self, value): 
           
        return self.potions[value - 1]()
    
    
class Swallow(Potion):
    
    def __init__(self):
            
        super().__init__("Swallow", 50 , 10)    

class Shrike(Potion):
    
    def __init__(self):
                
        super().__init__("Shrike", 30 , 20)        

class Blizzard(Potion):
    
    def __init__(self):
                
        super().__init__("Blizzard", 20 , 40)        

                  
class Weapon(Item):
    
    def __init__(self, name, damage):
        super().__init__(name)
        self.damage = damage
        
    def attack_effect(self):
        pass    

class WeaponFactory:
    
    def __init__(self):
        
        self.weapons = [Sword , Spear , Bow]

    def create_weapon(self, value):
        
        return self.weapons[value - 1]()

class Sword(Weapon):
    
    def __init__(self):
        
        super().__init__("The Rivers of Blood", 20)
    
    def attack_effect(self):
        print("Slash!")

class Spear(Weapon):
    
    def __init__(self):
            
        super().__init__("Moghwyn's Sacred Spear", 10)
    
    def attack_effect(self):
        print("Stab!")  
                              
class Bow(Weapon):
    
    def __init__(self):
            
        super().__init__("Bolt of Gransax", 15)
    
    def attack_effect(self):
        print("Shoot!")

         
class Hero(Character):

    def __init__(self):
        
        super().__init__()
    
    def hero_class(self):
        
        self.name = input("Enter your character name: ")
        while True:
            try:
                choose_class = int(input("\nChoose your hero class:\n"
                                    "1)Bandit\n"
                                    "2)Samurai\n"
                                    "3)Knight (1,2,3): Please enter number: "))
                if choose_class not in range(1,4):
                    print("Enter a valid number")
                    continue
                return choose_class    
            except ValueError:
                print("Enter a number please!!!\nTry again")
                continue
            
    def hero_weapon(self):
        
        while True:
            try:
                choose_weapon = int(input("\nChoose your hero wepon:\n"
                                    "1)The Rivers of Blood \n"
                                    "2)Moghwyn's Sacred Spear\n"
                                    "3)Bolt of Gransax (1,2,3): Please enter number: "))
                if choose_weapon not in range(1,4):
                    print("Enter a valid number")
                    continue
                return choose_weapon    
                 
            except ValueError:
                print("Enter a number please!!!\nTry again")
                continue
            
    def hero_potion(self):

        self.inventory.show_items()

        while True:

            try:

                choose = int(input("Choose potion number: "))

                if choose < 1 or choose > len(self.inventory.items):
                    print("Invalid choice")
                    continue

                self.use_potion(choose - 1)

                break

            except ValueError:
                print("Invalid choice")
    
    def show_status(self):
        
        print("\n=== HERO ===")
        super().show_status()            
        
                
class Enemy(Character):
    
    def __init__(self):
        super().__init__()
            
            
    def enemy_class(self):
        choose_class = random.randint(1,3)
        enemy_names = {
                        1: 'Billy the Kid',
                        2: 'Miyamoto Musashi',
                        3: 'Sir Thomas More'
                      }
        self.name = enemy_names[choose_class]
        return choose_class
    
    def enemy_weapon(self):
        choose_weapon = random.randint(1,3)
        return choose_weapon
    
    def enemy_potion(self):
        choose_potion = random.randint(1,3)
        return choose_potion
    
    def show_status(self):
            
        print("\n=== ENEMY ===")
        super().show_status()  
    
    
class HeroArena:
    
    
    def __init__(self):
        self.hero = Hero()
        self.enemy = Enemy()
        self.weapon_factory = WeaponFactory()
        self.potion_factory = PotionFactory()
                
                
    def run(self):
            self.hero.character_class(self.hero.hero_class())
            self.hero.weapon = self.weapon_factory.create_weapon(self.hero.hero_weapon())
            self.enemy.character_class(self.enemy.enemy_class())
            self.enemy.weapon = self.weapon_factory.create_weapon(self.enemy.enemy_weapon())
            potion = self.potion_factory.create_potion(self.enemy.enemy_potion())
            self.enemy.inventory.add_item(potion)
            
            
            while self.hero.hp > 0 and self.enemy.hp > 0:
                
                try:
                    
                    choose_hero_move = int(input("\nIt's your turn. What will you do?\n"
                                                 "1. Attack\n"
                                                 "2. Use Potion\n"
                                                 "3. Show status ?(1,2,3) : "))
                    
                    if not choose_hero_move in range(1 , 4):
                        
                        print("\nInvalid number! Try again")
                        continue
                    
                    if choose_hero_move == 1:
                        
                        self.hero.attack(self.enemy)
                        if self.enemy.is_dead():
                            
                            for item in self.enemy.inventory.items:
                                
                                self.hero.inventory.add_item(item)
                                print(f"\nYour enemy has dropped {item.name} and you loot that!")
                                
                            print("\nYour enemy is dead\n"
                                    "🏆 Hero Wins!\n")
                                     
                            break
                            
                    elif choose_hero_move == 2:
                        
                        if not self.hero.inventory.items:
                            print("\nInventory is empty!")
                            continue
                        
                        self.hero.hero_potion()
                        continue                               
                             
                    elif choose_hero_move == 3:
                        
                        self.hero.show_status()
                        continue     
                
                except ValueError:
                    
                    print("Invalid input! Try again")
                    continue    
                
                choose_enemy_move = random.randint(1, 2)

                if choose_enemy_move == 2 and self.enemy.inventory.items:

                    choose = random.randint(0, len(self.enemy.inventory.items)-1)

                    self.enemy.show_status()
                    self.enemy.use_potion(choose)

                else:

                    self.enemy.show_status()
                    self.enemy.attack(self.hero)

                    if self.hero.is_dead():

                        print("\nYour are dead\n"
                            "💀 Enemy Wins!\n")

                        print("The game has ended")
                        break
                              

c = HeroArena()
c.run()                 
