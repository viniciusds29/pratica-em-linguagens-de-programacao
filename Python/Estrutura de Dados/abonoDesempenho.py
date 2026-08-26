#As pessoas colaboradoras de um setor da empresa que você trabalha vão receber um abono correspondente a 10% do salário devido ao ótimo desempenho do time. O setor financeiro solicitou sua ajuda para a verificação das consequências financeiras que esse abono irá gerar nos recursos. Assim, foi encaminhada para você uma lista com os salários que receberão o abono: [1172, 1644, 2617, 5130, 5532, 6341, 6650, 7238, 7685, 7782, 7903]. O abono de cada colaborador(a) não pode ser inferior a 200. Em código, transforme cada um dos salários em chaves de um dicionário e o abono de cada salário no elemento. Depois, informe o total de gastos com o abono, quantos(as) colaboradores(as) receberam o abono mínimo e qual o maior valor de abono fornecido.

print()
print('Análise de Consequências do Abono')
print()

print('Salários dos Colaboradores Premiados:')
print('[1172, 1644, 2617, 5130, 5532, 6341, 6650, 7238, 7685, 7782, 7903]')
print()

abono = {'salarios' : [1172, 1644, 2617, 5130, 5532, 6341, 6650, 7238, 7685, 7782, 7903],
         'abonos' : []}

#calcula Abono
aboMin = 0
for cont in range(len(abono['salarios'])):
    calculo = 0.1 * abono['salarios'][cont]
    if calculo < 200:
        abono['abonos'].append(200)
        aboMin += 1
    else:
        abono['abonos'].append(calculo)
        
#acha maior abono
aboMax = 0
for cont in range(len(abono['abonos'])):
    if abono['abonos'][cont] > aboMax:
        aboMax = abono['abonos'][cont]

total = sum(abono['abonos'])
print(f'Valor total gasto com abonos: R${total:.2f}.')
print(f'{aboMin} colaboradores receberam o abono mínimo.')
print(f'O abono máximo recebido foi de R${aboMax:.2f}.')
print()
