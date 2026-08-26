print()
print("CalculadoUra")
print()

print("Insira Dois Números")
print()

numero1 = float(input("Primeiro número: "))

numero2 = float(input("Segundo número: "))

print()
print("Operações")
print()

print(f" '+' - {numero1} + {numero2} ")
print(f" '-' - {numero1} - {numero2} ")
print(f" '*' - {numero1} * {numero2} ")
print(f" '/' - {numero1} / {numero2} ")

print()
operacao = str(input("Escolha uma das operações: "))
print()

if operacao in ["+","-","*","/"]:

    erro = False

    if operacao == "+":
        resultado = numero1 + numero2
    elif operacao == "-":
        resultado =  numero1 - numero2
    elif operacao == "*":
        resultado = numero1 * numero2
    else:
        if numero2 == 0:
            erro = True
        else:
            resultado = numero1 / numero2
    
    if erro == False:
    
        if resultado > 0:
            sinal = "positivo"
            if int(resultado) == resultado:
                conjunto = "inteiro"
            else:
                conjunto = "real"
        elif resultado < 0:
            sinal = "negativo"
            if int(resultado) == resultado:
                conjunto = "inteiro"
            else:
                conjunto = "real"
        else:
            conjunto = "nulo"    
    
    
        if conjunto == "inteiro":
            if resultado % 2 == 0:
                paridade = "par"
            else:
                paridade = "ímpar"
            
        if conjunto == "inteiro":
            print(f"Resultado: {resultado}, {conjunto}, {sinal}, {paridade}")
        else:
            if conjunto == "nulo":
                print(f"Resultado: {resultado}, par, inteiro.")
            else:
                print(f"Resultado: {resultado}, {conjunto}, {sinal}")

    else:
        print("Erro: divisão por zero.")

else:
    print("Entrada inválida.")
