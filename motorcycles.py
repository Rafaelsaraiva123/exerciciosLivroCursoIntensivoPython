#O script abaixo cria uma lista de motos e manipila os valores da lista

motorcycles = ['Honda', 'Yamaha', 'Suzuki']
print(motorcycles)

motorcycles[0] = 'Ducati'
print(motorcycles)

#O método append adiciona um elemento no final da lista, muito util para adiciona elementos a uma lista
motorcycles.append('Royal Enfiled')
print(motorcycles)

#Para adicionar um elemento na lista em uma posição especifica desejada basta utilizar o método insert, insert(N_posicao, valor_a_ser_adicionado)
motorcycles.insert(0, 'Kawasaki')
print(motorcycles)

#Para remover um elemento que se sabe o indice basta utilizar o comando del, ao deletar um elemento utilizando o comando del não é mais possível manipular
# esse elemento
del motorcycles[0]
print(motorcycles)

#É possível remover o ultimo item de uma lista utilizando o método pop, ao utilizar o método pop ainda é possível interagir com o elemento deletado da lista
last_owned = motorcycles.pop()
print(motorcycles)
print(f"The last motorcycle I owned was a {last_owned.title()}")

#É possível remover qualquer itemda lista utilizando o método pop, basta passar o indice do elemento 
first_owned = motorcycles.pop(0)
print(f"The first motorcycle I owned was a {first_owned.title()}")

#Adicionando mais itens na lista para poder removelos
motorcycles.insert(0,'bajaj')
motorcycles.insert(0, 'Harley Davidson')

#É possível utilizar o método remove para remover um elemento pelo seu valor ao invés do seu indice

print(motorcycles)
motorcycles.remove('bajaj')
print(motorcycles)
to_expensive = 'Harley Davidson'
motorcycles.remove(to_expensive)
print(motorcycles)
print(f"\nA {to_expensive.title()} is to expesive for me.")