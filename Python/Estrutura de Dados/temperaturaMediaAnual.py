# Um instituto de meteorologia deseja fazer um estudo de temperatura média de cada mês do ano. Para isso, você precisa fazer um código que colete e armazene essas temperaturas médias em uma lista. Depois, calcule a média anual das temperaturas e mostre todas as temperaturas acima da média anual e em que mês elas ocorreram, mostrando os meses por extenso (Janeiro, Fevereiro, etc.).

print()
print("Calcula Média Anual de temperaturasEntrada")
print()

print("Insira as temperaturasEntrada Mensais")
print()

dadosEntrada  ={'mesesEntrada': 
            ['Janeiro', 'Fevereiro', 'Março', 'Abril', 
            'Maio', 'Junho', 'Julho', 'Agosto', 
            'Setembro', 'Outubro', 'Novembro', 'Dezembro'],
        'temperaturasEntrada' : []}

#Lê temperaturasEntrada mensais
for cont in range(len(dadosEntrada['mesesEntrada'])):
    temperatura = float(input(f'Temperatura de {dadosEntrada["mesesEntrada"][cont]}: '))
    dadosEntrada['temperaturasEntrada'].append(temperatura)
print()

#Calcula Média Anual
mediaAnual = sum(dadosEntrada['temperaturasEntrada']) / len(dadosEntrada['temperaturasEntrada'])
print('Média anual:', mediaAnual)
print()

#Cria Dicionario com informações de saída
dadosSaida = {'mesesSaida' : [], 'temperaturasSaida' : []}
for cont in range(len(dadosEntrada['temperaturasEntrada'])):
    if mediaAnual < dadosEntrada['temperaturasEntrada'][cont]:
        dadosSaida['mesesSaida'].append(dadosEntrada['mesesEntrada'][cont])
        dadosSaida['temperaturasSaida'].append(dadosEntrada['temperaturasEntrada'][cont])

#Imprime Saída
print('Meses acima da média:')
for cont in range(len(dadosSaida['mesesSaida'])):
    print(f'{dadosSaida["mesesSaida"][cont]} : {dadosSaida["temperaturasSaida"][cont]}')
print()
