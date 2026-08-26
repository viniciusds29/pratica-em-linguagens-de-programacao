#Crie a função que leia a lista abaixo e retorne uma nova lista com os múltiplos de 3:

def verificaMultiplo(lista):
    multiplos = []
    for cont in range(0, len(lista)):
        if lista[cont] % 3 == 0:
            multiplos.append(lista[cont])

    return multiplos

print()
print('Retorna Múltiplo de 3')
print()

lista = [97, 80, 94, 88, 80, 1, 16, 53, 62, 32, 24, 99]
print('Lista =',lista)

multiplos = verificaMultiplo(lista)
print('Múltiplos:', multiplos)