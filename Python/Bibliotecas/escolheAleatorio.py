#Crie um programa que leia a seguinte lista de números e escolha um número desta aleatoriamente. 
#lista = [8, 12, 54, 23, 43, 1, 90, 87, 105, 77]

from random import choice as rs

lista = [8, 12, 54, 23, 43, 1, 90, 87, 105, 77]
num = rs(lista)
print(num)