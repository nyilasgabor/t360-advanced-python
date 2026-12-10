from fish import Fish
from plant import Plant
from aquarium import Aquarium

goldfish = Fish("Goldfish")
clownfish = Fish("Clownfish")

seaweed = Plant("Seaweed")
kelp = Plant("Kelp")

aquarium = Aquarium([goldfish, clownfish, seaweed, kelp])

print(aquarium.status())

amount = 50

print(f"Feeding with {amount}")
aquarium.feed(amount)
print(aquarium.status())

amount = 80

print(f"Feeding with {amount}")
aquarium.feed(amount)
print(aquarium.status())



