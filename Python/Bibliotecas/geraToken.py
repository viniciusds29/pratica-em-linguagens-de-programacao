#Você recebeu uma demanda para gerar números de token para acessar o aplicativo de uma 
#empresa. O token precisa ser par e variar de 1000 até 9998. Escreva um código que 
#solicita à pessoa usuária o seu nome e exibe uma mensagem junto a esse token gerado
#aleatoriamente

from random import randrange as aleatorio
print('Acesso ao app')
print()
nome = str(input('Insira seu nome: '))

token = aleatorio(1000, 9999, 2)

print(f'Olá, {nome}, o seu token de acesso é {token}! Seja bem-vindo(a)!')
print()
