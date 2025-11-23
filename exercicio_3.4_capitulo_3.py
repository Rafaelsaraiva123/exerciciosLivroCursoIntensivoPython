#O script abaixo cria uma lista de três pessoas e gera uma mensagem para cada uma as convidando para o jantar

lista_de_convidado = ['Dracula', 'Conde Orlof', 'Rafi']

message_dracula = f"{lista_de_convidado[0]} venho por meio deste convidalo para um jantar maravilhoso"
message_orlof = f"{lista_de_convidado[1]} venho por ete convite pedir que venha para o meu jantar aonde teremos convidados maravilhoso"
message_rafi = f"{lista_de_convidado[-1]} convidei o dracula e o orlof para o jantar, vai ser um bom jantar"

print(message_dracula)
print(message_orlof)
print(message_rafi)

print(f"Venho por meio dessa carta informar que o {lista_de_convidado[0]} não poderá comparecer ao jantar")
pessoa_removida_da_lista = lista_de_convidado.pop(0)

lista_de_convidado.insert(0, 'Carmila')

message_carmila = f"{lista_de_convidado[0]} a convido para um jantar especial com pessoas especiais para mim"
print(message_carmila)

print("Acabei achando uma mesa maior então irei chamar mais gente")

lista_de_convidado.insert(0, 'Lestat')
lista_de_convidado.insert(2, 'Louis')
lista_de_convidado.append('Claudia')

message_lestat = f"{lista_de_convidado[0]} peço que venho ao jantar"
message_louis = f"{lista_de_convidado[2]} peço que venho ao jantar"
message_claudia = f"{lista_de_convidado[-1]} peço que venho ao jantar"

print(message_lestat)
print(message_louis)
print(message_claudia)

print("Peço desculpas mas a mesa não ficará pronta a tempo e posso convidar somente dois convidados")
print(lista_de_convidado)
desconvidado_1 = lista_de_convidado.pop(1)
print(f"Sinto muito mas estarei cancelando o convite {desconvidado_1}")
desconvidado_2 = lista_de_convidado.pop(0)
print(f"Sinto muito mas estarei cancelando o convite {desconvidado_2}")
desconvidado_3 = lista_de_convidado.pop(-1)
print(f"Sinto muito mas estarei cancelando o convite {desconvidado_3}")
print(lista_de_convidado)
print(f"O tamanho da lista de convidados é {len(lista_de_convidado)}")

del lista_de_convidado[0]
del lista_de_convidado[1]
del lista_de_convidado[-1]

print(lista_de_convidado)