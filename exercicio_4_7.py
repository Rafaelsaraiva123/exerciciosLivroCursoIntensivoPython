#Esse exercicio cria uma lista multiplos de tres que vai de 3 a 30 e utiliza o for loop para exibit os números

numeros_multiplos_de_tres = ['3']

for numero in range(3,31):
    numeros_multiplos_de_tres.append(numero*3)

for numero_multiplo in numeros_multiplos_de_tres:
    print(numero_multiplo)