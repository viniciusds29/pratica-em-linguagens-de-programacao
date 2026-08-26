#Vamos entender a distribuição de idades de pensionistas de uma empresa de previdência. Escreva um programa que leia as idades de uma quantidade não informada de clientes e mostre a distribuição em intervalos de [0-25], [26-50], [51-75] e [76-100]. Encerre a entrada de dados com um número negativo.

print()
print("Faixa Etária dos Pensionistas [0 - 100]")
print()
print("(Critério de parada: número negativo)")
print()

faixa1, faixa2, faixa3, faixa4 = 0, 0, 0, 0
num = 0

while num >= 0:
    num = int(input("Insira a idade de um pensionista: "))
    if 0 <= num <= 25:
        faixa1 += 1
    elif 26 <= num <= 50:
        faixa2 += 1
    elif 51 <= num <= 75:
        faixa3 += 1
    elif 76 <= num <= 100:
        faixa4 += 1
    elif num > 100:
        print()
        print("Idade Inválida.")
    
    print()
    
print("Pensionistas na faixa [0 - 25]:", faixa1)
print("Pensionistas na faixa [26 - 50]:", faixa2)
print("Pensionistas na faixa [51 - 75]:", faixa3)
print("Pensionistas na faixa [76 - 100]:", faixa4)
print()
