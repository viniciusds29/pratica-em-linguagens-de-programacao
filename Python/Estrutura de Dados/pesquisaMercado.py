#Uma pesquisa de mercado foi feita para decidir qual design de marca infantil mais agrada as crianças. A pesquisa foi feita e o votos computados podem ser observados abaixo:

#Tabela de votos da marca
#Design 1 - 1334 votos
#Design 2 - 982 votos
#Design 3 - 1751 votos
#Design 4 - 210 votos
#Design 5 - 1811 votos

#Adapte os dados fornecidos para uma estrutura de dicionário. A partir dele, informe o design vencedor e a porcentagem de votos recebidos.

print()
print('Resultado da Análise de Mercado')
print()

print('Dados da Votação:')
print('Design 1 - 1334 votos')
print('Design 2 - 982 votos')
print('Design 3 - 1751 votos')
print('Design 4 - 210 votos')
print('Design 5 - 1811 votos')
print()

#transformando em dicionario
dados = {'Design 1' : 1334, 'Design 2' : 982, 'Design 3' : 1751, 'Design 4' : 210, 'Design 5' : 1811}

design = list(dados.keys())
votos = list(dados.values())
totalVotos = sum(votos)

maisVotado = votos[0]
endMaisVotado = 0

for cont in range(len(votos)):
    if votos[cont] > maisVotado:
        maisVotado = votos[cont]
        endMaisVotado = cont
        
#Calculando porcentagem do ganhador
porcentagemGanhador = (100 * maisVotado) / totalVotos
print('Total de votos:', totalVotos)
print(f'Vencedor: {design[endMaisVotado]} com {porcentagemGanhador:.2f}% dos votos!!')
print()
