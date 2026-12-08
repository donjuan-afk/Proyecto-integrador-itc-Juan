"""Proyecto 5: Gestión de Inventario (versión simplificada, sin librerías)."""


def pedir_numero(mensaje, tipo, minimo):
    """Pide un número (int o float) mayor o igual que el mínimo y lo retorna."""
    while True:
        try:
            numero = tipo(input(mensaje))  # tipo es int o float
            if numero >= minimo:
                return numero
            print(f"Debe ser mayor o igual que {minimo}.")
        except ValueError:
            print("Entrada no válida. Escribe un número.")


def buscar(inventario, clave):
    """Retorna el producto con esa clave, o None si no existe."""
    for producto in inventario:
        if producto[0] == clave:
            return producto
    return None


def calcular_total(inventario):
    """Retorna el valor total del inventario (cantidad x precio)."""
    total = 0
    for producto in inventario:
        total += producto[2] * producto[3]
    return total


def registrar(inventario):
    """Agrega un producto: [clave, descripción, cantidad, precio]."""
    clave = input("Clave: ").strip().upper()
    if clave == "":
        print("La clave no puede estar vacía.")
    elif buscar(inventario, clave) is not None:
        print("Esa clave ya existe.")
    else:
        descripcion = input("Descripción: ").strip()
        cantidad = pedir_numero("Cantidad: ", int, 0)
        precio = pedir_numero("Precio: $", float, 0.01)
        inventario.append([clave, descripcion, cantidad, precio])
        print("Producto registrado.")


def actualizar(inventario):
    """Suma (entrada) o resta (salida) unidades a un producto."""
    producto = buscar(inventario, input("Clave: ").strip().upper())
    if producto is None:
        print("Producto no encontrado.")
    else:
        print(f"Existencia actual: {producto[2]}")
        # El mínimo evita dejar la existencia en negativo
        producto[2] += pedir_numero("Unidades (+ entrada, - salida): ", int, -producto[2])
        print(f"Nueva existencia: {producto[2]}")


def reporte(inventario):
    """Muestra los productos y el valor total."""
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return
    print(f"\n{'Clave':<8}{'Descripción':<20}{'Cant.':>6}{'Precio':>10}{'Importe':>12}")
    for clave, descripcion, cantidad, precio in inventario:
        aviso = "  <- BAJO" if cantidad < 5 else ""
        print(f"{clave:<8}{descripcion[:19]:<20}{cantidad:>6}{precio:>10.2f}"
              f"{cantidad * precio:>12.2f}{aviso}")
    print(f"\nValor total del inventario: ${calcular_total(inventario):,.2f}")


def main():
    inventario = []  # Lista de productos
    opcion = 0
    while opcion != 5:
        print("\n1. Registrar  2. Actualizar existencias  3. Reporte  4. Buscar  5. Salir")
        opcion = pedir_numero("Opción: ", int, 1)
        if opcion == 1:
            registrar(inventario)
        elif opcion == 2:
            actualizar(inventario)
        elif opcion == 3:
            reporte(inventario)
        elif opcion == 4:
            producto = buscar(inventario, input("Clave: ").strip().upper())
            print(producto if producto else "Producto no encontrado.")
        elif opcion != 5:
            print("Opción no válida.")


main()

