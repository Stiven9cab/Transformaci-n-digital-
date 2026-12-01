def calcular_promedio(numeros):
    """Calcula el promedio aritmético de una lista de números.

    Args:
        numeros (list): Lista de números para calcular su promedio.

    Returns:
        float: Promedio de los números de la lista.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")

    return sum(numeros) / len(numeros)


# Ejemplo de uso
datos = [8,   6, 10, 4]
promedio = calcular_promedio(datos)
print(f"El promedio es: {promedio}")
