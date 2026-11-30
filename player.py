from fighter import Fighter

class Player(Fighter):
  def __init__(self, name):
    super().__init__(name, 100, 10)

  def __str__(self):
    return f'용사 {super().__str__()}'
  