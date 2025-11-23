#O método sort organiza a lista de forma permanente em ordem alfabética, é possível alterar a lista para estar em ordem alfabetica reversa passando o argumento 
# reverse=True no comando sort
cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort(reverse=True)
print(cars)
cars.sort()
print(cars)

#Se for necessário manter a lista original mas apresenta-la de forma ordenada pode se usar o método sorted

bikers = ['Royal', 'Harley', 'Bmw', 'Susuki']
print("Here is the original list:")
print(bikers)
print("\nHere is the sorted list:")
print(sorted(bikers))
print("\nHere is the original list again:")
print(bikers)

#Para inverter uma lista de forma permanente pode se usar o método reverse()

print(cars)
cars.reverse()
print(cars)

#Para saber o tamanho de uma lista basta utilizar a função len()

print(len(cars))
