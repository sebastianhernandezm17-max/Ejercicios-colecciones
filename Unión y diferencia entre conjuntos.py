A = input("Introduce elementos para el Conjunto A : ")
B= input("Introduce elementos para el Conjunto B: ")

A = {int(n) for n in A.split()}
B= {int(n) for n in B.split()}

print(A.union(B))       
print(A.difference(B))   
