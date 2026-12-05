"""
utilidades.py
Clase Producto y funciones de apoyo para el sistema de inventario.
"""

# Librería estándar para revisar que un número sea finito (no "inf" ni "nan")
import math


class Producto:
    """Representa un producto del inventario."""

    def __init__(self, clave, descripcion, cantidad, precio):
        self.clave = clave
        self.descripcion = descripcion
        self.cantidad = cantidad
        self.precio = precio

    def importe(self):
        """Retorna el valor total de las existencias de este producto."""
        return self.cantidad * self.precio


def pedir_texto(mensaje):
    """Pide un texto hasta que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este dato no puede quedar vacío.")


def pedir_entero(mensaje, minimo=0):
    """Pide un número entero mayor o igual que el mínimo."""
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= minimo:
                return numero
            print(f"El número debe ser mayor o igual que {minimo}.")
        except ValueError:
            # Ocurre si se escriben letras o decimales
            print("Entrada no válida. Escribe un número entero.")


def pedir_precio(mensaje):
    """Pide un precio mayor que cero."""
    while True:
        try:
            precio = float(input(mensaje))
            if math.isfinite(precio) and precio > 0:
                return precio
            print("El precio debe ser mayor que cero.")
        except ValueError:
            print("Entrada no válida. Escribe un número, por ejemplo 12.50")


def buscar_producto(inventario, clave):
    """Búsqueda lineal: retorna el producto con esa clave, o None."""
    for producto in inventario:
        if producto.clave == clave:
            return producto
    return None


def calcular_totales(inventario):
    """Retorna la tupla (total de unidades, valor total del inventario)."""
    unidades = 0   # Acumulador de piezas
    valor = 0.0    # Acumulador de dinero
    for producto in inventario:
        unidades += producto.cantidad
        valor += producto.importe()
    return unidades, valor


def calcular_promedio(valor, unidades):
    """Retorna el valor promedio por unidad, evitando dividir entre cero."""
    try:
        return valor / unidades
    except ZeroDivisionError:
        return 0.0
