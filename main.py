# Programa: Aplicacion de promociones a productos de un restaurante
# Estudiante: Amair Antonio Villarreal Garcia
# Curso: Fundamentos de Programacion - Fase 5
# Grupo: 213022A_2204 
# Problema 2: Banco de Problemas - Fase 5
 
# Datos de la promocion
CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL = 10000
PORCENTAJE_DESCUENTO = 0.15
 
# Matriz: [Nombre del producto, Categoria, Precio base]
productos = [
    ["Gaseosa", "Bebidas", 12000],
    ["Jugo natural", "Bebidas", 8000],
    ["Cafe especial", "Bebidas", 15000],
    ["Hamburguesa", "Comidas", 22000],
    ["Limonada", "Bebidas", 11000],
    ["Pizza personal", "Comidas", 18000]
]
 
 
def calcular_precio_final(precio_base, categoria):
    """Calcula el precio final aplicando el descuento cuando corresponde."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        precio_final = precio_base * (1 - PORCENTAJE_DESCUENTO)
    else:
        precio_final = precio_base
 
    return precio_final
 
 
def mostrar_informe(matriz_productos):
    """Recorre la matriz y presenta el precio base y el precio final."""
    print("\nINFORME DE PROMOCIONES DEL RESTAURANTE")
    print("-" * 75)
    print(f'{"PRODUCTO":<20} {"CATEGORIA":<15} {"PRECIO BASE":>15} {"PRECIO FINAL":>17}')
    print("-" * 75)
 
    for producto in matriz_productos:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
 
        precio_final = calcular_precio_final(precio_base, categoria)
 
        print(f"{nombre:<20} {categoria:<15} "
              f"${precio_base:>14,.0f} ${precio_final:>16,.0f}")
 
    print("-" * 75)
 
 
# Programa principal
mostrar_informe(productos)
