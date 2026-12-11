import statistics
time =[60, 90, 120, 60, 50, 49]
def commute(time):
    print("Среднее время дороги", statistics.mean(time))
    print("Медианное время дороги", statistics.median(time))
commute(time)
#Логичнее выбирать ср. знач потому что лучше отображает реальное время дороги