print()

print("Identifica Triângulo")
print()

print("Escreva os lados de um triãngulo:")
print()

ladoA = float(input("lado A: "))

ladoB = float(input("lado B: "))

ladoC = float(input("Lado C: "))
print()

#Verifica triângulo

if ladoA + ladoB > ladoC and ladoA + ladoC > ladoB and ladoB + ladoC > ladoA:
    ehTriangulo = True
else:
    ehTriangulo = False
    
    
if ehTriangulo:
    
    if ladoA == ladoB and ladoB == ladoC:
        print("É Equilátero.")
    elif ladoA != ladoB and ladoB != ladoC and ladoA != ladoC:
        print("É Escaleno.")
    else:
        print("É Isósceles.")
else:
    print("Não é triângulo")
    
print()
