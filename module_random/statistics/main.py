import statistics
price = [340, 215, 125, 400, 130, 345, 234, 134, 199, 399, 499, 299, 232, 187]
print("Средняя стоимость", statistics.mean(price))
print("Медианная стоимость", statistics.median(price))
print("Часто встречаемая стоимость", statistics.stdev(price))
