class Produto:
    def __init__(self, nome, preço,estoque):
       self.__nome = ""
       self.__preço = 0.0
       self.__estoque = 0
       self.set_nome(nome)
       self.set_preço(preço)
       self.set_estoque(estoque)

    def get_nome(self):return self.__nome
    def get_preço(self):return self.__preço
    def get_estoque(self):return self.__estoque

    def set_nome(self,nome):
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome 
        else:
            print("Nome fora do escopo, operação inválida")

    def set_preço(self, valor):
        if valor >= 0:
            self.__preço = valor
        else:
            print("Preço inválido, operação inválida")

    def set_estoque(self, quantidade):
        if quantidade >= 0:
            self.__estoque = quantidade
        else:
            print("estoque nao pode ser negativo, operação inválida")

    def exibir(self):
        print(f"Produto: {self.get_nome()}")
        print(f"Preço: R$ {self.get_preço():.2f}")
        print(f"Estoque: {self.get_estoque()} unidades")



p = Produto("celular", 1500.00, 10)
p.exibir()

from datetime import date 
class ProdutoPerecivel:
    def __init__(self,  nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade

    def get_data_validade(self):
            return self.__validade

    def set_data_validade(self,data_validade):
            if isinstance(data_validade, date):
                self._validade = data_validade
            else:
                print("Data_validade deve ser um objeto date(aaa,mm,dd)")
        
    def esta_vencido(self):
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"Data de validade: {self.get_data_validade()}")
        status = "Vencido" if self.esta_vencido() else "Válido"
        print(f"Status: {status}")

pp1 = ProdutoPerecivel("Macarrão", 5.00, 20, date(2024, 6, 30))
pp1.exibir()
