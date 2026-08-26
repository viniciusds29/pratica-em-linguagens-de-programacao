#Crie um código para gerar uma lista que armazena o terceiro elemento de cada tupla 
#contida na seguinte lista de tuplas:
def rs():
    print()

rs()
listaDeTuplas = [('Pedro', 1.74, 81), ('Júlia', 1.65, 67), ('Otávio', 1.81, 83)]
print('Lista de Tuplas:', listaDeTuplas)
rs()

terceiroElemento = [tupla[2] for tupla in listaDeTuplas ]

print('Lista dos terceiros:', terceiroElemento)
rs()