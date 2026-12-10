from creature import Creature

class Fish(Creature):
    def __init__(self, name):
        super().__init__(name, 0, 10, 60)
    
    # def __init__(self, name, food_level):
    #     super().__init__(name, food_level, 10, 60)