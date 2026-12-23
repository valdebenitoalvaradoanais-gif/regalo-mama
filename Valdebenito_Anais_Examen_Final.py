# Máquina expendedora Anais- Evaluación Final
# Nombre: Anais Valdebenito Alvarado
# Curso: Programación en Python
# Carrera: TecCiberseguridad
# Nombre profesor: Johann Konings
# Fecha de entrega: 16-12-2026

# --- Datos de productos (variables separadas para nombre, precio y cantidad) ---
ids = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
nombres = [
    "Redbull",
    "Jugo Andina Naranja",
    "Coca-Cola",
    "Coca-Cola Zero",
    "Papas fritas Lays",
    "Chocolate Sahne-Nuss",
    "Barra Wild Protein",
    "Maní salado",
    "Bigtime",
    "Ramitas",
    "Nescafé en lata",
    "Galletas Triton",
    "Mani M&M",
    "Agua Vital sin Gas",
    "Agua Vital con Gas",
]
precios = [800, 1200, 1500, 1000, 1300, 900, 700, 1100, 400, 300, 1600, 1400, 2500, 950, 850]
cantidades = [10, 8, 12, 15, 10, 9, 20, 7, 25, 30, 6, 10, 5, 8, 10]


def mostrar_catalogo():
    """Muestra el catálogo de productos disponibles."""
    print("\n" + "=" * 72)
    print(" " * 20 + "MÁQUINA EXPENDEDORA UMAYOR")
    print("=" * 72)
    print(f"{'ID':<5}{'Nombre del producto':<25}{'Precio':<12}{'Cantidad':<10}")
    print("-" * 72)
    for i in range(len(ids)):
        precio_fmt = f"${precios[i]:,}".replace(",", ".")
        print(f"{ids[i]:<5}{nombres[i]:<25}{precio_fmt:<12}{cantidades[i]:<10}")
    print("=" * 72)


def pedir_entero(mensaje):
    """Solicita un número entero y valida que la entrada sea correcta."""
    while True:
        valor = input(mensaje).strip()
        if valor.lstrip("-").isdigit():
            return int(valor)
        print("Entrada inválida. Debe ingresar un número entero.")


def buscar_producto(id_producto):
    """Retorna el índice del producto si existe, o -1 si no existe."""
    for i in range(len(ids)):
        if ids[i] == id_producto:
            return i
    return -1


def pedir_opcion(mensaje, opciones_validas):
    """Solicita una opción y valida que esté dentro de las permitidas."""
    while True:
        opcion = input(mensaje).strip().lower()
        if opcion in opciones_validas:
            return opcion
        print(f"Opción inválida. Ingrese una de las siguientes opciones: {', '.join(opciones_validas)}")


def procesar_compra():
    """Gestiona el flujo de compra de un cliente."""
    # Carrito acumula: [nombre_producto, cantidad_comprada, valor_acumulado]
    carrito = []
    total = 0
    total_productos = 0

    seguir_comprando = True
    while seguir_comprando:
        # Se muestra el catálogo (al iniciar y en cada nueva compra dentro del flujo)
        mostrar_catalogo()

        # Selección de producto con validación de existencia
        while True:
            id_sel = pedir_entero("Seleccione el ID del producto que desea comprar: ")
            indice = buscar_producto(id_sel)
            if indice == -1:
                print("El producto seleccionado no existe. Por favor, seleccione un producto existente.")
            elif cantidades[indice] == 0:
                print(f"El producto '{nombres[indice]}' no tiene stock disponible. Seleccione otro producto.")
            else:
                break

        # Selección de cantidad con validación de stock disponible
        while True:
            cantidad_sel = pedir_entero(f"Ingrese la cantidad de '{nombres[indice]}' que desea comprar: ")
            if cantidad_sel <= 0:
                print("La cantidad debe ser mayor a 0.")
            elif cantidad_sel > cantidades[indice]:
                print(f"Cantidad no disponible. Stock actual de '{nombres[indice]}': {cantidades[indice]}.")
                print("Por favor, ingrese una cantidad válida.")
            else:
                break

        # Descontar stock y acumular compra
        cantidades[indice] -= cantidad_sel
        valor_linea = precios[indice] * cantidad_sel
        carrito.append([nombres[indice], cantidad_sel, valor_linea])
        total += valor_linea
        total_productos += cantidad_sel

        print(f"\nProducto agregado: {nombres[indice]} x{cantidad_sel} = ${valor_linea:,}".replace(",", "."))

        # Consultar si desea seguir comprando (validado)
        respuesta = pedir_opcion("¿Desea seguir comprando? (si/no): ", ["si", "no"])
        if respuesta == "no":
            seguir_comprando = False

    # Forma de pago
    print("\n--- Formas de pago ---")
    print("1. Débito")
    print("2. Crédito (3% de descuento sobre el monto total)")
    metodo = pedir_opcion("Seleccione forma de pago (1/2): ", ["1", "2", "debito", "credito", "débito", "crédito"])
    if metodo in ("2", "credito", "crédito"):
        metodo_pago = "Crédito"
        descuento = int(round(total * 0.03))
        total_con_descuento = total - descuento
    else:
        metodo_pago = "Débito"
        descuento = 0
        total_con_descuento = total

    # Nombre del cliente (se solicita al momento de pagar para el resumen)
    nombre_cliente = input("\nIngrese su nombre: ").strip()
    while nombre_cliente == "":
        print("El nombre no puede estar vacío.")
        nombre_cliente = input("Ingrese su nombre: ").strip()

    # Resumen de compra
    print("\n" + "=" * 72)
    print(" " * 24 + "RESUMEN DE COMPRA")
    print("=" * 72)
    print(f"Nombre del cliente: {nombre_cliente}")
    print(f"Forma de pago: {metodo_pago}")
    print("-" * 72)
    print(f"{'Producto':<25}{'Cantidad':<12}{'Valor acumulado':<20}")
    print("-" * 72)
    for item in carrito:
        valor_fmt = f"${item[2]:,}".replace(",", ".")
        print(f"{item[0]:<25}{item[1]:<12}{valor_fmt:<20}")
    print("-" * 72)
    print(f"Cantidad de productos comprados: {total_productos}")
    print(f"Monto final: ${total:,}".replace(",", "."))
    if metodo_pago == "Crédito":
        print(f"Descuento (3%): -${descuento:,}".replace(",", "."))
        print(f"Monto final con descuento: ${total_con_descuento:,}".replace(",", "."))
    print("=" * 72)
    print("¡Gracias por su compra!\n")


def main():
    """Bucle principal: al finalizar cada compra vuelve al catálogo actualizado."""
    print("Bienvenido/a a la máquina expendedora de Anais.")
    while True:
        procesar_compra()
        # Requisito 12: al finalizar la compra y entregar el resumen,
        # se vuelve al catálogo con la cantidad de productos actualizada.
        print("Volviendo al catálogo de productos...\n")


if __name__ == "__main__":
    main()
