#O setor de RH da sua empresa te pediu uma ajuda para analisar as idades de colaboradores(as) de 4 setores da empresa. Para isso, foram fornecidos os seguintes dados:

#{'Setor A': [22, 26, 30, 30, 35, 38, 40, 56, 57, 65],
# 'Setor B': [22, 24, 26, 33, 41, 49, 50, 54, 60, 64],
# 'Setor C': [23, 26, 26, 29, 34, 35, 36, 41, 52, 56],
# 'Setor D': [19, 20, 25, 27, 34, 39, 42, 44, 50, 65]}

#Sabendo que cada setor tem 10 colaboradores(as), construa um código que calcule a média de idade de cada setor, a idade média geral entre todos os setores e quantas pessoas estão acima da idade média geral.

print()
print('Analisa Idade dos Setores')
print()

dados = {'Setor A': [22, 26, 30, 30, 35, 38, 40, 56, 57, 65], 
         'Setor B': [22, 24, 26, 33, 41, 49, 50, 54, 60, 64],
         'Setor C': [23, 26, 26, 29, 34, 35, 36, 41, 52, 56],
         'Setor D': [19, 20, 25, 27, 34, 39, 42, 44, 50, 65]}
         
setores = list(dados.keys())
idades = list(dados.values())

#media setores
print('Média das idades:')
print()

acumulaMedia = 0
acimaMedia = 0
for cont in range(len(setores)):
    acimaMediaDoSetor = 0
    media = sum(idades[cont]) / 10.0
    acumulaMedia += media
    for cont2 in range(len(idades[cont])):
        if idades[cont][cont2] > media:
            acimaMediaDoSetor += 1
            acimaMedia += 1
    print(f'Setor {setores[cont]}  - {media:.1f} ')
    print(f'{acimaMediaDoSetor} Colaboradores com idade acima da média')
print()

mediaGeral = acumulaMedia / 4.0
acimaMediaGeral = 0
for cont in range(len(setores)):
    for cont2 in range(len(idades[cont])):
        if idades[cont][cont2] > mediaGeral:
            acimaMediaGeral += 1

print(f'{acimaMedia} colaboradores com idade acima da média em seus setores.')
print()
print(f'Média das idades de todos os setores: {mediaGeral:.1f}')
print(f'{acimaMediaGeral} colaboradores com idade acima da média geral de todos os setores.')
print()
