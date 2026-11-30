from entity import * ##테스트용
from items import *
class Inventory:
    def __init__(self, player):
        self._item = ''
        self._items = []
        self._player = player
    def inventoryEnter(self, enemy):
        self._enemy = enemy
        flg=1
        while flg == 1:
            print('현재 아이템 목록: ')
            for i in range(0,len(self._items)):
                print(f'{self._items.index(self._items[i])+1}: {self._items[i]} / {self._items[i].CallTooltip()}')
            lin = int(input("아이템 선택(번호 입력/인벤토리 나가기: 0): ")) -1
            if lin < 0 or lin > len(self._items):
                flg = 0
                print("\n인벤토리를 닫습니다.")
                break
            if type(self._items[lin]) is Disposable:
                target = int(input("사용할 대상 선택(자신: 1/상대방: 2): "))
                if target == 1 : self._items[lin].useItem(self._player);del self._items[lin]
                elif target == 2 : self._items[lin].useItem(self._enemy);del self._items[lin]
                else: print('\n취소됨.')
            elif type(self._items[lin]) is Weapon:
                isUse = int(input('(장비 장착: 1/ 장비 해제: 2): '))
                if isUse == True:
                    self._items[lin].useItem(self._player)
                else:
                    self._items[lin].unequip(self._player)
    def addItem(self,item):
        self._items.extend([item])
        print(f"{item} 획득 ")

'''
테스트용(완료)
e1 = Entity('a',100,10)
inv = Inventory(e1)
inv.addItem(items[0])
inv.addItem(items[6])
inv.addItem(items[13])
inv.inventoryEnter(e1)
'''
