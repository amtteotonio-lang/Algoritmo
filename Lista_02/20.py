<<<<<<< HEAD
vendas = [1250, 980, 1430, 2100, 1750, 890, 1620]

total_vendas = 0
for v in vendas:
    total_vendas += v

media_diaria = total_vendas / len(vendas)

maior_venda = vendas[0]
menor_venda = vendas[0]

for v in vendas:
    if v > maior_venda:
        maior_venda = v
    if v < menor_venda:
        menor_venda = v

dias_acima = 0
for v in vendas:
    if v > media_diaria:
        dias_acima += 1

percentual_acima = (dias_acima / len(vendas)) * 100

print(f"Total vendido: R$ {total_vendas:.2f}")
print(f"Média diária: R$ {media_diaria:.2f}")
print(f"Maior venda: R$ {maior_venda:.2f}")
print(f"Menor venda: R$ {menor_venda:.2f}")
print(f"Quantidade de dias acima da média: {dias_acima}")
=======
vendas = [1250, 980, 1430, 2100, 1750, 890, 1620]

total_vendas = 0
for v in vendas:
    total_vendas += v

media_diaria = total_vendas / len(vendas)

maior_venda = vendas[0]
menor_venda = vendas[0]

for v in vendas:
    if v > maior_venda:
        maior_venda = v
    if v < menor_venda:
        menor_venda = v

dias_acima = 0
for v in vendas:
    if v > media_diaria:
        dias_acima += 1

percentual_acima = (dias_acima / len(vendas)) * 100

print(f"Total vendido: R$ {total_vendas:.2f}")
print(f"Média diária: R$ {media_diaria:.2f}")
print(f"Maior venda: R$ {maior_venda:.2f}")
print(f"Menor venda: R$ {menor_venda:.2f}")
print(f"Quantidade de dias acima da média: {dias_acima}")
>>>>>>> 73f6b44966e78aba9307ef2e1d441aafce00eb4e
print(f"Percentual de dias acima da média: {percentual_acima:.2f}%")