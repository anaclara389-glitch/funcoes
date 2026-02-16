#detector de números pares
resposta = input("começar? (s/n):")
def e_par(numero):
    if numero % 2 == 0:
        print(f"O número {numero} é par!")
    else:
        print(f"O número {numero} é ímpar!")
while resposta == "s":
    e_par(int(input("Digite um número inteiro:")))
    resposta = input("Deseja continuar? (s/n):")
