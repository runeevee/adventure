import random

from entity import Entity


class Monster(Entity):
    """모든 몬스터가 함께 사용하는 기본 클래스"""

    def __init__(self, name, health, damage, exp_reward, drop_rate):
        super().__init__(name, health, damage)
        self.exp_reward = exp_reward
        self.drop_rate = drop_rate

    def attack(self):
        """플레이어에게 줄 공격 피해량 반환"""
        return self.damage

    def take_damage(self, damage):
        """피해를 받아 체력을 줄이고, 남은 체력 반환"""
        self.health = max(0, self.health - damage)
        return self.health

    def is_alive(self):
        """몬스터가 살아 있으면 True 반환"""
        return self.health > 0

    def drop_item(self, available_items):
        """아이템 후보 중 하나를 확률적으로 반환, 드랍하지 않으면 None"""
        if not available_items or random.random() >= self.drop_rate:
            return None
        return random.choice(available_items)


class WeakMonster(Monster):
    """잡몹"""
    def __init__(self):
        super().__init__("슬라임", 30, 5, 10, 0.1)


class StrongMonster(Monster):
    """기본몹"""
    def __init__(self):
        super().__init__("고블린", 60, 12, 25, 0.3)


class HiddenMonster(Monster):
    """황금고블린"""
    def __init__(self):
        super().__init__("황금고블린", 75, 15, 40, 0.7)


class BossMonster(Monster):
    """보스"""
    def __init__(self):
        super().__init__("짱센용", 150, 25, 100, 0.9)
