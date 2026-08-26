#1) Faça um programa que tenha a seguinte lista contendo os valores de gastos de uma empresa de papel [2172.54, 3701.35, 3518.09, 3456.61, 3249.38, 2840.82, 3891.45, 3075.26, 2317.64, 3219.08]. Com esses valores, faça um programa que calcule a média de gastos. Dica: use as funções built-in sum() e len().

print()
print("Calcula Média de Gastos")
print()

print("Papel de valores: ")
print("[2172.54, 3701.35, 3518.09, 3456.61, 3249.38, 2840.82, 3891.45, 3075.26, 2317.64, 3219.08]")
print()

papelValores = [2172.54, 3701.35, 3518.09, 3456.61, 3249.38, 2840.82, 3891.45, 3075.26, 2317.64, 3219.08]

media = sum(papelValores) / len(papelValores)

print(f"Média: {media:.2f} reais")
print()

#Com os mesmos dados da questão anterior, defina quantas compras foram realizadas acima de 3000 reais e calcule a porcentagem quanto ao total de compras.

print("Estuda Compras Acima de 3000 reais")
print()
acimaTresK = 0
acum = 0
for cont in range(0, len(papelValores)):
    if papelValores[cont] > 3000:
        acum += papelValores[cont]
        acimaTresK += 1
        
porcentagemAcum = (acimaTresK * 100) / len(papelValores)

print("Valores acima de 3000 reais:", acimaTresK)
print(f"Porcentagem dos Valores Encontrados: {porcentagemAcum:.2f} %")
print()
