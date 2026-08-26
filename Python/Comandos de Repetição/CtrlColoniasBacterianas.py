#Escreva um programa para calcular quantos dias levará para a colônia de uma bactéria A ultrapassar ou igualar a colônia de uma bactéria B, com base nas taxas de crescimento de 3% e 1,5% respectivamente. Considere que a colônia A inicia com 4 elementos e a B com 10.

print("Controle de Colônias Bacterianas")
print()

coloniaA = 4
coloniaB = 10
diasPassados = 0

while coloniaA < coloniaB:
    coloniaA += coloniaA * 0.03
    coloniaB += coloniaB * 0.015
    diasPassados += 1
    
print(f"A colônia da Bactéria A ultrapassará a colônia da Bactéria B em {diasPassados} dias.")
