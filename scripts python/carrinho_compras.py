class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class CarrinhoDeCompras:
    def __init__(self):
        self.produtos = []

    def adicionarProduto(self, produto):
        self.produtos.append(produto)
        print(f"{produto.nome} adicionado ao carrinho.")

    def removerProduto(self, produto):
        if produto in self.produtos:
            self.produtos.remove(produto)
            print(f"{produto.nome} removido do carrinho.")
        else:
            print("Produto não encontrado!")

    def mostrarCarrinho(self):
        print("\n--- CARRINHO DE COMPRAS ---")
        for produto in self.produtos:
            print(f"{produto.nome}: R${produto.preco}")

    def obterTotal(self):
        return sum(
            produto.preco for produto in self.produtos
        )

# Criando os produtos
notebook = Produto("Notebook", 1000)
mouse = Produto("Mouse", 250)
teclado = Produto("Teclado", 200)

# Criando o carrinho e adicionando os itens
carrinho = CarrinhoDeCompras()
carrinho.adicionarProduto(notebook)
carrinho.adicionarProduto(mouse)
carrinho.adicionarProduto(teclado)

# Exibindo o carrinho e o valor total
carrinho.mostrarCarrinho()
print(f"Total: R${carrinho.obterTotal()}\n")

# Removendo um item e exibindo novamente
carrinho.removerProduto(mouse)
carrinho.mostrarCarrinho()
print(f"Novo total: R${carrinho.obterTotal()}")
