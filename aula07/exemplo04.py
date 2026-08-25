#Uma empresa deseja analisar o desempenho de seus vendedores durante o mês.
# Desenvolva um programa que permita cadastrar as vendas de 10 vendedores
# Informando a quantidade de vendas realizadas e o valor de cada venda efetuada
# Ao final do cadastro o sistema devera calcular o total vendido e media das vendas de cada vendedor
#Em seguida o programa devera analisar os resultados para verificar se o vendedor atingiu a meta de 1000 se alcançou a menta minima de 700 ou se ficou abaixo das metas.

META = 1000
META_MINIMA = 700

media_vendas = []
total_vendas = []

for i in range(3):
    print(f"\nVENDEDOR -{i+1}-")
    qtd = int(input("Quantidade de vendas: "))

    vendas = []

    for n  in range(qtd):
        valor = float(input(f"Informe o valor da venda {n+1}: "))
        vendas.append(valor)

    total = sum(vendas)
    media = total / qtd

    total_vendas.append(total)
    media_vendas.append(media)



print("\nRESULTADOS")
for i, total in enumerate(total_vendas):
    #print(f"Posicao {i}, valor: {total}"")
    print(f"Vendedor {i+1}")
    print(f"Total das vendas {total_vendas[i]}")
    print(f"Média das vendas {media_vendas[i]}")

    if total >= META:
        print(f"{total}Meta Batida")
    elif total >= META_MINIMA:
        print(f'{total}Atingiu a Meta Minima')
    else:
        print(f"{total}Não Bateu Meta")
    

# print(f"Total: {total_vendas}")
# print(f"Média: {media_vendas}")
