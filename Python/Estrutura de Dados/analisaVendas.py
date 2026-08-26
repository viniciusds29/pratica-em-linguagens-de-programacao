#Uma empresa de e-commerce está interessada em analisar as vendas dos seus produtos. Os dados das vendas foram armazenados em um dicionário:

#{'Produto A': 300, 'Produto B': 80, 'Produto C': 60,
 #'Produto D': 200, 'Produto E': 250, 'Produto F': 30}
 
 #Escreva um código que calcule o total de vendas e o produto mais vendido.
 
print()
print('Analisa Vendas de Produtos')
print()
print('Dados Recebidos:')
print("{'Produto A': 300, 'Produto B': 80, 'Produto C': 60, 'Produto D': 200, 'Produto E': 250, 'Produto F': 30}")
print()

dadosEntrada = {'Produto A': 300, 'Produto B': 80, 'Produto C': 60, 'Produto D': 200, 'Produto E': 250, 'Produto F': 30}

#Calcula Total de Vendas
numVendas = sum(dadosEntrada.values())
print(f'Número total das vendas: R${numVendas},00')

#Acha produto mais vendido
produto = list(dadosEntrada.keys())
vendas = list(dadosEntrada.values())

maisVendido = vendas[0]
enderecoMaisVendido = 0

for cont in range(len(vendas)):
    if vendas[cont] > maisVendido:
        maisVendido = vendas[cont]
        enderecoMaisVendido = cont

print(f'Produto mais vendido - {produto[enderecoMaisVendido]} com {maisVendido} vendas.')
print()
