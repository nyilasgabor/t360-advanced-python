class Pokemon(object):
    def __init__(self, name, type, effectiveAgainst):
        self.name = name
        self.type = type
        self.effectiveAgainst = effectiveAgainst

    def isEffectiveAgainst(self, anotherPokemon):
        return self.effectiveAgainst == anotherPokemon.type

def initializePokemon():
    pokemon = []
   
    pokemon.append(Pokemon("Bulbasaur", "grass", "water"))
    pokemon.append(Pokemon("Pikachu", "electric", "water"))
    pokemon.append(Pokemon("Charizard", "fire", "grass"))
    pokemon.append(Pokemon("Pidgeot", "flying", "fighting"))
    pokemon.append(Pokemon("Kingler", "water", "fire"))

    return pokemon

pokemon = initializePokemon()

# Every pokemon has a name and a type.
# Certain types are effective against others, e.g. water is effective against fire.

# Ash has a few pokemon.
# A wild pokemon appeared!

wildPokemon = Pokemon("Oddish", "grass", "water")

# Which pokemon should Ash use?

chosen_pokemon = None

for actual_pokemon in pokemon:
    if actual_pokemon.isEffectiveAgainst(wildPokemon) and not wildPokemon.isEffectiveAgainst(actual_pokemon):
        chosen_pokemon = actual_pokemon
        break

if chosen_pokemon:
    print(f"I choose you, {chosen_pokemon.name}!")
else:
    print("Ash has no effective pokemon against the wild pokemon.")
    
