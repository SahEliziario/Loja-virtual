class Carrinho:
    def __init__(self):
        self.produtos = []
    def adicionar_produto(self,produto):
        self.produtos.append(produto)
        
    def calcular_total(Self):
        total = 0
        
        for produto in Self.produtos:
            total += produto.preco
        return total
    
    def calcular_total_com_desconto(self):
        total = 0 

        for produto in self.produtos:
            total += produto.calcular_preco_final()
    
        return total
    
    def remover_produto(self,produto):
        self.produtos.remove(produto)
        
    def exibir_resumo(self):
        print("\n==== RESUMO DA COMPRA ====")
        
        for produto in self.produtos:
            print("Produtos: ", produto.nome)
            print("Preço Original: R$ ", produto.preco)
            print("Preço Final: R$", produto.calcular_preco_final())
        
        print("---------------------------------------")
        
        print("Total da compra: R$", self.calcular_total_com_desconto())