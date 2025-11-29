vendas = [
    ('2023', 4093), ('2021', 4320), ('2021', 5959), ('2022', 8883),
    ('2023', 9859), ('2022', 5141), ('2022', 7688), ('2022', 9544),
    ('2023', 4794), ('2021', 7178), ('2022', 3030), ('2021', 7471),
    ('2022', 4226), ('2022', 8190), ('2021', 9680), ('2022', 5616)
]

def filtrar_vendas(ano=None, minimo=None, maximo=None):
    """Filtra vendas por ano e faixa de valores."""
    return [
        (a, v) for a, v in vendas
        if (ano is None or a == ano)
        and (minimo is None or v >= minimo)
        and (maximo is None or v < maximo)
    ]

if __name__ == "__main__":
    resultado = filtrar_vendas(ano="2022", minimo=7000, maximo=9500)
    print(resultado)
