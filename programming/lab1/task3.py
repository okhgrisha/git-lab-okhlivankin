import math as m

# x = 8.52
x = float(input())
c = 9

b = x + c**2
a = abs(b + c) ** (1 / 3)
y = m.cos(b) ** 2 + b * m.cos(a**2) ** 4

print(f"{y=}\n{a=}\n{b=}")
