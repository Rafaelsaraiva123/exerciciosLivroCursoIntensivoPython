#Neste código aprendemos como verificar se uma lista está vazia e se como utilizar o if com o for

requested_toppings = []

#Ao passar o nome de uma lista em um if ela automaticamente passa pela validação se possui pelo menos um elementos
#Se tiver um elemento retornar True caso contrário retorna False

if requested_toppings:
    for requested_topping in requested_toppings:
        print(f"Adding {requested_topping}")
    print("\n Finished making your pizza!")
else:
    print("Are you sure you want a plain pizza?")

#Abaixo segue um exemplo de como utiilzar multiplas listas

available_toppings = ['mushrooms', 'olives', 'green peppers', 'pepperoni', 'pineaple', 'extra chesse']

requested_toppings_1 = ['mushrooms', 'french fries', 'extra chesse']

for request_topping in requested_toppings_1:
    if request_topping in available_toppings:
        print(f"Adding {request_topping}")
    else:
        print(f"Sorry, we don't have {request_topping}")
print("\nFinished making your pizza")