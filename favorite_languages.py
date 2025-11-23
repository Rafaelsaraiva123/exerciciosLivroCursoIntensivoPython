favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python'
}

language = favorite_languages['sarah'].title()
print(f"Sarah's favorite language is {language}")

for name, language in favorite_languages.items():
    print(f"{name.title()} favorite language is {language.title()}")

#abaixo percorremos o dicionario com um loop em uma ordem especifica, utilizamos o sorted para ordenar as keys antes de imprimir elas na tela

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thal you for taking the poll.")

#Para retornar os valores de um dicionario sem nenhuma chave basta utilizar o metodo values 

print("\nThe following languagees have been mentioned:")
for language in favorite_languages.values():
    print(language.title())

#se o dicionario for muito grande e tiver muitos valores repetidos listar todos os valores pode
#gerar muita sugeira, para isso pode se usa o set() para criar um conjunto de valores unicos e 
#melhorar a saida 

print("\nThe following languages have been mentioned:")
for language in set(favorite_languages.values()):
    print(f"\n{language.title()}")