def validar_lista_numeros(entrada):
    while True:
        numeros_texto = entrada.split()
        try:
            numeros = [int(n) for n in numeros_texto]
            return numeros
        except ValueError:
            print("Error: todos los valores deben ser numeros enteros.")
            entrada = input("Ingresa nuevamente la lista de numeros enteros separados por espacios: ")

texto = input("Ingresa una lista de numeros enteros separados por espacios: ")
lista = validar_lista_numeros(texto)
print(lista)
