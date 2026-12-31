import datetime as dt

g = int(input())
m = int(input())
n = int(input())

today = dt.datetime(year=g, month=m, day=n)
day = 60 * 60 * 24

yesterday = dt.datetime.fromtimestamp(today.timestamp() - day)
tommorow = dt.datetime.fromtimestamp(today.timestamp() + day)

print(f"Вчера: {yesterday.date()}")
print(f"Сегондя: {today.date()}")
print(f"Завтра: {tommorow.date()}")
