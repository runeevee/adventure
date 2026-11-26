
class Item:
    wearingWp = None
    def __init__(self,name): 
        self._name = name

    def __str__(self): 
        return f"{self._name}"
    
    def useItem(self, entity):
        self._target = entity

class Disposable(Item):
    def __init__(self, name, healPoint):
        super().__init__(name)
        self.__healpoint = healPoint

    def useItem(self, entity):
        super().useItem(entity)
        self._target.health += self.__healpoint
        if self.__healpoint <= 0:
            print(f'{self.target}에게 {-self.__healpoint}피해 입힘')
        else:
            print(f'{self.__healpoint} 회복')
        

class Weapon(Item):
    def __init__(self, name, atkPoint):
        super().__init__(name)
        self.__atkPoint = atkPoint

    def useItem(self,player):
        self._target = player
        if Item.wearingWp != self.name:
            player.damage += self.__atkPoint
            Item.wearingWp = self.name
            print(f'{self.name} 장착')
        else:
            print(f'{Item.wearingWp} 장착 중')
    def unequip(self,player):
        if Item.wearingWp != self.name:
            player.damage -= self.__atkPoint 
            Item.wearingWp = None
            print(f'{self.name} 장착 해제')



        