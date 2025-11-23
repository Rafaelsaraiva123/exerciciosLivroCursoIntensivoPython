#Esse exercicio armazena lugares em uma lista e posteriormente manipula a lista
locais_para_visitar = ['salem', 'japão', 'gramado', 'escocia', 'noruega']

print(locais_para_visitar)

#Print da lista ordenada utilizando sorted
print(f"\n {sorted(locais_para_visitar)}")

#Print da lista original após imprimir uma lista ordenada por sorted
print(f"\n {locais_para_visitar}")

#Print da lista em ordem alfabetica reversa utilizando o sorted
print(f"\n {sorted(locais_para_visitar)}")

#Print da lista original após imprimir uma lista ordenada por sorted
print(f"\n {locais_para_visitar}")

#Utilizando o reverse para alterar a ordem da lista e depois imprimindo ela 
locais_para_visitar.reverse()
print(f"\n {locais_para_visitar}")

#Utilizando o reverse para voltar a lista ao original
locais_para_visitar.reverse()
print(f"\n {locais_para_visitar}")

#Utilizando o método sort para armazenar em ordem alfabetica
locais_para_visitar.sort()
print(f"\n {locais_para_visitar}")

#Utilizando o método sort para armazenar em ordem alfabetica inversa
locais_para_visitar.sort(reverse=True)
print(f"\n {locais_para_visitar}")