favorite_places = {"Rafel": ['Orlando', 'Florianopolis'], "Rafaela": ['Orlando', 'Florianopolis'], "Adri": ['Curitiba']}

for name, places in favorite_places.items():
    print(f"\nOs lugares favoritos da pessoa {name} é:")
    for place in places:
        print(place)
