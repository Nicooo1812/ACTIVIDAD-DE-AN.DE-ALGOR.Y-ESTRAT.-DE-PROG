def suma_recursiva(valor, lista, indice=0):
    if indice == len(lista):
        return 0
    if lista[indice] >= valor:
        return lista[indice] + suma_recursiva(valor, lista, indice + 1)
    else:
        return suma_recursiva(valor, lista, indice + 1)

numeros = [2, 6, 19, 4, 20, 11, 15]
valor = int(input("Ingrese un valor: "))
resultado = suma_recursiva(valor, numeros)
print("La suma de los valores iguales o mayores es:", resultado)