A = [2,4,6,8]
B = [4,5,6,9]
paresA = {x for x in A if x % 2 == 0}
paresB = {x for x in B if x % 2 == 0}
comunes = paresA & paresB
print(comunes)  
