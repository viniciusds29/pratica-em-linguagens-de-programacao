#Em uma eleição para gerência em uma empresa com 20 pessoas colaboradoras, existem quatro candidatos(as). Escreva um programa que calcule o(a) vencedor(a) da eleição. A votação ocorreu da seguinte maneira:
#Cada colaborador(a) votou em uma das quatro pessoas candidatas (que representamos pelos números 1, 2, 3 e 4).
#Também foram contabilizados os votos nulos (representados pelo número 5) e os votos em branco (representados pelo número 6).
#Ao final da votação, o programa deve exibir o número total de votos para cada candidato(a), os nulos e os votos em branco. Além disso, deve calcular e exibir a porcentagem de votos nulos em relação ao total de votos e a porcentagem de votos em branco em relação ao total de votos.


#Início

#Introdução
print()
print("Eleição Empresarial.")
print()
print("Candidatos:")
print("1 - Mayara")
print("2 - Isabelly")
print("3 - Fernanda")
print("4 - Lucas")
print("5 - Nulo")
print("6 - Em Branco")
print()

#sistema de votações
cand1, cand2, cand3, cand4, nulo, emBranco = 0, 0, 0, 0, 0, 0
cont = 0
while cont < 20:
    voto = int(input("Escolha um candidato: "))
    if voto == 1:
        cand1 += 1
        cont += 1
    elif voto == 2:
        cand2 += 1
        cont += 1
    elif voto == 3:
        cand3 += 1
        cont += 1
    elif voto == 4:
        cand4 += 1
        cont += 1
    elif voto == 5:
        nulo += 1
        cont += 1
    elif voto == 6:
        emBranco += 1
        cont += 1
    else:
        print("Voto inválido")
        
    print()
    
#calcula porcentagens
porcCand1 = cand1 * (100/20)
porcCand2 = cand2 * (100/20)
porcCand3 = cand3 * (100/20)
porcCand4 = cand4 * (100/20)
porcNulos = nulo * (100/20)
porcEmBranco = emBranco * (100/20)

#Imprime resultado geral
print("Resultado das eleições:")
print()
print(f"Mayara - {cand1} votos - {porcCand1:.2f} %")
print(f"Isabelly - {cand2} votos - {porcCand2:.2f} %")
print(f"Fernanda - {cand3} votos - {porcCand3:.2f} %")
print(f"Lucas - {cand4} votos - {porcCand4:.2f} %")
print(f"Nulo -{nulo} votos - {porcNulos:.2f} %")
print(f"Em branco - {emBranco} votos - {porcEmBranco:.2f} %")
print()

#Encontra candidato com maior voto
maior = cand1
if cand2 > maior:
    maior = cand2
if cand3 > maior:
    maior = cand3
if cand4 > maior:
    maior = cand4

#Verifica empate
vencedores = 0
if cand1 == maior:
    vencedores += 1
if cand2 == maior:
    vencedores += 1
if cand3 == maior:
    vencedores += 1
if cand4 == maior:
    vencedores += 1

#Resultado final
if vencedores == 1:
    if cand1 == maior:
        print("Vencedor: Mayara!")
    elif cand2 == maior:
        print("Vencedor: Isabelly!")
    elif cand3 == maior:
        print("Vencedor: Fernanda!")
    else:
        print("Vencedor: Lucas!")
else:
    print("Empate!")
    print()
    print("Vencedores:")
    nomes = ""
    
    if cand1 == maior:
        nomes += "Mayara "
    if cand2 == maior:
        nomes += "Isabelly "
    if cand3 == maior:
        nomes += "Fernanda "
    if cand4 == maior:
        nomes += "Lucas "  
        
    print(nomes)
    
print()

#fim
