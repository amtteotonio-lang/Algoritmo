nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]
busca_nome = input("Digite o nome a ser pesquisado: ")
posicao = -1

for i in range(len(nomes)):
    if nomes[i].lower() == busca_nome.lower():
        posicao = i
        break

if posicao != -1:
    print(f"O nome '{busca_nome}' foi encontrado na posição (índice) {posicao}.")
else:
    print(f"O nome '{busca_nome}' não foi encontrado.")