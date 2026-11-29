from fighter import Fighter

class Player(Fighter):
  def __init__(self, name):
    super().__init__(name, 100, 10)
  