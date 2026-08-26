produtos = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"]
precos = [150.00, 80.00, 1200.00, 3500.00, 200.00]
print("Produtos disponíveis:")
for i, produto in enumerate(produtos):
    print(f"{produto} - R$ {precos[i]:.2f}")

while True:
    escolha = input("Escolha um produto para consultar o preço (ou digite 'sair' para encerrar): ")
    if escolha.lower() == 'sair':
        print("Encerrando o programa.")
        break
    encontrado = False
    for i in range(len(produtos)):
        if produtos[i].lower() == escolha.lower():
            encontrado = True
            print(f"O preço do {produtos[i]} é R$ {precos[i]:.2f}")
            break
    if not encontrado:
        print(f"O produto {escolha} não está disponível no estoque.")