pizzas = ['Peperoni', 'Linguiça Blumenal', 'Calabresa', '4 Queijos']
friends_pizza = pizzas[:]

pizzas.append("Marguerita")
friends_pizza.append("File com cheddar")

for pizza in pizzas:
    print(f"\nMinhas pizzas favoritas são: {pizza}")

for pizza in friends_pizza:
    print(f"\nAs pizzas favoritas do meu amigos são: {pizza}")

print("Eu amo pizza!")