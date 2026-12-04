from datetime import date, datetime

data_str = "15/08/1995"  # Formato brasileiro dd/mm/aaaa
nascimento = datetime.strptime(data_str, "%d/%m/%Y").date()
hoje = date.today()

idade = (
    hoje.year
    - nascimento.year
    - ((hoje.month, hoje.day) < (nascimento.month, nascimento.day))
)

print(f"Idade: {idade} anos")


pessoa = dict()
lista_pessoas = list()

for p in range(0, 2):
    pessoa["nome"] = input("Nome: ")
    pessoa["data_aniv"] = input("Data de aniversário: ")


