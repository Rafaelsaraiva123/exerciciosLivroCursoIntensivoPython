#List comprehensions, uma list comprehension possibilita gerar loops que precisariam de algumas linhas para serem 
#escritos serem escritos em uma unica linha de código. Uma list comprehension combina o loop for e a criação de 
#elementos novos em uma linha e anexa automaticamente cada elemento novo

squares = [value**2 for value in range(1, 11)]
print(squares)

#Para utilizar essa sintaxe, comece com um nome descritivo para a lista, como squares. Em seguida, 
#abra um conjunto de colchetes e defina a expressão para os valores que quer armazenar na lista nova
