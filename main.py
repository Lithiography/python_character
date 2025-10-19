from typing import List, Any
from character.wit_world.exports import battle, Battle as _Battle

class MoveSkip(battle.CharacterMove):
    def __init__(self):
        self.name = "Skip"
        self.mana_cost = 0

    def get_name(self) -> str:
        return self.name

    def set_name(self, value: str) -> None:
        self.name = value

    def get_mana_cost(self) -> int:
        return self.mana_cost

    def use_move(self, user: Any, target: Any) -> battle.DamageResult:
        user.mp += 10
        return battle.DamageResult.DEFAULT
    
class MoveLaserGun(battle.CharacterMove):
    def __init__(self):
        self.name = "Laser Gun"
        self.mana_cost = 20

    def get_name(self) -> str:
        return self.name

    def set_name(self, value: str) -> None:
        self.name = value

    def get_mana_cost(self) -> int:
        return self.mana_cost

    def use_move(self, user: Any, target: Any) -> battle.DamageResult:
        if user.mp < self.mana_cost:
            return battle.DamageResult.MISS
        user.mp -= self.mana_cost
        damage = (user.atk * 1.3) - target.defense
        target.hp -= max(damage, 0)
        return battle.DamageResult.HIT

class MovePunch(battle.CharacterMove):
    def __init__(self):
        self.name = "Punch"
        self.mana_cost = 10

    def get_name(self) -> str:
        return self.name

    def set_name(self, value: str) -> None:
        self.name = value

    def get_mana_cost(self) -> int:
        return self.mana_cost

    def use_move(self, user: Any, target: Any) -> battle.DamageResult:
        if user.mp < self.mana_cost:
            return battle.DamageResult.MISS
        user.mp -= self.mana_cost
        damage = user.atk - target.defense
        target.hp -= max(damage, 0)
        return battle.DamageResult.HIT

class Character(battle.Character):
    def __init__(self):
        self.name = "Baud"
        self.HP = 4000
        self.MP = 50
        self.ATK = 80
        self.DEF = 30
        self.moves = [MoveSkip(), MovePunch(), MoveLaserGun()]

    
    def get_hp(self) -> int:
        return self.HP

    
    def set_hp(self, amount: int) -> None:
        self.HP = amount

    
    def get_mp(self) -> int:
        return self.MP

    
    def set_mp(self, amount: int) -> None:
        self.MP = amount


    
    def get_atk(self) -> int:
        return self.ATK

    
    def set_atk(self, amount: int) -> None:
        self.ATK = amount

    
    def get_def(self) -> int:
        return self.DEF

    
    def set_def(self, amount: int) -> None:
        self.DEF = amount

    
    def get_moves(self) -> List[battle.CharacterMove]:
        return self.moves

    
    def get_name(self) -> str:
        return self.name

    
    def set_name(self, value: str) -> None:
        self.name = value

class Battle(_Battle):
    def new_character(self) -> battle.Character:
        return Character()