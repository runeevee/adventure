from player import Player

from monster import BossMonster, HiddenMonster, WeakMonster, StrongMonster

if __name__ == '__main__':
  monsters = [
    StrongMonster(),
    WeakMonster(),
    HiddenMonster(),
    BossMonster()
  ]

  player = Player(input('용사님의 이름은 무엇인가요? > '))

  for mon in monsters:
    print(f'\n\n앗, 야생의 {mon.name}가 나타났다!')
    print(mon, end='\n\n')
    print(player)
    act = input('동작을 선택하세요. (1: 아이템 | 2: 공격) > ')
    if act == 1:
      pass
    
    elif act == 2:
      player.attack(mon)

    