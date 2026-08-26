# Para diversificar e atrair novos(as) clientes, uma lanchonete criou um item 
# misterioso em seu cardápio chamado "salada de frutas surpresa". Neste item, 
# são escolhidas aleatoriamente 3 frutas de uma lista de 12 para compor a salada 
# de frutas da pessoa cliente. Crie o código que faça essa seleção aleatória de 
# acordo com a lista.

from random import sample
print()
print(' Salada De Frutas Randomica ')
print()
frutas = ["maçã", "banana", "uva", "pêra", 

          "manga", "coco", "melancia", "mamão",

          "laranja", "abacaxi", "kiwi", "ameixa"]

salada = sample(frutas, 3)

print(f'Sua salada de frutas terá: {salada[0]}, {salada[1]} e {salada[2]}!')
print()