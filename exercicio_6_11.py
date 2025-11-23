cities = {'florianopolis':
           {
            'country': 'brasil',
            'population': '100.000',
            'fact': 'is an iland'
           },
           'orlando': {
            'country': 'eua',
            'population': '300.000',
            'fact': 'has parks'
           },
           'toronto': 
           {
            'country': 'canada',
            'population': '50.000',
            'fact': 'it is cold'
           }
}

for citie, citie_info in cities.items():
    print(f"The name of the citie is {citie} and some facts about it is:")
    country = citie_info['country']
    population = citie_info['population']
    fact = citie_info['fact']
    print(country)
    print(population)
    print(fact)
