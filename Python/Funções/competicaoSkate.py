#Você foi contratado(a) como cientista de dados de uma associação de skate. 
# Para analisar as notas recebidas de skatistas em algumas competições ao longo do ano, 
# você precisa criar um código que calcula a pontuação dos(as) atletas. Para isso, o seu 
# código deve receber 5 notas digitadas pelas pessoas juradas.

#Para calcular a pontuação de um(a) skatista, você precisa eliminar a maior e a menor 
# pontuação dentre as 5 notas e tirar a média das 3 notas que sobraram. Retorne a 
# média para apresentar o texto:

def retiraMenor(notas):
    menor = notas[0]
    for cont in range(1, len(notas)):
        if notas[cont] < menor:
            menor = notas[cont]
    notas.remove(menor)

    return notas

def retiraMaior(notas):
    maior = notas[0]
    for cont in range(1, len(notas)):
        if notas[cont] > maior:
            maior = notas[cont]
    notas.remove(maior)

    return notas
    
def leNotas(atleta):
    notas = []
    for cont in range(1, 6):
        nota = float(input(f'Nota {cont} do atleta {atleta}: '))
        notas.append(nota)

    retiraMenor(notas)
    retiraMaior(notas)
    desempenho = round((sum(notas) / 3), 2)

    return desempenho

print()
print('Avalia Notas dos Skatistas')
print()

qtndAtletas = int(input('Quantidade de Competidores: '))
print()

atletas = []
for cont in range(1, qtndAtletas + 1): 
    desempenho = leNotas(cont)
    atletas.append(desempenho)
    print()

for cont in range(1, qtndAtletas + 1):
    print(f'Pontuação do Atleta {cont}: {atletas[cont-1]}')

vencedor = atletas[0]
endVencedor = 0
for cont in range(1, len(atletas)):
    if atletas[cont] > vencedor:
        vencedor = atletas[cont]
        endVencedor = cont

print()
print(f'Vencedor: Atleta {endVencedor + 1} com {atletas[endVencedor]} pontos!!!')
print()