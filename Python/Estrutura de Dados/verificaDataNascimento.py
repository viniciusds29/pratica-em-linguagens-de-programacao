#Escreva um programa que peça uma data informando o dia, mês e ano e determine se ela é válida para uma análise.

print()
print("Verifica Validade de Data")
print()

data = str(input("Insira uma data do tipo 'XX/YY/ZZZZ': "))

dataLista = data.split("/")
dia = int(dataLista[0])
mes = int(dataLista[1])
ano = int(dataLista[2])

dataValida = True

#Verifica Ano
if ano < 1920 or ano > 2026:
    dataValida = False
    
#Verifica Mês
if mes < 1 or mes > 12:
    dataValida = False
    
#Veridica  Dia
if dataValida:
    if mes in (1, 3, 5, 7, 8, 10, 12):
        if dia > 31 or dia < 1:
            dataValida = False
    elif mes in (4, 6, 9, 11):
        if dia > 30 or dia < 1:
            dataValida = False
    elif mes == 2:
        #Verifica Ano Bissexto
        if ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0):
            if dia > 29 or dia < 1:
                dataValida = False
        else:
            if dia > 28 or dia < 1:
                dataValida = False

if dataValida:
    print("Data válida.")
else:
    print("Data inválida. Tente novamente.")

            
