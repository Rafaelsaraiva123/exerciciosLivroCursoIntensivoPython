#Esse exercicio utiliza o list comprehension para gerar o cubo do número de 1 a 10

cubos = [cubo**3 for cubo in range(1,11)]

for valor in cubos:
    print(valor)