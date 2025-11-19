entrada = input("Ingresa números separados por espacios: ")
lista_str = entrada.split()
lista = [str(x) for x in lista_str]

tuplaSin = tuple(set(lista))

print("Tupla sin duplicados:", tuplaSin)
