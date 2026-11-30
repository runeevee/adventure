import random

from fighter import Fighter


class Monster(Fighter):
    """모든 몬스터가 함께 사용하는 기본 클래스"""

    def __init__(self, name, health, damage_min, damage_max, exp_reward, drop_rate):
        if damage_min > damage_max:
            raise ValueError("최소 공격력은 최대 공격력보다 클 수 없습니다.")
        super().__init__(name, health, damage_max)
        self.damage_min = damage_min
        self.damage_max = damage_max
        self.exp_reward = exp_reward
        self.drop_rate = drop_rate

    def attack(self, entity):
        """범위 안에서 무작위 피해를 주고 실제 피해량을 반환"""
        damage = random.randint(self.damage_min, self.damage_max)
        self.damage = damage
        entity.health = max(0, entity.health - damage)
        return damage

    def __str__(self):
        return f'{self.name}\t[체력: {self.health}\t공격력: {self.damage_min}-{self.damage_max}]'

    def take_damage(self, damage):
        """피해를 받아 체력을 줄이고, 남은 체력 반환"""
        self.health = max(0, self.health - damage)
        return self.health

    def is_alive(self):
        """살아 있으면 True 반환"""
        return self.health > 0

    def drop_item(self, available_items):
        """아이템 후보 중 하나를 확률적으로 반환, 드랍하지 않으면 None"""
        if not available_items or random.random() >= self.drop_rate:
            return None
        return random.choice(available_items)


class WeakMonster(Monster):
    """잡몹"""
    def __init__(self):
        super().__init__("슬라임", 30, 4, 6, 10, 0.1)


class StrongMonster(Monster):
    """기본몹"""
    def __init__(self):
        super().__init__("고블린", 60, 10, 14, 25, 0.3)


class HiddenMonster(Monster):
    """황금고블린"""
    def __init__(self):
        super().__init__("황금고블린", 75, 13, 17, 40, 0.7)


class BossMonster(Monster):
    """보스"""
    def __init__(self):
        super().__init__("짱센용", 500, 22, 28, 100, 0.9)
