#O exercicio abaixo cria uma lista de sanduiches e vai passando os valores 
#dos sanduiches prontos para uma lista vazia 

sandwich_orders = ['grilled chesse', 'beef sandwich', 'shawarma']
fisnished_orders = []

while sandwich_orders:
    for sandwich in sandwich_orders:
        print(f"\nYour {sandwich} is ready")
        fisnished_orders.append(sandwich)
        sandwich_orders.remove(sandwich)


print(fisnished_orders)

