#Faça um programa para uma loja que vende grama para jardins. Essa loja trabalha 
# com jardins circulares e o preço do metro quadrado da grama é de R$ 25,00. Peça 
# à pessoa usuária o raio da área circular e devolva o valor em reais do quanto 
# precisará pagar.
import math

print('Loja de Jardins Circulares - Grama: R$25,00 / m²')
print()
raio = float(input('Insira o raio do jardim (m) : ')) 
area = math.pi * pow(raio, 2)
print()
valorTotal = 25 * area
print(f'Área do Jardim: {area:.2f} m². Valor total da compra: R${valorTotal:.2f}')