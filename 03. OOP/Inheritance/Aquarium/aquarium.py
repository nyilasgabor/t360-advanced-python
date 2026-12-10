class Aquarium:
    def __init__(self, creature_list):
        self.creature_list = creature_list

    def feed(self, amount):
        hungry_creatures = [creature for creature in self.creature_list if creature.hungry()]
        for hungry_creature in hungry_creatures:
            hungry_creature.feed(amount / len(hungry_creatures))

    def status(self):
        retval = ""
        for creature in self.creature_list:
            retval += creature.needs_food() + "\n"
        return retval
        
