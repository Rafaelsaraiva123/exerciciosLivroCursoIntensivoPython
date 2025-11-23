def city_country(city, country):
    """Return a formated string with the city and the country"""
    full_string = f"{city}, {country}"
    return full_string.title()


print(city_country('Florianopolis', 'Brasil'))
print(city_country('Lisboa', 'portugal'))
print(city_country('Tokyo', 'Japao'))