frase = "hola mundo hola"
palabras = frase.split()

contador = {}
for p in palabras:
    contador[p] = contador.get(p, 0) + 1

print(contador)