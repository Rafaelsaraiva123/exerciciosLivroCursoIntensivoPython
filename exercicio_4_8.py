#Esse exercicio usa o range para criar uma lista de 1 a 10 que será usada para calcular o cubo
#e depois escrever esses números na tela 

cubos = []

for cubo in range(1,11):
    cubos.append(cubo**3)

for valor in cubos:
    print(valor)