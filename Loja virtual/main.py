from roupa import Camiseta, Calca, Vestido
from carrinho import Carrinho

camiseta = Camiseta ("Camiseta básica", 49.90, 20,"M")
calca = Calca ("Calça Jeans",100,15,"40")
vestido = Vestido("Vestido Floral",120,8,"M")

carrinho = Carrinho()

carrinho.adicionar_produto(camiseta)
carrinho.adicionar_produto(calca)
carrinho.adicionar_produto(vestido)

print("Nome:",camiseta.nome)
print("Preço:",camiseta.preco)
print("Quantidade:",camiseta.quantidade)
print("Tamanho:",camiseta.tamanho)

print("Camiseta: ", camiseta.calcular_preco_final()) 
print("Calça: ", calca.calcular_preco_final())

print("Produtos no carrinho: ")

for produto in carrinho.produtos:
    print(produto.nome)

print("Total da compra: ",carrinho.calcular_total())
print("Total com desconto: ", round(carrinho.calcular_total_com_desconto(), 2))

carrinho.remover_produto(calca)