while True:
    try:
        x = int(input("Введите число - "))
        break
    except ValueError:
        print ("Введите корректное значение")

y = 1
while y <= x:
    z = x / y
    if z % 1 == 0 and z >= 1 :
        print (z)
    y += 1
print ("Выведены все найденные делители")
