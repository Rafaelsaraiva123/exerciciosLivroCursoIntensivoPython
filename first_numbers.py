#A função range cria uma série de números, é importante se atentar que o ultimo valor que eu passo não é o ultimo valor a ser
#mostrado é preciso entender que ele ira mostrar do número de inicio e o (numero_final - 1)

for value in range(1, 6):
    print(value)

#para converter o resultado do range em uma lista basta utilizar a função list(), ela converte o resultado em uma lista

numbers = list(range(1, 6))
print(numbers)

