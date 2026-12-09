def greet(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

greet(name="Alice", age=30, city="New York")
print("---------------------")
greet(name="Bob", age=25, country="USA", profession="Engineer")
