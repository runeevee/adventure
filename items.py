class Item:
    wearingWp = None

    def __init__(self,name): 
        self._name = name

    def __str__(self): 
        return f"{self._name}"
    
    def useItem(self, entity):
        self._target = entity
    def CallTooltip(self):
        return f'설명'
    
class Disposable(Item):
    def __init__(self, name, healPoint):
        super().__init__(name)
        self.__healpoint = healPoint

    def useItem(self, entity):
        super().useItem(entity)
        self._target.health += self.__healpoint
        if self.__healpoint <= 0:
            print(f'\n{self._target.name}에게 {-self.__healpoint}피해 입힘\n')
        else:
            print(f'\n{self._target.name}의 체력 {self.__healpoint} 회복\n')

    def CallTooltip(self):
        return f' {self.__healpoint}HP'   

class Weapon(Item):
    def __init__(self, name, atkPoint):
        super().__init__(name)
        self.__atkPoint = atkPoint

    def useItem(self, player):
        self._target = player
        if Item.wearingWp == None:
            player.damage += self.__atkPoint
            Item.wearingWp = self._name
            print(f'\n{self._name} 장착 (공격력 {self.__atkPoint}상승)\n')
        else:
            print(f'\n{Item.wearingWp} 장착 중\n')

    def unequip(self,player):
        if Item.wearingWp == self._name:
            player.damage -= self.__atkPoint 
            Item.wearingWp = None
            print(f'\n{self._name} 장착 해제 (공격력 {self.__atkPoint}감소)\n')
        else:
            print(f'\n{self._name} 미장착\n')
    def CallTooltip(self):
            return f' {self.__atkPoint}ATK'

items = [Weapon('낡은 직검',5),
         Weapon('단검',15),
         Weapon('검',25),
         Weapon('철퇴',30),
         Weapon('룬 검',45),
         Weapon('전쟁 망치',70),
         Disposable('약초',10),
         Disposable('응급 회복약',25),
         Disposable('고급 상처약',40),
         Disposable('한방약',65),
         Disposable('활력의 파편',100),
         Disposable('투척용 단검',-20),
         Disposable('폭발 물약',-50),
         Disposable('1회용 발리스타',-145)
         ]

        