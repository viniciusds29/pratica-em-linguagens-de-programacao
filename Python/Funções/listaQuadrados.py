#Crie uma lista dos quadrados dos números da seguinte 
# lista [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]. Lembre-se de utilizar as funções lambda e 
# map() para calcular o quadrado de cada elemento da lista.

print()
print('Lista Quadrados')
print()

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

quadrados = list(map(lambda x: x * x, lista))

print('Lista:', lista)
print('Quadrados:', quadrados)
print()