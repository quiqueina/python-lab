# Generadores y Decoradores

#Import libraries

import time
from functools import wraps


#Apartado A: implementa un generador que reciba un iterable de números y vaya devolviendo únicamente los positivos al cuadrado.

values = [-3, 2, 0, 5, -1, 7]

def positive_squares(numbers):
    for num in numbers:
        if num > 0:
            yield num ** 2


#Apartado B: implementa un decorador llamado measure_time que mida el tiempo de ejecución de una función mediante time.perf_counter().

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} tardó {end - start:.6f} segundos")
        return result
    return wrapper


@measure_time
def example(n):
    return sum(range(n))


print(example(1_000_000))


#Apartado C: explica brevemente qué ventaja tiene utilizar un generador frente a devolver una lista y en qué situación sería interesante utilizar ese decorador.

'''
Ventaja del generador frente a una lista: el generador produce los valores bajo demanda, uno a uno, sin almacenar todos en memoria. Con una lista de millones de elementos, la lista ocuparía memoria proporcional al tamaño total, mientras que el generador usa una cantidad casi constante. Además puede trabajar con flujos muy grandes o infinitos (por ejemplo, leer un archivo línea a línea) y permite empezar a procesar el primer resultado sin esperar a calcular todos.

Cuándo usar measure_time: cuando quieres comparar el rendimiento de varias implementaciones de una misma función, localizar cuellos de botella en un programa o vigilar que ciertas operaciones (consultas a base de datos, llamadas a una API, procesamiento de archivos) no superen un tiempo aceptable. Al ser un decorador, se añade o quita con una sola línea sin modificar el código de la función.
'''