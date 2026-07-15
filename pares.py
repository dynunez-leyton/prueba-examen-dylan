def validar_lista_numeros(entrada):
    numeros = entrada.split()
    return numeros

texto = input("Ingresa una lista de numeros enteros separados por espacios: ")
lista = validar_lista_numeros(texto)
print(lista)
