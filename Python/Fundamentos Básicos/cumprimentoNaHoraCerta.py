print("A que horas do dia você estuda? rsrs")

print()
print("Se for de manhã - Digite 1")
print("Se for à tarde - Digite 2")
print("Se for à noite - Digite 3")

horario = int(input(""))
if horario == 1:
    print("Bom dia!")
elif horario == 2:
    print("Boa tarde!")
elif horario == 3:
    print("Boa noite!")
else:
    print("Entrada inválida")
