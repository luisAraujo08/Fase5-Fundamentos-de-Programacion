# Fase 5 - Evaluacion Final POA
# Problema 3: Control de inventario y reabastecimiento
# Curso: Fundamentos de Programacion - Codigo 213022
#
# El programa identifica los articulos cuyo stock actual esta por debajo
# del stock minimo requerido y calcula cuantas unidades se deben pedir.

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades necesarias para alcanzar el stock minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte(inventario):
    """Muestra el nombre de cada articulo y la cantidad que debe solicitarse."""
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 58)
    print("{:<10} {:<20} {:>12}".format("Codigo", "Articulo", "Unidades"))
    print("-" * 58)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print("{:<10} {:<20} {:>12}".format(codigo, nombre, cantidad))

    print("-" * 58)
    print("Nota: si la cantidad es 0, el articulo no necesita pedido.")


def main():
    # Matriz: [codigo, nombre, stock actual, stock minimo requerido]
    inventario = [
        ["A001", "Arroz", 12, 20],
        ["A002", "Aceite", 25, 15],
        ["A003", "Azucar", 4, 10],
        ["A004", "Leche", 8, 12],
        ["A005", "Cafe", 18, 18]
    ]

    mostrar_reporte(inventario)


if __name__ == "__main__":
    main()
