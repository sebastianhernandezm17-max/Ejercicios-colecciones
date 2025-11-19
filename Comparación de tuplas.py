x1 = input("Introduce la primera tupla de números : ")
x2 = input("Introduce la segunda tupla de números : ")
x1 = tuple([int(n) for n in x1.split()])
x2 = tuple([int(n) for n in x2.split()])

if x1 > x2:
    print("La primera tupla es mayor.")
elif x1 < x2:
    print("La segunda tupla es mayor.")
else:
    print("Son iguales.")
