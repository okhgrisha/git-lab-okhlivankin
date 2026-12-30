import math as m

x = -2.235
y = -0.823
z = 0.522

a = m.exp(abs(x - y)) + abs(x - y) ** (x + y)
b = m.atan(x) + m.acos(z)

print(f"{a=}\n{b=}")
