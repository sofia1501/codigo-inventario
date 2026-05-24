# ==========================================================
# PROBLEMA 3 - AUDITORÍA DE INVENTARIO
# Curso: Fundamentos de Programación - UNAD
# Descripción:
# Programa que analiza un inventario y determina qué artículos
# necesitan ser reabastecidos.
# ==========================================================

# -----------------------------
# 1. MATRIZ DE INVENTARIO
# Formato: [Código, Nombre, Stock Actual, Stock Mínimo]
# -----------------------------
inventario = [
    [101, "Arroz", 20, 30],
    [102, "Azúcar", 50, 40],
    [103, "Leche", 10, 25],
    [104, "Café", 5, 15],
    [105, "Aceite", 60, 50]
]

# -----------------------------
# 2. FUNCIÓN (MÓDULO)
# Calcula la cantidad a pedir
# -----------------------------
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad que se debe pedir para reabastecer.

    Parámetros:
        stock_actual (int): cantidad disponible
        stock_minimo (int): cantidad mínima requerida

    Retorna:
        int: cantidad a pedir
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# -----------------------------
# 3. FUNCIÓN PARA AUDITAR INVENTARIO
# -----------------------------
def auditar_inventario(lista_inventario):
    """
    Recorre el inventario y genera la lista de pedidos.

    Parámetro:
        lista_inventario (list): matriz con los artículos
    """
    print("=" * 50)
    print("📦 REPORTE DE REABASTECIMIENTO")
    print("=" * 50)

    hay_pedidos = False  # bandera para saber si hay artículos a pedir

    for articulo in lista_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        if cantidad_pedir > 0:
            hay_pedidos = True
            print(f"Código: {codigo}")
            print(f"Artículo: {nombre}")
            print(f"Stock actual: {stock_actual}")
            print(f"Stock mínimo: {stock_minimo}")
            print(f"➡ Cantidad a pedir: {cantidad_pedir}")
            print("-" * 50)

    if not hay_pedidos:
        print("✔ Todos los artículos tienen stock suficiente.")

# -----------------------------
# 4. PROGRAMA PRINCIPAL
# -----------------------------
if __name__ == "__main__":
    auditar_inventario(inventario)