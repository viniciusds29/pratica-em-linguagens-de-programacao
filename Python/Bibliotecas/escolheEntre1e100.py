#Crie um programa que sorteia, aleatoriamente, um número inteiro positivo menor que 100.
from random import choice as rs
print("Com lista:")

lista = []
for cont in range(0,100):
    lista.append(cont)

print(lista)
aleatorio = rs(lista)
print(aleatorio)

from random import randrange as kkkk
print("Com randrange():")
aleatorio = kkkk(0,100)
print(aleatorio)