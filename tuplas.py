#Tuplas são listas que não se pode alterar os elementos, diferente da lista que é muito boa e utilizada para armazenar dados que pode mudar 
#as tuplas servem para guardar dados que queremos que permaneçam estáticos, as tuplas começam com parenteses 

dimensions = (200, 50)
print("Original dimensions")
for dimension in dimensions:
    print(dimension)

#Por mais que não se possa alterar os valores da tupla se pode alterar a tupla como um todo, eu posso atribuir uma nova tupla com novos valores a variavel
#que estava armazenando a tupla 
dimensions = (400, 100)
print("\nModified dimensions")
for dimension in dimensions:
    print(dimension)