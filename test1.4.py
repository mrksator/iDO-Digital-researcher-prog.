def draw_star():
    for i in (range(5)):
        print("*" * 5)
draw_star()
print()

def draw_star2(h, w):
    for i in range(h):
        print("*" * w)
draw_star2(10, 10)

def change_num(a, b):
    a = 1
    b = 2
    print(a, b)
x = 3
y = 4
print(x, y)
change_num(x, y)
print(x, y)

print(2**1**2)

stud = 29
mat = 100500
print(mat // stud, mat % stud)

x = 0
y = 10
z = y - 5
y = 2 * z
x = y - 20
print(x)

x = 2
y = -1
z = x - y
z = z + 12
x = y
y = 5
x = z + y - 7
print(x)

print((-5)**2)
print(-50**2)

t1 = "Какой хороший день,"
t2 = 'Учиться мне не лень!'

print('t1')
print('t2')

x = 10 // (8 % 7)
y = 25 % x * 2 - 15 % 2 * 3
print(x + y)

print(1 + 3 + 4)

print("Введите число, чтобы найти его квадрат")
for i1 in range(1):
    numb = int (input())
    print("Квадрат числа", numb, "=", numb**2)
print("Конец цикла")

count = 0
for i2 in range(11):
    num = 11
    if num > 11:
       count +=num
print("Сумма чисел больше 11 равна", count)

