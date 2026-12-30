n = int(input("Введите количество секунд с начала суток N: "))

hours = n // 3600
seconds_from_last_hour = n - hours * 3600

print(f"Секунд с начала последнего часа: {seconds_from_last_hour}")
