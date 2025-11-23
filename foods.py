#Para copiar uma lista podemos criar outra lista que é igual a uma fatia que contenha toda a lista original

my_foods = ['pizza', 'falafel', 'carrot cake']
#Cria uma outra lista que é uma copia da primeira utilizando uma fatia que contém a lista anterior
friend_foods = my_foods[:]

print("My favorite foods are:")
print(my_foods)

print("\nMy firend's favorite foods are:")
print(friend_foods)

#Adicionando itens diferentes nas duas listas para provar que são listas diferentes 
my_foods.append('cannoli')
friend_foods.append('ice cream')

print("\nMy favorite foods are:")
print(my_foods)

print("\nMy firend's favorite foods are:")
print(friend_foods)

print(f"Os três primeiros elementos da lista são {my_foods[0:3]}")
print(f"Os três elementos do meio da lista são {my_foods[1:4]}")
print(f"Os ultimos três elementos da lista são {my_foods[-4:-1]}")

for food in my_foods:
    print(f"\nMinhas comindas preferidas são: {food}")


for food in friend_foods:
    print(f"\nAs comidas preferidas do meu amigo são: {food}")