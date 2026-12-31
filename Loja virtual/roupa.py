from produto import Produto

class Roupa(Produto):
    def __init__(self, nome, preco, quantidade, tamanho):
        super().__init__(nome,preco, quantidade)
        self.tamanho = tamanho

class Camiseta(Roupa):
    def calcular_preco_final(self):
        return self.preco * 0.90
    
class Calca(Roupa):
    def calcular_preco_final(self):
        return self.preco * 0.95

class Vestido(Roupa):
    def calcular_preco_final(self):
        return self.preco 