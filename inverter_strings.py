#inverter strings
def inverter_strings(palavra):
    invertida = ""
    for letra in palavra:
        invertida = letra + invertida
    return invertida
print(inverter_strings(input("Digite algo que será invertido: ")))

def inversor(pala):
    resultado = pala[::-1]
    return resultado
print(inversor("Amendoin"))

'''O método de inversão por fatiamento (slicing) funciona através da sintaxe [início:fim:passo]. 
Ao utilizar [::-1], os campos de início e fim ficam vazios, indicando que o Python deve percorrer a string inteira, 
enquanto o passo -1 inverte a direção da leitura, fazendo com que o computador 
colete os caracteres do último para o primeiro. É a maneira 
mais eficiente e direta de inverter sequências no Python'''

#laço for
'''EXPLICAÇÃO DA LÓGICA DE INVERSÃO:
1. Ordem de Soma: Ao usar 'letra + invertida', cada nova letra da string original é adicionada à ESQUERDA 
(no início) da string que estamos construindo. Isso faz com que o texto seja montado de trás para frente.
   
2. Fluxo do Laço: O 'for' percorre a palavra caractere por caractere. Se somássemos 
   'invertida + letra', estaríamos apenas reconstruindo a palavra na ordem normal.

3. Indentação do Return: O 'return' deve ficar FORA do laço 'for' (alinhado à esquerda com o def). Se estiver 
dentro, a função encerra logo na primeira letra, interrompendo o processo de inversão.'''
#Diferente da matemática, neste caso a ordem dos fatores altera o produto
