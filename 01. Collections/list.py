# product1Name = "Green Tea"
# product2Name = "Black Tea"
# product3Name = "White Tea"

# print(product1Name)
# print(product2Name)
# print(product3Name)

productNames = ["Green Tea", "Black Tea", "White Tea"]

# print(productNames[0])
# print(productNames[1])
# print(productNames[2])

for productName in productNames:
    print(productName)

myList = [12, 48, 36, 24, 60]

sum = 0

for item in myList:
    sum += item

# print(sum)

print("---------------------")

productNames[0] = "Red Tea"

productNames.append("Oolong Tea") # lista végére
productNames.insert(1, "Herbal Tea") # beszúrás a megadott indexre

for productName in productNames:
    print(productName)

productNames.remove("Black Tea") # törlés a megadott elem alapján
productNames.pop() 

print("---------------------")

for productName in productNames:
    print(productName)

productNames.append("Chamomile Tea")
productNames.append("Earl Grey Tea")

print("---------------------")

for productName in productNames[0:-1:2]:
    print(productName)

print("---------------------")

if "Chamomile Tea" in productNames:
    print("Chamomile Tea is in the list")

