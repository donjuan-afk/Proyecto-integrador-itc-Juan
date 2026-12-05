# Proyecto-integrador-itc-Juan

Nombres: Juan Manuel Arellano Leyva

Descripción del proyecto:

En un negocio pequeño, llevar el inventario a mano provoca errores en las cuentas y hace difícil saber qué productos se están agotando.

Este programa en Python permite registrar productos (clave, descripción, cantidad y precio), buscarlos, registrar entradas y salidas, y generar un reporte con el importe de cada producto, los totales y avisos de existencia baja (menos de 5 unidades) o agotada. Los datos se guardan en memoria, por lo que se pierden al cerrar el programa.

Explicación de las funciones principales:
main(): crea la lista del inventario y repite el menú hasta salir.
mostrar_menu(): muestra las opciones.
registrar_producto(inventario): pide los datos y agrega el producto si la clave no existe.
consultar_producto(inventario): busca un producto por clave y muestra sus datos.
actualizar_existencias(inventario): suma entradas o resta salidas sin permitir existencias negativas.
mostrar_reporte(inventario): muestra la tabla de productos, los avisos y los totales.
pedir_texto(mensaje): pide un texto y no acepta que quede vacío.
pedir_entero(mensaje, minimo): pide y retorna un número entero mayor o igual que el mínimo.
pedir_precio(mensaje): pide y retorna un precio mayor que cero.
buscar_producto(inventario, clave): retorna el producto con esa clave, o None si no existe.
calcular_totales(inventario): retorna el total de unidades y el valor del inventario.
calcular_promedio(valor, unidades): retorna el valor promedio por unidad y evita dividir entre cero.

Declaración de uso de IA: Solo se uso IA en la solución de errores imprevistos que fue la libreria de utilidades.py y todo el código ha sido verificado y adaptado por mi cuenta. Adjunto los prompts
utilizados como evidencia en la carpeta /prompts.

Instrucciones para ejecutar el programa:
Instalar Python 3.12 o posterior.
Guardar main.py en una carpeta.
Abrir esa carpeta en VS Code con File → Open Folder.
Abrir una terminal con Terminal → New Terminal.
Escribir python main.py (o py main.py en Windows) y presionar Enter.
Escribir el número de la opción deseada. La opción 5 cierra el programa.
