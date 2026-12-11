import statistics
mean_sleep = 0
time = [1.0, 4.4, 5.5, 6.5, 7.5, 8.8, 9.0]
print("Среднее количество часов сна", statistics.mean(time))
if 7 < mean_sleep < 9:
    print("Хватает сна")
else:
    print("Сна недостаточно")

print("Дисперсия сна", statistics.variance(time))
