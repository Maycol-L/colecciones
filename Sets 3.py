A = [2, 4, 6, 8]
B = [4, 5, 6, 9]

setA = set(A)
setB = set(B)

pares_comunes = {n for n in setA & setB if n % 2 == 0}

print(pares_comunes)