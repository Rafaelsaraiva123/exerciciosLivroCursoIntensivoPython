def make_cars(fabricante, modelo, **kwargs):
    """Faz um carro"""
    kwargs['fabricante'] = fabricante
    kwargs['modelo'] = modelo
    return kwargs


subaru = make_cars('subaru', 'lancer', cor='azul')
print(subaru)