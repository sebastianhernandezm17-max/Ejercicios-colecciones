A = input("Introduce elementos para el Conjunto A (ej: 1 2 3): ")
B = input("Introduce elementos para el Conjunto B (ej: 3 4 5): ")
    

A = {int(n) for n in A.split()}
B= {int(n) for n in B.split()}
print(A.issubset(B))  
print(B.issuperset(A))