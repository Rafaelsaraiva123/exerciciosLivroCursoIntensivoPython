#Exercicio abaixo cria uma lista de nome de usuários e exibe uma mensagem de acordo com cada usuário
users = ['admin', 'rafael', 'rafaela', 'beto', 'lucki']

for user in users:
    if user == 'admin':
        print("Olá administrador, gostaria de ver um relatório de status?")
    else:
        print(f"\nOlá {user.title()} obrigado por fazer login novamente")

#O código abaixo verifica se a lista de usuário está vazia
users_1 =[]

if users_1:
    for user in users:
        if user == 'admin':
            print("Olá administrador, gostaria de ver um relatório de status?")
        else:
            print(f"\nOlá {user.title()} obrigado por fazer login novamente")
else:
    print("\nÉ necessário encontrar alguns usuários")

#O código abaixo verifica se não há usuários repetidos nas listas

current_users = ['admin', 'rafael', 'rafaela', 'beto', 'lucki']
new_users = ['veronica', 'rafael', 'Beto', 'Nill', 'Lion']
current_users_lower = []

for user in current_users:
    current_users_lower.append(user.lower())

for user in new_users:
    if user.lower() in current_users_lower:
        print('Esse usuário já foi utilizado, selecione outro por favor')
    else:
        print('Nome de usuário disponivel')