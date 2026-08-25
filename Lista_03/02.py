import buscas

lista = ["Alexsander", "Pedro", "Miguel", "Lucas", "Arthur", "Mateus", "Leonardo", "Gabriel", "Isadora", "Beatriz", "Camila", "Julia", "Mariana", "Larissa", "Rafaela"]
chave = input("Digite um nome para buscar na lista: ")
resultado = buscas.busca_sequencial(lista, chave)

if resultado != -1:
    print(f"O nome {chave} está no índice {resultado}")
else:
    print(f"O nome {chave} não está na lista")
