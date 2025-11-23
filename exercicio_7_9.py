#O exercicio abaixo cria uma lista de sanduiches e vai passando os valores 
#dos sanduiches prontos para uma lista vazia e remove os sanduiches de pastrami

sandwich_orders = ['grilled chesse', 'beef sandwich', 'shawarma', 'pastrami', 'pastrami', 'pastrami']
fisnished_orders = []
print("We don't heve pastrami")

while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

print(sandwich_orders)
while sandwich_orders:
    for sandwich in sandwich_orders:
        print(f"\nYour {sandwich} is ready")
        fisnished_orders.append(sandwich)
        sandwich_orders.remove(sandwich)


print(fisnished_orders)

