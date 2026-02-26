#Вариант 12
x1 = -1
x2 = 3
dx = 1
a = 1
b = 1
c = 2
for x in range(-1, 4, 1):
    if a*b != 0 and x > 1:
        F = x / (a*b)
    elif x <= 1:
        F = a + b*x**2
    else:
        F = c*x - a
    print('x =', x, 'F =', F)
