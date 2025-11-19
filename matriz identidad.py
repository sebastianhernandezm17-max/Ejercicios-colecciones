n = int(input("n = "))
matriz = [[0 for j in range(n)] for i in range(n)]
for i in range(n):
    matriz[i][i] = 1

for fila in matriz:
    print(fila)
