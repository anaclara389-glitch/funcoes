#O Formatador de Tempo
def converter_tempo(minutos):
    horas = (minutos // 60) #duas barras (//) dá o resultado da divisão cheio (sem vírgulas)
    tempo_restante = minutos % 60 # Pega o resto da divisão (Minutos que sobraram)
    print(f"{horas}H e {tempo_restante}min")
converter_tempo(int(input("Que horas são: ")))
