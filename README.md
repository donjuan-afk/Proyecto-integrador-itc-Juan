# Proyecto-integrador-itc-Juan

Nombres: Juan Manuel Arellano Leyva, Mariana Cecilia Mateo Hernández

Descripción del proyecto:

En un negocio pequeño, llevar el inventario a mano provoca errores en las cuentas y hace difícil saber qué productos se están agotando.

Este programa en Python permite registrar productos (clave, descripción, cantidad y precio), buscarlos, registrar entradas y salidas, y generar un reporte con el importe de cada producto, los totales y avisos de existencia baja (menos de 5 unidades) o agotada. Los datos se guardan en memoria, por lo que se pierden al cerrar el programa.

Explicación de las funciones principales
pedir_numero(mensaje, tipo, minimo): pide un número al usuario y lo retorna. tipo indica si se convierte con int o con float. Si el usuario escribe letras, try … except ValueError muestra un error y vuelve a preguntar. Si el número es menor que minimo, también lo vuelve a pedir.
buscar(inventario, clave): recorre la lista con un for. Retorna el producto cuya clave coincide, o None si no existe.
calcular_total(inventario): usa un acumulador. Suma cantidad * precio de cada producto y retorna el valor total del inventario.
registrar(inventario): pide la clave (la pasa a mayúsculas) y revisa que no esté vacía ni repetida. Después pide descripción, cantidad y precio, y agrega el producto a la lista como [clave, descripción, cantidad, precio].
actualizar(inventario): busca el producto y suma unidades (entrada) o las resta (salida con número negativo). No permite sacar más de lo que hay, así que la existencia nunca queda negativa.
reporte(inventario): imprime una tabla con clave, descripción, cantidad, precio e importe de cada producto. Marca <- BAJO si quedan menos de 5 unidades y muestra el valor total.
main(): crea la lista vacía inventario y repite el menú con un while hasta que el usuario elija 5 (Salir). Con if-elif llama a la función de la opción elegida.

Declaración de uso de IA: Solo se uso IA en la solución de errores imprevistos y el descarte de librerias todo el código ha sido verificado y adaptado por mi cuenta. Adjunto los prompts
utilizados como evidencia en la carpeta /prompts.

Instrucciones para ejecutar el programa
Instalar Python 3.12 o posterior.
Guardar main.py en una carpeta nueva.
Abrir esa carpeta en VS Code con File → Open Folder.
Abrir una terminal con Terminal → New Terminal.
Escribir python main.py (o py main.py en Windows) y presionar Enter.
Escribir el número de la opción y presionar Enter:
1 Registrar un producto
2 Actualizar existencias
3 Ver el reporte
4 Buscar un producto
5 Salir

Preseentación en youtube: https://youtu.be/smwRbojWxyI
