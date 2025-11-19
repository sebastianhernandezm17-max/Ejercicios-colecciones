filas = int(input("Número de filas: "))
columnas = int(input("Número de columnas: "))

print(" MATRIZ A")
A = []
for i in range(filas):
    fila = []
    for j in range(columnas):
        valor = float(input(f"A[{i}][{j}]: "))
        fila.append(valor)
    A.append(fila)

print("MATRIZ B")
B = []
for i in range(filas):
    fila = []
    for j in range(columnas):
        valor = float(input(f"B[{i}][{j}]: "))
        fila.append(valor)
    B.append(fila)

resultado = []
for i in range(filas):
    fila_res = []
    for j in range(columnas):
        suma = A[i][j] + B[i][j]
        fila_res.append(suma)
    resultado.append(fila_res)

print("MATRIZ RESULTADO")
for fila in resultado:
    print(fila)

