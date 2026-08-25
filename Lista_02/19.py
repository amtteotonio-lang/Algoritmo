<<<<<<< HEAD
produtos = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"]
quantidades = [12, 25, 4, 3, 8]

busca_prod = input("Informe o produto para consultar/alterar: ")
encontrado = False

for i in range(len(produtos)):
    if produtos[i].lower() == busca_prod.lower():
        encontrado = True
        print(f"Estoque atual de {produtos[i]}: {quantidades[i]}")
        nova_qtd = int(input("Informe a nova quantidade: "))
        quantidades[i] = nova_qtd
        print("Quantidade atualizada!")
        break

if not encontrado:
    print("Produto não localizado no cadastro.")

print("\n--- Produtos com estoque baixo (< 5) ---")
for i in range(len(produtos)):
    if quantidades[i] < 5:
        print(f"{produtos[i]}: {quantidades[i]} unidade(s)")

maior_qtd = quantidades[0]
prod_maior = produtos[0]

for i in range(len(produtos)):
    if quantidades[i] > maior_qtd:
        maior_qtd = quantidades[i]
        prod_maior = produtos[i]
=======
produtos = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"]
quantidades = [12, 25, 4, 3, 8]

busca_prod = input("Informe o produto para consultar/alterar: ")
encontrado = False

for i in range(len(produtos)):
    if produtos[i].lower() == busca_prod.lower():
        encontrado = True
        print(f"Estoque atual de {produtos[i]}: {quantidades[i]}")
        nova_qtd = int(input("Informe a nova quantidade: "))
        quantidades[i] = nova_qtd
        print("Quantidade atualizada!")
        break

if not encontrado:
    print("Produto não localizado no cadastro.")

print("\n--- Produtos com estoque baixo (< 5) ---")
for i in range(len(produtos)):
    if quantidades[i] < 5:
        print(f"{produtos[i]}: {quantidades[i]} unidade(s)")

maior_qtd = quantidades[0]
prod_maior = produtos[0]

for i in range(len(produtos)):
    if quantidades[i] > maior_qtd:
        maior_qtd = quantidades[i]
        prod_maior = produtos[i]
>>>>>>> 73f6b44966e78aba9307ef2e1d441aafce00eb4e
print(f"\nProduto com maior estoque: {prod_maior} ({maior_qtd} unidades)")