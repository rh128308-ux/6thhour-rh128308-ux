#Name:
#Class: 6th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).
print("\u2764 "),print("A","\u03B4"),print("\u2764 ")


partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

def villain_dmg_reroll():
    global villaindmg,enemyDict

    dragondmg= random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    enemyDict["Dragon"].update({"Damage" : dragondmg})

    orcdmg = random.randint(1,12) + 3
    enemyDict["Orc"].update({"Damage": orcdmg})

    mindmg = random.randint(1,10) + random.randint(1,10) + 4
    enemyDict["Mindflayer"].update({"Damage": mindmg})

    trodmg = random.randint(1,6) + random.randint(1,6) + 4
    enemyDict["Troll"].update({"Damage": trodmg})

    Gobdmg = random.randint(1,6) + 2
    enemyDict["Goblin"].update({"Damage": Gobdmg})


def hero_dmg_reroll():
    global herodmg, partyDict

    Laezeldmg = random.randint(1,6) + random.randint(1,6) + 3
    partyDict["Laezel"].update({"Damage": Laezeldmg})

    Shadowdmg = random.randint(1,6) + 3
    partyDict["Shadowheart"].update({"Damage": Shadowdmg})

    Galedmg = random.randint(1,10) + random.randint(1,10)
    partyDict["Gale"].update({"Damage": Galedmg})

    Astariondmg = random.randint(1,8) + random.randint(1,6) + 4
    partyDict["Astarion"].update({"Damage": Astariondmg})




print("hello world")
print("Baldur's Gate 3 (prototype)")

#Combat consists of these steps:

hero = input("Which Hero fights?(Laezel, Shadowheart, Gale, Astarion): ")
print(hero)

villain = input("Which Villain fights?(Goblin, Orc, Troll, Mindflayer, Dragon):")
print(villain)


#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.

#1st step: determining beginner
print("roll for initiative")
time.sleep(1)
initiative_hero = random.randint(1,20)
print(initiative_hero)
heroint = partyDict[hero]["Init"]
initiative_hero_sum = initiative_hero + heroint
print(initiative_hero_sum)

time.sleep(1)

print("roll of villain")
initiative_villain = random.randint(1,20)
print(initiative_villain)
time.sleep(1)
villainint = enemyDict[villain]["Init"]
initiative_villain_sum = initiative_villain + villainint
print(initiative_villain_sum)

if initiative_villain_sum > initiative_hero_sum:
    print("villain wins!")
    villain_wins = True

else:
    print("Hero wins!")
    villain_wins = False

#Villain
def monste_attackdamage():
    global villaindmg, partyDict, enemyDict
    villaindmg = enemyDict[villain]["Damage"]
    partyDict[hero]["HP"] -= villaindmg
    print("villain delt:",villaindmg,"dmg")
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("")
    time.sleep(2)


def monste_attackdamage_crit():
    global villaindmg, partyDict, enemyDict
    villaindmg = enemyDict[villain]["Damage"] * 2
    partyDict[hero]["HP"] -= villaindmg
    print("crit")
    print("villain delt:",villaindmg,"dmg")
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("")
    time.sleep(2)


def monste_attackdamage_miss():
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("miss")
    print("")
    time.sleep(2)

def monste_attackdamage_low():
    print("attackroll too low/AC to high, no dmg")
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("")
    time.sleep(2)


def villain_roll():
    print("villain rolls for attack")
    time.sleep(1)
    attack_roll = enemyDict[villain]["AtkMod"] + random.randint(1,20)
    if attack_roll - enemyDict[villain]["AtkMod"] == 20:
        monste_attackdamage_crit()

    elif attack_roll >= partyDict[hero]["AC"]:
        monste_attackdamage()

    elif attack_roll == 1:
        monste_attackdamage_miss()

    elif attack_roll < enemyDict[villain]["AC"]:
        monste_attackdamage_low()

#Hero
def hero_attackdamage():
    global villaindmg, partyDict, enemyDict, herodmg
    herodmg = partyDict[hero]["Damage"]
    enemyDict[villain]["HP"] -= herodmg
    print("hero dealt:", herodmg,"dmg")
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("")
    time.sleep(2)


def hero_attackdamage_crit():
    global villaindmg, partyDict, enemyDict, herodmg
    herodmg = partyDict[hero]["Damage"] * 2
    print("crit")
    enemyDict[villain]["HP"] -= herodmg
    print("hero dealt:", herodmg,"dmg")
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("")
    time.sleep(2)


def hero_attackdamage_miss():
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("miss")
    print("")
    time.sleep(2)


def hero_attackdamage_low():
    print("attackroll too low/AC to high, no dmg")
    print("Hero HP is:", partyDict[hero]["HP"])
    print("Villain HP is:", enemyDict[villain]["HP"])
    print("")
    time.sleep(2)

def hero_roll():
    print("hero rolls for attack")
    time.sleep(1)
    attack_roll = partyDict[hero]["AtkMod"] + random.randint(1, 20)
    if attack_roll - partyDict[hero]["AtkMod"] == 20:
        hero_attackdamage_crit()

    if attack_roll >= enemyDict[villain]["AC"]:
        hero_attackdamage()

    elif attack_roll == 1:
        hero_attackdamage_miss()

    elif attack_roll < enemyDict[villain]["AC"]:
        hero_attackdamage_low()


def fight():
    global villain_wins, partyDict,enemyDict,hero_roll,villaindmg,villain_roll
    while partyDict[hero]["HP"] > 0 and enemyDict[villain]["HP"] > 0:
        if villain_wins == False:
            hero_roll()
            hero_dmg_reroll()
            if enemyDict[villain]["HP"] <= 0:
                print("Hero HP is:", partyDict[hero]["HP"])
                print("Villain HP is:", enemyDict[villain]["HP"])
                print("Hero wins!")
                print("\u2764 "), print("A", "\u03B4"), print("\u2764 ")
                exit()
            else:
                villain_roll()
                villain_dmg_reroll()
                if partyDict[hero]["HP"] <= 0:
                    print("Hero HP is:", partyDict[hero]["HP"])
                    print("Villain HP is:", enemyDict[villain]["HP"])
                    print("villain wins!")
                    print("\u2764 "), print("A", "\u03B4"), print("\u2764 ")
                    exit()
                else:
                    continue

        else:
            villain_roll()
            villain_dmg_reroll()
            if partyDict[hero]["HP"] <= 0:
                print("Hero HP is:", partyDict[hero]["HP"])
                print("Villain HP is:", enemyDict[villain]["HP"])
                print("villain wins!")
                print("\u2764 "), print("A", "\u03B4"), print("\u2764 ")
                exit()
            else:
                hero_roll()
                hero_dmg_reroll()
                if enemyDict[villain]["HP"] <= 0:
                    print("Hero HP is:", partyDict[hero]["HP"])
                    print("Villain HP is:", enemyDict[villain]["HP"])
                    print("Hero wins!")
                    print("\u2764 "), print("A", "\u03B4"), print("\u2764 ")
                    exit()
                else:
                    continue

fight()

print("\u2764 "),print("A","\u03B4"),print("\u2764 ")
print("A","\u03B4")