productNames = ("Green Tea", "Black Tea", "White Tea")

print(productNames[0])
# productNames[0] = "Red Tea" # TypeError: 'tuple' object does not support item assignment

grey = (120, 120, 120)

def intensify_component(component, factor):
    return min(int(component * factor), 255)

def intensify(color, factor=1.1):
    r, g, b = color
    return (intensify_component(r, factor), 
            intensify_component(g, factor),
            intensify_component(b, factor))

print(intensify(grey))
print(intensify((100, 150, 200), factor=1.2))
print(intensify((100, 150, 200), 1.5))


