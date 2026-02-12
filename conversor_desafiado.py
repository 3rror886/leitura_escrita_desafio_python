# "Isso tem um gosto meio roxo" -lulu (League of Legends)

with open("nomes_ficticios.txt", "r", encoding="utf-8") as nomes:
    nomes_ficticios = nomes.readlines()


with open("nome_tratados.txt", "w", encoding="utf-8") as saida:
    for nome in sorted(nomes_ficticios):
        saida.write(nome.lower())



