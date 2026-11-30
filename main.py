from player import Player
from inventory import Inventory, items
from monster import BossMonster, HiddenMonster, WeakMonster, StrongMonster

if __name__ == '__main__':
  monsters = [
    StrongMonster(),
    WeakMonster(),
    HiddenMonster(),
    BossMonster()
  ]

  player = Player(input('용사님의 이름은 무엇인가요? > '))
  inventory = Inventory(player)

  for mon in monsters:
    print(f'\n\n앗, 야생의 {mon.name}가 나타났다!\n')
    while True:
      print(mon)
      print(player)

      act = input('동작을 선택하세요. (1: 공격 | 2: 아이템) > ')
      print('\n')
      if act == '2':
        prev_health = player.health
        inventory.inventoryEnter(mon)
        print('\n')

      elif act == '1':
        player.attack(mon)
        print(f'{mon.name}에게 {player.damage}데미지를 입혔다!')

        if mon.health <= 0:
          print(f'\n{mon.name}이(가) 쓰러졌다!')

          if mon.name == '황금고블린':
            inventory.addItem(items[5])
            inventory.addItem(items[10])
          elif mon.name == '슬라임':
            inventory.addItem(items[6])
          elif mon.name == '고블린':
            inventory.addItem(items[3])
            inventory.addItem(items[9])
          break

        mon.attack(player)
        print(f'{mon.name}에게 {mon.damage}데미지를 입었다!')

      else:
        continue

      if player.health <= 0:
        break
    if player.health <= 0:
      break

  if player.health > 0:
    print(f'{player.name}은 세상을 구했다!')
  else:
    print(f'{player.name}은 세상을 구하지 못했다...')
    