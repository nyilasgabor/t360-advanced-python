class Creature:
    def __init__(self, name, food_level, food_limit, absorbtion_percentage):
        self.name = name
        self.food_level = food_level
        self.food_limit = food_limit
        self.absorbtion_percentage = absorbtion_percentage

    def hungry(self):
        return self.food_level < self.food_limit
    
    def feed(self, amount):
        self.food_level += amount * self.absorbtion_percentage / 100

    def needs_food(self):
        if self.hungry():
            return f"The {self.name} needs food"
        else:
            return f"The {self.name} doesn't need food"

        