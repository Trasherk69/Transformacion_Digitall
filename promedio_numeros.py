def calcular_promedio(numeros):
    """
    Calcula el promedio aritmético de una lista de números.

    Parámetros:
        numeros (list of int/float): Lista con los valores numéricos a promediar.

    Retorna:
        float: El promedio de los números ingresados. Devuelve 0.0 si la lista está vacía.
    """
    if not numeros:
        return 0.0
    
    return sum(numeros) / len(numeros)

notas = [8.5, 9.0, 7.5, 10.0]
resultado = calcular_promedio(notas)
print(f"El promedio es: {resultado}")
