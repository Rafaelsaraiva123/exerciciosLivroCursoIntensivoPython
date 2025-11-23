#Esse programa utiliza dicionarios para armazenar informações sobre alienigenas, dicionarios começam e fecham com {}
#No dicionario eu posso armazenar mais de um tipo de informação 
alien_0 = {'x_position': 0, 'y_position': 25, 'speed': 'medium', 'color': 'green', 'points': 5}
print(f"Original position: {alien_0['x_position']}")

#Desloca o alienígena para a direita
#Estipula a distância que o alienígena deve percorrer conforme sua velocidade

if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    x_increment = 3

#A posição nova é a posição antiga mais o incremento

alien_0['x_position'] = alien_0['x_position'] + x_increment
print(f"New position: {alien_0['x_position']}")

#É possível utilizar o get para retornar um valor de um dicionario, o primeiro argumento é a chave que se esperar retornar
#e o segundo argumento é o erro a ser apresentado caso a chave não exista no dicionário 
shape_value = alien_0.get('shape', 'No shape value assigned')
print(shape_value)