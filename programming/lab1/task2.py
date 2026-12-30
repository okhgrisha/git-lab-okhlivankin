import math as m

t = float(input())
r = float(input())
y = float(input())

w = (4 * t**3 + m.log(r)) / (m.exp(y + r) + 7.2 * m.sin(r))
print(w)
