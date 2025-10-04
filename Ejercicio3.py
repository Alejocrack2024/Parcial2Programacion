def cuenta_pares(lista):
    contador = 0
    for elemento in lista:
        if elemento % 2 == 0:
            contador += 1
    return contador
lista = [1, 2, 3, 4, 5, 6]
print(cuenta_pares(lista))