#Um programa deve ser escrito para sortear uma pessoa seguidora de uma rede social 
# para ganhar um prêmio. A lista de participantes é numerada e devemos escolher 
# aleatoriamente um número de acordo com a quantidade de participantes. Peça à 
# pessoa usuária para fornecer o número de participantes do sorteio e devolva 
# para ela o número sorteado.

from random import randrange
print('Sorteia Ganhador!!')
print()
seguidores = int(input('Insira a quantidade de seguidores: '))
ganhador = randrange(1, seguidores + 1)
print()
print(f'O Ganhador é o seguidor de número {ganhador}!')
print()
