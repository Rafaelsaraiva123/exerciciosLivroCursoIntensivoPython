def make_album(nome_artista, titulo_album, numero_musicas=None):
    """Return a dictionary with the information about the album"""
    album = {'nome_do_artista': nome_artista.title(), 'titulo_do_album': titulo_album.title()}
    if numero_musicas:
        album['numero_de_musicas'] = numero_musicas
    return album

while True:
    print("\nPor favor de informações sobre o albúm")
    print("(Digite 'q' se quiser sair do programa)")
    nome_artista = input("Nome do artista: ")
    if nome_artista == 'q':
        break

    titulo_album = input('Titulo do album: ')
    if titulo_album == 'q':
        break

    deseja_informar_numero_de_musicas = input("Se deseja informar o numero de musicas digite 'T', se não quiser informar o número de musicas digite 'N'," \
    "se quiser para o programa digite 'q': ")
    if deseja_informar_numero_de_musicas == 'T':
        numero_musicas = input('Número de musicas: ')
        informacoes_album = make_album(nome_artista, titulo_album, numero_musicas)
        print(informacoes_album)
    elif deseja_informar_numero_de_musicas == 'N':
        informacoes_album = make_album(nome_artista, titulo_album)
        print(informacoes_album)
    else:
        break


