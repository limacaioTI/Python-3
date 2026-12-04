infos = dict()
resultado = []


for aluno in range(0,1):
    infos["nome"] = input("Informe o nome do aluno: ")
    infos["nota"] = float(input("Informe a nota do aluno: "))

    if infos["nota"] < 6.0:
        infos["situacao"] = "Reprovado"
    else:
        infos["situacao"] = "Aprovado"
    resultado.append(infos.copy())

print(resultado)

for aluno in resultado:
    for value_ in aluno.values():
        print(value_, end=" ")
        print()