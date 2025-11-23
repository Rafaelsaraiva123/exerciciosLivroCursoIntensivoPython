bicycles = ['trek', 'cannondale', 'redine', 'specialized']
print(bicycles)

print(bicycles[0])
print(bicycles[0].title())
print(bicycles[1])
print(bicycles[3])
#Ao utilizar indices negatiovos o python mostra os itens do final da lista, o ultimo item é -1,o penultimo é -2, e assim por diante
print(bicycles[-1])  # Last item in the list

message = f"My first bicycle was a {bicycles[0].title()}"
print(message)
