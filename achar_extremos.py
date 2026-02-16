#Achar extremos
def achar_extremos(lista):
    maior = lista[0]
    menor = lista[0]
    for numero in lista:
        if numero > maior:
            maior = numero
            
        if numero < menor:
            menor = numero
    return maior, menor
print(achar_extremos([23, 45, 78, 63, 21]))