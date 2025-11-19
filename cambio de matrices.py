A = [[1,2,3],[4,5,6]]  
filas = len(A)
cols = len(A[0])

T = [[0 for i in range(filas)] for j in range(cols)]

for i in range(filas):
    for j in range(cols):
        T[j][i] = A[i][j]

print(T) 