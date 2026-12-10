from creature import Creature

class Plant(Creature):
    def __init__(self, name):
        super().__init__(name, 0, 15, 50)