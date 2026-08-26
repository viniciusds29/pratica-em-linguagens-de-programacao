#Você recebeu um desafio de calcular a raiz quadrada de uma lista de números, 
#identificando quais resultaram em um número inteiro.

from math import sqrt as raiz
numeros = [2, 8, 15, 23, 91, 112, 256]
print('lista:', numeros)

saidasNum = []
raizesNum = []
for cont in range(0, len(numeros)):
    if raiz(numeros[cont]) // 1 == raiz(numeros[cont]) :
        saidasNum.append(numeros[cont])
        raizesNum.append(raiz(numeros[cont]))

if len(saidasNum) != 0:
    for cont in range(0, len(saidasNum)):
        print(f'O número {saidasNum[cont]} possui raiz inteira: {int(raizesNum[cont])}')
else:
    print('Nenhum número da lista possui raiz inteira')