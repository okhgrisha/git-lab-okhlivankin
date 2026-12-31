import datetime as dt

g = int(input("Введите год: "))
m = int(input("Введите номер месяца: "))
n = int(input("Введите число: "))

today = dt.date(year=g, month=m, day=n)
one_day = dt.timedelta(days=1)

yesterday = today - one_day
tomorrow = today + one_day

print(f"Вчера: {yesterday}")
print(f"Сегодня: {today}")
print(f"Завтра: {tomorrow}")
