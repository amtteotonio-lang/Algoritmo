def maior_numero():
    a = int(input("Digite o primeiro número: "))
    b = int(input("Digite o segundo número: "))
    print(f"{a if a >= b else b} é o maior número.") 
maior_numero()