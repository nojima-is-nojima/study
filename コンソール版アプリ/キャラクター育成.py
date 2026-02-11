import math
import json
import random


class Character:
    def __init__(self, name, hp, attack, exp_reward=0):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.level = 1
        self.exp = 0
        self.next_exp = 100
        self.exp_reward = exp_reward

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)

    def counter_attack(self, target):
        target.take_damage(self.attack)
        print(f"{self.name}の反撃!{target.name}に{self.attack}のダメージ")
        if target.hp == 0:
            print(f"{target.name}は倒れた")

    def show_status(self):
        return f"{self.name}のHPは{self.hp}で攻撃力は{self.attack}lv.{self.level} EXP.{self.exp}/{self.next_exp}"

    def level_up(self):
        self.level += 1
        self.hp += 10
        self.attack += 5
        print(f"{self.name}はレベルアップ,{self.level}になった")

    def attack_enemy(self, enemy):
        enemy.hp -= self.attack
        if enemy.hp < 0:
            enemy.hp = 0
        print(f"{self.name}が{enemy.name}を攻撃{self.attack}のダメージ")
        if enemy.hp == 0:
            print(f"{enemy.name}は倒れた")
            self.gain_exp(enemy.exp_reward)

    def gain_exp(self, amount):
        self.exp += amount
        print(f"{self.name}は{amount} EXPを獲得")
        while self.exp >= self.next_exp:
            self.exp -= self.next_exp
            self.level_up()
            self.next_exp = int(math.ceil(self.next_exp * 1.5))

    def save(self, filename="save.json"):
        data = {
            "name": self.name,
            "hp": self.hp,
            "attack": self.attack,
            "level": self.level,
            "exp": self.exp,
            "next_exp": self.next_exp,
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"{self.name}を{filename}に保存したよ")

    @classmethod
    def load(cls, filename="save.json"):
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            char = cls(data["name"], data["hp"], data["attack"])
            char.level = data["level"]
            char.exp = data["exp"]
            char.next_exp = data["next_exp"]
            return char


enemy_list = [
    {"name": "スライム", "hp": 50, "atk": 5, "exp": 30},
    {"name": "オオカミ", "hp": 80, "atk": 15, "exp": 50},
    {"name": "ドラゴン", "hp": 200, "atk": 60, "exp": 100},
]


def create_random_enemy():
    spec = random.choice(enemy_list)
    print("敵が現れた:", spec["name"])
    return Character(spec["name"], spec["hp"], spec["atk"], spec["exp"])


hero = Character("ゆせちゃん", 100, 50)
while True:
    enemy = create_random_enemy()
    print(hero.show_status())
    print(enemy.show_status())
    while enemy.hp > 0 and hero.hp > 0:
        hero.attack_enemy(enemy)
        if enemy.hp == 0:
            break
        enemy.counter_attack(hero)
        print(hero.show_status())
        print(enemy.show_status())
    if hero.hp == 0:
        print("ゲームオーバー")
        break
    hero.save()

    cont = input("次の敵と戦いますか？(y/n):").strip().lower()
    if cont != "y":
        print("冒険を終えました")
        break


loaded_hero = Character.load()
print(loaded_hero.show_status())
