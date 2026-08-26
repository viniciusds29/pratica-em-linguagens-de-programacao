#Para tratar uma quantidade de 15 dados de avaliações de pessoas usuárias de um serviço da empresa, precisamos verificar se as notas são válidas. Então, escreva um programa que vai receber a nota de 0 a 5 de todos os dados e verificar se é um valor válido. Caso seja inserido uma nota acima de 5 ou abaixo de 0, repita até que a pessoa usuária insira um valor válido.

print("Avalia dados de serviço. ( 0 - 5 )")
print()

qntdDados = 1
while qntdDados != 16:

    dado = int(input(f"Avalie a qualidade do serviço {qntdDados}: "))
    
    if dado < 0 or dado > 5:
        print("Insira uma nota válida")
    else: 
        qntdDados +=1
        
    print()

("Verificação Concluída.")
