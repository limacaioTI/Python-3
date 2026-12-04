import random

jogadores = dict()
resultados = list()

for jogador in range(1, 5):
    jogadores["Nome"] = input("Nome jogador: ")
    jogadores["Dado"] = random.randrange(1, 7)
    resultados.append(jogadores.copy())

print()

print("=====Valores sorteados=====")
for key_ in resultados:
    print(f"{key_["Nome"]} tirou: {key_["Dado"]}")
print()
print("=====Ranking dos jogadores=====")      
resultados_ordenado = sorted(resultados, key=lambda x: x["Dado"], reverse=True)
for key_ in resultados_ordenado:
    print(f"{key_["Nome"]} tirou: {key_["Dado"]}")