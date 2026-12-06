# Fase 5 - Fundamentos de Programación
# Problema 3 - Control de Inventario

def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 12, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 7, 7],
    ["A005", "USB", 2, 5]
]

print("LISTA DE REABASTECIMIENTO")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = cantidad_a_pedir(stock_actual, stock_minimo)

    print(f"{nombre}: solicitar {pedido} unidades")
