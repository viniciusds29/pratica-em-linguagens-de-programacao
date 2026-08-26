print()
print("Variação Percentual da Empresa de Venda de Imóveis")
print()

ano2022 = int(input("Insira a quantidade de vendas de 2022: "))

ano2023 = int(input("Insira a quantidade de vendas de 2023: "))
print()

variacaoPercentual = ((ano2023 - ano2022) * 100) / venda2022

if variacaoPercentual > 20:
    print("Bonificação")
elif variacaoPercentual >= 2:  # >= 2 e <= 20 (pois o >20 já foi filtrado)
    print("Pequena bonificação")
elif variacaoPercentual >= -10:  # >= -10 e < 2 (pois os >2 já foram filtrados)
    print("Planejamento de incentivo")
else:  # < -10
    print("Corte de gastos")
