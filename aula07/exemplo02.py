lista_produtos = ['notebook','mouse','teclado','monitor']
print(f"Lista Inicial: {lista_produtos}")

# Alterando primeiro elemento
lista_produtos[0] = 'PC Desktop'

# Adicionando elemento novo
lista_produtos.append('Webcam')

# Adicionando em uma posição 
lista_produtos.insert(2,'HeadSet')

# Removendo um elemento pelo indice(posição)
lista_produtos.pop(1)

# Remover um elemento pelo valor string ou int
lista_produtos.remove('teclado')

# lista_produtos.clear()   #Apagar o conteudo da lista

# del lista_produtos   # Apaga a lista da memoria 

print(lista_produtos)

