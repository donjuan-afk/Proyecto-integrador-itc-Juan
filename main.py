"""
Proyecto 5: Gestión de Inventario.

Registra productos (clave, descripción, cantidad y precio),
calcula totales y genera reportes.

Ejecución: python main.py  (utilidades.py debe estar en la misma carpeta)
Nota: los datos se guardan en memoria y se pierden al cerrar el programa.
"""

# Módulo propio con la clase Producto y las funciones de apoyo
import utilidades as util

# Un producto con menos unidades que este límite se marca como "BAJO"
STOCK_MINIMO = 5


def mostrar_menu():
    """Imprime las opciones del menú principal."""
    print("\n===== GESTIÓN DE INVENTARIO =====")
    print("1. Registrar producto")
    print("2. Buscar producto")
    print("3. Actualizar existencias")
    print("4. Reporte de inventario")
    print("5. Salir")


def registrar_producto(inventario):
    """Pide los datos de un producto y lo agrega a la lista."""
    # La clave se guarda en mayúsculas para que "a1" y "A1" sean la misma
    clave = util.pedir_texto("Clave: ").upper()

    # No se permiten claves repetidas
    if util.buscar_producto(inventario, clave) is not None:
        print(f"Ya existe un producto con la clave {clave}.")
        return

    descripcion = util.pedir_texto("Descripción: ")
    cantidad = util.pedir_entero("Cantidad: ")
    precio = util.pedir_precio("Precio unitario: $")

    inventario.append(util.Producto(clave, descripcion, cantidad, precio))
    print(f"Producto {clave} registrado.")


def consultar_producto(inventario):
    """Busca un producto por clave y muestra sus datos."""
    clave = util.pedir_texto("Clave a buscar: ").upper()
    producto = util.buscar_producto(inventario, clave)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(f"Descripción: {producto.descripcion}")
        print(f"Cantidad: {producto.cantidad}")
        print(f"Precio: ${producto.precio:,.2f}")
        print(f"Importe: ${producto.importe():,.2f}")


def actualizar_existencias(inventario):
    """Registra una entrada (+) o salida (-) de unidades."""
    clave = util.pedir_texto("Clave del producto: ").upper()
    producto = util.buscar_producto(inventario, clave)

    if producto is None:
        print("Producto no encontrado.")
        return

    print(f"Existencia actual: {producto.cantidad}")
    # El mínimo evita que la existencia quede en números negativos
    cambio = util.pedir_entero("Unidades (+ entrada, - salida): ",
                               -producto.cantidad)
    producto.cantidad += cambio
    print(f"Nueva existencia: {producto.cantidad}")


def mostrar_reporte(inventario):
    """Muestra la tabla de productos y los totales."""
    if not inventario:
        print("El inventario está vacío.")
        return

    # Encabezado de la tabla con columnas alineadas
    print(f"\n{'Clave':<8}{'Descripción':<22}{'Cant.':>6}"
          f"{'Precio':>12}{'Importe':>14}  Aviso")

    for p in inventario:
        if p.cantidad == 0:
            aviso = "AGOTADO"
        elif p.cantidad < STOCK_MINIMO:
            aviso = "BAJO"
        else:
            aviso = ""
        # [:21] recorta descripciones largas para no desalinear la tabla
        print(f"{p.clave:<8}{p.descripcion[:21]:<22}{p.cantidad:>6}"
              f"{p.precio:>12,.2f}{p.importe():>14,.2f}  {aviso}")

    unidades, valor = util.calcular_totales(inventario)
    promedio = util.calcular_promedio(valor, unidades)

    print(f"\nProductos registrados: {len(inventario)}")
    print(f"Unidades totales: {unidades}")
    print(f"Valor total del inventario: ${valor:,.2f}")
    print(f"Valor promedio por unidad: ${promedio:,.2f}")


def main():
    """Repite el menú hasta que el usuario elija salir."""
    inventario = []  # Lista de objetos Producto
    opcion = 0
    try:
        while opcion != 5:
            mostrar_menu()
            opcion = util.pedir_entero("Elige una opción: ", 1)

            if opcion == 1:
                registrar_producto(inventario)
            elif opcion == 2:
                consultar_producto(inventario)
            elif opcion == 3:
                actualizar_existencias(inventario)
            elif opcion == 4:
                mostrar_reporte(inventario)
            elif opcion == 5:
                print("¡Hasta luego!")
            else:
                print("Esa opción no existe.")
    except (KeyboardInterrupt, EOFError):
        # Salida limpia con Ctrl+C o al cerrar la entrada
        print("\nPrograma interrumpido.")


# El programa solo inicia si este archivo se ejecuta directamente
if __name__ == "__main__":
    main() 
