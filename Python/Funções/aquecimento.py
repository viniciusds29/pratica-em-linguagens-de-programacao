#Escreva um código que lê a lista abaixo e faça:
#lista = [16, 14, 63, 65, 17, 99, 70, 11, 20, 48, 79, 32, 17, 89, 12, 25, 66]
#    A leitura do tamanho da lista
#    A leitura do maior e menor valor
#    A soma dos valores da lista

lista = [16, 14, 63, 65, 17, 99, 70, 11, 20, 48, 79, 32, 17, 89, 12, 25, 66]

tam = len(lista)

maior = lista[0]
for cont in range(0, len(lista)):
    if lista[cont] >= maior:
        maior = lista[cont]

menor = lista[0]
for cont in range(0, len(lista)):
    if lista[cont] <= menor:
        menor = lista[cont]

soma = sum(lista)

print(f"A lista possui {tam} números em que o maior número é {maior} e o menor número é {menor}. A soma dos valores presentes nela é igual a {soma}")