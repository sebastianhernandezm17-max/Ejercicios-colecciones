x = input("Ingrese sus notas separada por espacios: ")
lista_str = x.split()
num = [float(x) for x in lista_str]
promedio = sum(num) / len(num)
mayor = [x for x in num if x > promedio]
print("Promedio:", promedio)
print("Mayores que el promedio:", mayor)