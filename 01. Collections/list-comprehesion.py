numbers = [1, 2, 3, 4, 5]

duplicatedNumbers = []

for number in numbers:
    duplicatedNumbers.append(number * 2)

print(duplicatedNumbers)

duplicatedNumbersComprehesion = [number * 2 for number in numbers]
print(duplicatedNumbersComprehesion)

duplicatedNumbersComprehesionFilter = [number * 2 for number in numbers if number % 2 == 0]
print(duplicatedNumbersComprehesionFilter)
