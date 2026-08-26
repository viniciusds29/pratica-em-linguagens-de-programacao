#Crie um código para imprimir a soma dos elementos de cada uma das listas contidas 
#na lista.
print()
listaDeListas = [[4,6,5,9], [1,0,7,2], [3,4,1,8]]
print('Lista de listas', listaDeListas)
print()
somaDasListasDaLista = []

for cont in range(len(listaDeListas)):
    somaDasListasDaLista.append(sum(listaDeListas[cont]))

print('Lista de Somas das Listas da Lista de Listas:', somaDasListasDaLista)
print()