#Como cientista de dados em um time de futebol, você precisa implementar novas 
# formas de coleta de dados sobre o desempenho de jogadores e do time como um todo. 
# Sua primeira ação é criar uma forma de calcular a pontuação do time no campeonato 
# nacional a partir dos dados de gols marcados e sofridos em cada jogo.
#gols_marcados = [2, 1, 3, 1, 0]
#gols_sofridos = [1, 2, 2, 1, 3]

def imprimeResultados(golsSofridos, golsMarcados):
    print('Resultados das partidas (time x adversário) :')
    print()
    for cont in range(len(golsMarcados)):
        print(f'Partida {cont + 1}: {golsMarcados[cont]} x {golsSofridos[cont]}')
    print()

def calculaAproveitamento(pontos, partidas):

    aproveitamento = (pontos / (partidas * 3)) * 100
    aproveitamento = round(aproveitamento, 2)

    return aproveitamento
 
def calculaPontos(golsMarcados, golsSofridos):
    acumPontos = 0
    for cont in range(0, len(golsMarcados)):
        if golsMarcados[cont] > golsSofridos[cont]:
            acumPontos += 3
        if golsMarcados[cont] == golsSofridos[cont]:
            acumPontos += 1

    return acumPontos

print()
print('Calcula Pontuação do Time')
print()

golsMarcados = [2, 1, 3, 1, 0]
golsSofridos = [1, 2, 2, 1, 3]

imprimeResultados(golsSofridos, golsMarcados)

pontos = calculaPontos(golsMarcados, golsSofridos)
aproveitamento = calculaAproveitamento(pontos, len(golsMarcados))

print(f'A pontuação do time foi de {pontos} e seu aproveitamento foi de {aproveitamento}%')
print()