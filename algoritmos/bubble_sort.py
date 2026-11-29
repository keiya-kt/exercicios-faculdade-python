def bubble_sort(numeros):
    numero = len(numeros)
    for i in range(numero):
        for j in range(0, numero - i - 1):
            if numeros[j] > numeros[j + 1]:
                numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]
    return numeros
