from estruturas import Lista, Fila


class Lote:
    def __init__(self, numero, fornecedor, preco_compra, preco_venda, data_compra, validade, quantidade):
        self.numero = numero
        self.fornecedor = fornecedor
        self.preco_compra = preco_compra
        self.preco_venda = preco_venda
        self.data_compra = data_compra
        self.validade = validade
        self.quantidade = quantidade


class Produto:
    def __init__(self, codigo, nome, minimo):
        self.codigo = codigo
        self.nome = nome
        self.minimo = minimo
        self.lotes = Fila()
        self.contador_lotes = 0

    def quantidade_total(self):
        total = 0
        for lote in self.lotes:
            total += lote.quantidade
        return total


class Perda:
    def __init__(self, nome_produto, lote):
        self.nome_produto = nome_produto
        self.numero_lote = lote.numero
        self.quantidade = lote.quantidade
        self.valor = lote.quantidade * lote.preco_compra


class Estoque:
    def __init__(self):
        self.produtos = Lista()
        self.perdas = Lista()

    def cadastrar_produto(self, codigo, nome, minimo):
        self.produtos.adicionar(Produto(codigo, nome, minimo))

    def buscar_produto(self, codigo):
        for produto in self.produtos:
            if produto.codigo == codigo:
                return produto
        return None

    def comprar_lote(self, codigo, fornecedor, preco_compra, preco_venda, data_compra, validade, quantidade):
        produto = self.buscar_produto(codigo)
        produto.contador_lotes += 1
        lote = Lote(produto.contador_lotes, fornecedor, preco_compra, preco_venda,
                    data_compra, validade, quantidade)
        produto.lotes.enfileirar(lote)

    def descartar_vencidos(self, hoje):
        for produto in self.produtos:
            for i in range(len(produto.lotes)):
                lote = produto.lotes.desenfileirar()
                if lote.validade < hoje:
                    self.perdas.adicionar(Perda(produto.nome, lote))
                else:
                    produto.lotes.enfileirar(lote)

    def baixar(self, codigo, quantidade, hoje):
        produto = self.buscar_produto(codigo)
        self.descartar_vencidos(hoje)
        if produto.quantidade_total() < quantidade:
            raise ValueError("Estoque insuficiente de " + produto.nome)

        falta = quantidade
        valor = 0
        while falta > 0:
            lote = produto.lotes.primeiro()
            if lote.quantidade <= falta:
                falta -= lote.quantidade
                valor += lote.quantidade * lote.preco_venda
                produto.lotes.desenfileirar()
            else:
                lote.quantidade -= falta
                valor += falta * lote.preco_venda
                falta = 0

        self.verificar_alerta(produto)
        return valor

    def ajustar_quantidade(self, codigo, numero_lote, nova_quantidade):
        produto = self.buscar_produto(codigo)
        for lote in produto.lotes:
            if lote.numero == numero_lote:
                lote.quantidade = nova_quantidade
                self.verificar_alerta(produto)
                return True
        return False

    def verificar_alerta(self, produto):
        if produto.quantidade_total() < produto.minimo:
            print(f"   [ALERTA] {produto.nome}: restam {produto.quantidade_total()} (mínimo {produto.minimo})")

    def exibir(self):
        for produto in self.produtos:
            print(f"{produto.nome}: {produto.quantidade_total()} un")
            for lote in produto.lotes:
                print(f"   lote {lote.numero}: {lote.quantidade} un, validade {lote.validade}")

    def exibir_perdas(self):
        for p in self.perdas:
            print(f"   {p.nome_produto} lote {p.numero_lote}: {p.quantidade} un vencidas (perda de R$ {p.valor:.2f})")
