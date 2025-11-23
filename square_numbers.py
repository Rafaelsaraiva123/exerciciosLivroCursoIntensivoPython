#No exemplo abaixo é utilizado o range parar gerar uma série de valores que é elevado ao quadrado e depois adicionado a uma lista
squares = []
for value in range(1, 11):
    squares.append(value**2)

print(squares)