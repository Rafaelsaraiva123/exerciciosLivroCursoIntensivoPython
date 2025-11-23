favorite_numbers = {'rafael': ['7','10'], 'rafaela': ['8','15'], 'beto': ['40','24'], 'nill': ['30','92']}
for name, numbers in favorite_numbers.items():
    print(f"\nThe favorite numbers of {name} is:")
    for number in numbers:
        print(f"{number}")