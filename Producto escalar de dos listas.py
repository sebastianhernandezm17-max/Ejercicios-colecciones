a = [float(x) for x in input("Lista A: ").split()]
b = [float(x) for x in input("Lista B: ").split()]
producto_escalar = sum(a[i] * b[i] for i in range(len(a)))
print("Producto escalar =", producto_escalar)