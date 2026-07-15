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

pares = []
impares = []

for numero in lista:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print(f"Numeros pares: {pares}")
print(f"Numeros impares: {impares}")
