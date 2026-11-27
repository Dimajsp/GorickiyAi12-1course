import random
total_damage = 0
while True:
    dice1 = random.randint(1, 20)
    dice2 = random.randint(1, 20)
    total = dice1 + dice2
    print(f"Выпало: {dice1} и {dice2} (Сумма{total})")

    if dice1 ==20 or dice2 == 20:
        print("Критический успех! Дракон повержен!")
    elif dice1 == 1 or dice2== 1:
        print("Критический провал! Вы падаете в ловушку!")
        total_damage += total * 2
    elif total in (40, 3):
        print("Легендарный бросок!")
        total_damage += total * 1
    else:
        print(f"Обычный ход. Итоговый урон:{total * 2}")
        total_damage += total * 2
        print(f"Общий урон за игру: {total_damage}")
    respond = input("Бросить ещё? (да/нет):")
    if respond in ["нет", "no"]:
        print(f"Игра окончена. Суммарный урон: {total_damage}")
        break        



