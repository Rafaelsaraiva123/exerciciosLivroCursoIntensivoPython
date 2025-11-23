class Car:
    """Simples tentativa de representar um carro"""
    def __init__(self, make, model, year):
        """Inicializa os atributos para descrever um carro"""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Retorna um nome descritivo, formatado elegantemente"""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    
    def read_odometer(self):
        """Exibe uma frase mostrando a quelometragem do carro"""
        print(f"This car has {self.odometer_reading} miles on it.")
        
    def update_odometer(self, mileage):
        """Define a leitura do hodômetro para o valor fornecido"""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")
    
    def increment_odometer(self, miles):
        """Adiciona a quantidade fornecida à leitura do hodômetro"""
        self.odometer_reading += miles

class ElectricCar(Car):
    """Representa aspectos de um carro, específicos para veículos elétricos"""

    def __init__(self, make, model, year):
        """Inicializa os atributos da classe-pai.
            Em seguida inicializa os atributos especificos para um carro eletrico"""
        
        super().__init__(make, model, year)
        self.battery_size = 40

    def describre_battery(self):
        """Escreve uma frase descrevendo o tamanho da bateria"""
        print(f"This car has a {self.battery_size} -kwh battery")


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.describre_battery()