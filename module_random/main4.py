import random
Fruits = []
while True:
    Fruit = input("Введите фрукт в список: ")
    if Fruit == "Стоп":
        break
    else:
        Fruits.append(Fruit)
print(random.choice(Fruits))
 