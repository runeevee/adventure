from items import *
class Inventory:
    def __init__(self,player):
        self._item = ''
        self._items = []
        self._player = player
    def inventoryEnter(self,enemy):
        self._enemy = enemy
        while flg == 3:
            print('현재 아이템 목록: ')
            for i in self._items:
                print(f'{self._items.index(i+1)}: {i}')
            flg = int(input("(아이템 사용: 1 / 장비 해제: 2 / 인벤토리 나가기: 3): "))##클래스 판별 위치 조ㅗ정필요 
            match flg:
                case 1:
                    lin = int(input("아이템 선택: "))
                    if type(self._items[lin]) is Disposable:
                        target = int(input("대상 선택(자신: 1/상대방: 2): "))
                        if target == 1 : self._items[lin].useItem(self._player);del self._items[lin]
                        elif target == 2 : self._items[lin].useItem(self._enemy);del self._items[lin]
                        else: print('취소됨.')
                    elif type(self._items[lin]) is Weapon:
                        self._items[lin].useItem(self._player)
                case 2:
                    pass
                case 3:
                    break
    def addItem(self,item):
        self._items.extend([item])
        print(f"{item.name} 획득 ")
