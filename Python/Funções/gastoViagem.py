#Você recebeu o desafio de criar um código que calcula os gastos de uma viagem para 
#um das quatro cidades partindo de Recife, sendo elas: Salvador, Fortaleza, Natal e 
#Aracaju.

#O custo da diária do hotel é de 150 reais em todas elas e o consumo de gasolina na 
#viagem de carro é de 14 km/l, sendo que o valor da gasolina é de 5 reais o litro. 
#O gastos com passeios e alimentação a se fazer em cada uma delas por dia seria de 
# [200, 400, 250, 300], respectivamente.

#Sabendo que as distâncias entre Recife e cada uma das cidades é de aproximadamente 
#[850, 800, 300, 550] km, crie três funções nas quais: a 1ª função calcule os gastos 
#com hotel (gasto_hotel), a 2ª calcule os gastos com a gasolina (gasto_gasolina) e a 
#3ª os gastos com passeio e alimentação (gasto_passeio). 

def gastoPasseioEComida(cidade, dias):

    if cidade == 1:
        gasto = 200
    elif cidade == 2:
        gasto = 400
    elif cidade == 3:
        gasto = 250
    else:
        gasto = 300

    humanidades = gasto * dias

    return humanidades


def cidade():
    print('Escolha do destino')
    print('1 - Salvador')
    print('2 - Fortaleza')
    print('3 - Natal')
    print('4 - Aracaju')
    print()
    
    entradaInvalida = True
    while entradaInvalida:
        escolha = int(input('R - '))
        if escolha in [1, 2, 3, 4]:
            entradaInvalida = False
        else:
            print('Insira uma entrada válida')

    return escolha

def gasolina(escolha):

    if escolha == 1:
        distancia = 850
    elif escolha == 2:
        distancia = 800
    elif escolha == 3:
        distancia = 300
    else:
        distancia = 550

    gastoGasolina = (distancia / 14) * 5
    gastoGasolina = round(gastoGasolina, 2)

    return gastoGasolina
    
def diaria():
    diarias = int(input('Diárias no hotel: '))
    valorHotel = 150 * diarias

    return valorHotel, diarias

print()
print('Calcula Gastos de Viagem')
print()

print('Custo da diária do hotel: R$150,00.')
print('Consumo de gasolina na viagem de carro: 14 Km/L.')
print('Valor Gasolina: R$5,00 por litro.')
print()

destino = cidade()
print()
gastoGasolina = gasolina(destino)
print()
gastoHotel, dias = diaria()
print()
humanidades = gastoPasseioEComida(destino, dias)
print()

print(f'Gasto com Hotel: R${gastoHotel}; gasto com gasolina: R${gastoGasolina}; gastos com passeios e comida: R${humanidades}')