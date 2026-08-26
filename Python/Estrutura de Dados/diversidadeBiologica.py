#Uma equipe de cientistas de dados está estudando a diversidade biológica em uma floresta. A equipe fez a coleta de informações sobre o número de espécies de plantas e animais em cada área dessa floresta e armazenou essas informações em um dicionário. Nele, a chave descreve a área dos dados e os valores nas listas correspondem às espécies de plantas e animais nas áreas, respectivamente.

#{'Área Norte': [2819, 7236],
# 'Área Leste': [1440, 9492],
# 'Área Sul': [5969, 7496],
# 'Área Oeste': [14446, 49688],
# 'Área Centro': [22558, 45148]}

#Escreva um código para calcular a média de espécies por área e identificar a área com a maior diversidade biológica.

print()
print('Análise de Diversidade Biológica')
print()

dadosFlorestais = {'Área Norte': [2819, 7236],
                    'Área Leste': [1440, 9492],
                    'Área Sul': [5969, 7496],
                    'Área Oeste': [14446, 49688],
                    'Área Centro': [22558, 45148]}
                    
areas = list(dadosFlorestais.keys())
floraEfauna = list(dadosFlorestais.values())

print('Há em média:')
#calcula média 
maiorDiversidade = 0
for cont in range(len(dadosFlorestais)):
    aux = sum(floraEfauna[cont])
    mediaArea = aux / 2.0
    if mediaArea > maiorDiversidade:
        endMaiorDiversidade = cont
        maiorDiversidade = mediaArea
    print(f' {mediaArea:.2f} espécies na {areas[cont]}')
    
print()
print(f'Área com maior diversidade: {areas[endMaiorDiversidade]} com aproximadamente {maiorDiversidade} espécies.')
print()
