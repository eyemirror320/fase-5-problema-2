# Problema 2: promoción en el menú de un restaurante
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL = 25000  # Pesos colombianos
DESCUENTO = 0.15

# Cada fila contiene: nombre, categoría y precio base.
menu = [
    ["Pollo a la plancha", "Plato fuerte", 32000],
    ["Pasta al pesto", "Plato fuerte", 25000],
    ["Arroz con pollo", "Plato fuerte", 22000],
    ["Tabla de quesos", "Entrada", 30000],
    ["Torta de chocolate", "Postre", 12000],
    ["Limonada", "Bebida", 7000],
    ["Tostadas con aguacate", "Desayuno", 16000],
    ["Papas al horno", "Acompañamiento", 5000],
]


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return round(precio_base * (1 - DESCUENTO))
    return precio_base


print("Promoción del menú (precios en COP)")
print(f"{'Producto':<24} {'Precio base':>12} {'Precio final':>12}")

for nombre, categoria, precio_base in menu:
    precio_final = calcular_precio_final(categoria, precio_base)
    base = f"{precio_base:,}".replace(",", ".")
    final = f"{precio_final:,}".replace(",", ".")
    print(f"{nombre:<24} {base:>12} {final:>12}")