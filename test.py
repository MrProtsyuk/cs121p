import random

class Enemy:
    def __init__(self, health: int, name: str, attack: int):
        self.health = health
        self.name = name
        self.attack = attack

    def __attack__(self, other_char):
        other_char.health = other_char.health - self.attack

class Character:
    def __init__(self, health: int, name: str, attack: int):
        self.health = health
        self.name = name
        self.attack = attack

class Player(Character):
    def __init__(self, player: Character):
        health = player.health
        name = player.name
        attack = player.attack
        Character.__init__(self, health, name, attack)

    def player_attack(self, other_char):
        other_char.health = other_char.health - self.attack

class Troll(Enemy):
    def __init__(self, troll: Enemy):
        health = troll.health
        name = troll.name
        attack = troll.attack
        Enemy.__init__(self, health, name, attack)

    # def troll_attack(self, other_char):
    #     self.attack = 10
    #     other_char.health = other_char.health - self.attack
    #     return other_char.health
    def __attack__(self, other_char):
        self.attack = int(random.randrange(7,10))
        return Troll(Enemy.__attack__(self, other_char))
    
class Ghoul(Enemy):
    def __init__(self, ghoul: Enemy):
        health = ghoul.health
        name = ghoul.name
        attack = ghoul.attack
        Enemy.__init__(self, health, name, attack)

    def ghoul_attack(self, other_char):
        self.attack = int(random.randrange(7, 10))
        other_char.health = other_char.health - self.attack
        return other_char.health
    
class Meijer(Enemy):
    def __init__(self, meijer: Enemy):
        health = meijer.health
        name = meijer.name
        attack = meijer.attack
        Enemy.__init__(self, health, name, attack)

    def meijer_attack(self, other_char):
        self.attack = int(random.randrange(9, 13))
        other_char.health = other_char.health - self.attack
        return other_char.health

# player = Player(Character(100, "Hero", 12))
# troll = Troll(Enemy(85, "The Troll", 1))

# troll_battle = troll.__attack__(player)
# print(f"The Troll attacked you and now you have {troll_battle} HP")
# # # troll.enemy_attack(Player)

    print("""       I speak with a mouth and hear without ears.
        I have no body but come alive with wind.
                    What am I?""")