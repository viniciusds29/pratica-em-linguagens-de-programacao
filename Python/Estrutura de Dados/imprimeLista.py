#Faça um código que colete em uma lista 5 números inteiros quaisquer e imprima a lista. Exemplo: [1,4,7,2,4].

print()
print("Imprime lista")
print()

print("Insira 5 elementos:")
print()

lista = [0,0,0,0,0]
for cont in range(0, 5):
    num = (int(input(f"Insira o elemento da casa [{cont}]: ")))
    lista[cont] = num
    
print()
print("lista:", lista)
print()

#Colete novamente 5 inteiros e imprima a lista em ordem inversa à enviada.

print("Imprime lista reversa")
print()

listaReversa = [0,0,0,0,0]
for cont in range(0, 5):
    num = (int(input(f"Insira o elemento da casa [{cont}]: ")))
    listaReversa[4 - cont] = num
    
print()
print("lista reversa:", listaReversa)
print()
