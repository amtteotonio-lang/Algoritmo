import buscas

palavras = ["pneumoultramicroscopicosilicovulcanoconiótivo", "banana", "Alfredo", "cachorro"]
maior = palavras[0]
for i in palavras:
    if i > maior:
        maior = i
print(f"A palavra de maior tamanho é: {maior}")