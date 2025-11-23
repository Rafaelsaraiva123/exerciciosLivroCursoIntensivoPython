responses = {}
#Define uma flag para sinalizar que a pesquisa está ativa
pooling_active = True

while pooling_active:
    #Solicita o nome e a resposta do participante
    name = input("\nWhat is your name? ")
    response = input("Which mountain you like to climb someday? ")

    #Armazena a resposta no dicionario
    responses[name] = response

    #Detecta se mais alguém participará da pesquisa
    repeat = input("Would you like to let another person respond? (yes/ no) ")
    if repeat == 'no':
        pooling_active = False


#A pesquisa está completa. Mostra os resultados
print("\n--- Poll Results ---")
for name, response in responses:
    print(f"{name} would like to climb {response}")