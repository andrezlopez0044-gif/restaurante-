# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rápida", 25000],
    ["Pizza", "Comida Rápida", 32000],
    ["Ensalada César", "Saludable", 18000],
    ["Sushi", "Japonesa", 40000],
    ["Tacos", "Mexicana", 22000],
    ["Pasta Alfredo", "Italiana", 35000]
]

# Categoría objetivo y umbral
categoria_objetivo = "Comida Rápida"
umbral_precio = 20000

# Módulo para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    # Verifica si aplica descuento
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        descuento = precio_base * 0.15
        precio_final = precio_base - descuento

        print("Descuento aplicado: 15%")
        print("Valor del descuento: $", descuento)

        return precio_final

    else:
        print("Este producto no tiene descuento")
        return precio_base

# Mostrar resultados
print("MENÚ DEL RESTAURANTE\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Precio Final: $", precio_final)
    print("-----------------------------")

# Opción para salir
salir = input("Presione X para salir: ")

if salir == "X" or salir == "x":
    print("Programa finalizado")
