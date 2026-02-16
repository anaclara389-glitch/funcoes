#soma de pares 
def soma_pares(lista):
    soma = 0
    for numero in lista:
        if numero % 2 != 0:
            continue
        soma += numero
    return soma
print(soma_pares([635, 27, 22, 33, 857, 290, 2]))


    