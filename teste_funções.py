#conversor de temperatura
#fah = []
def converter_temperatura(lista):
    fah = []
    for item in lista:
        conversao = item * 1.8 + 32
        fah.append(conversao)
    return fah
print(converter_temperatura([12, 45, 31, 3]))
       
        