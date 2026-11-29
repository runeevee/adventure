from entity import Entity

class Fighter(Entity):
  def __init__(self, name, health, damage):
    super().__init__(name, health)
    self.damage = damage

  def attack(self, entity):
    entity.health -= self.damage

  def __str__(self):
    return f'{self.name}\t[체력: {self.health}\t공격력: {self.damage}]'