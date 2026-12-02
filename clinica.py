from datetime import date, datetime
from estruturas import Lista, Fila


class Animal:
    def __init__(self, nome, especie, raca, idade):
        self.nome = nome
        self.especie = especie
        self.raca = raca
        self.idade = idade


class Tutor:
    def __init__(self, nome, cpf, telefone):
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.animais = Lista()


class CadastroTutores:
    def __init__(self):
        self.tutores = Lista()

    def cadastrar_tutor(self, nome, cpf, telefone):
        if self.buscar_tutor(cpf) is not None:
            return False
        self.tutores.adicionar(Tutor(nome, cpf, telefone))
        return True

    def buscar_tutor(self, cpf):
        for tutor in self.tutores:
            if tutor.cpf == cpf:
                return tutor
        return None

    def remover_tutor(self, cpf):
        tutor = self.buscar_tutor(cpf)
        if tutor is None:
            return False
        return self.tutores.remover(tutor)

    def cadastrar_animal(self, cpf, nome, especie, raca, idade):
        tutor = self.buscar_tutor(cpf)
        if tutor is None or self.buscar_animal(cpf, nome) is not None:
            return False
        tutor.animais.adicionar(Animal(nome, especie, raca, idade))
        return True

    def buscar_animal(self, cpf, nome_animal):
        tutor = self.buscar_tutor(cpf)
        if tutor is None:
            return None
        for animal in tutor.animais:
            if animal.nome.lower() == nome_animal.lower():
                return animal
        return None

    def remover_animal(self, cpf, nome_animal):
        tutor = self.buscar_tutor(cpf)
        animal = self.buscar_animal(cpf, nome_animal)
        if tutor is None or animal is None:
            return False
        return tutor.animais.remover(animal)


class Chegada:
    def __init__(self, nome_animal, nome_tutor, cpf_tutor, queixa):
        self.nome_animal = nome_animal
        self.nome_tutor = nome_tutor
        self.cpf_tutor = cpf_tutor
        self.queixa = queixa
        self.data_hora = datetime.now()


class SalaDeEspera:
    def __init__(self):
        self.fila_emergencia = Fila()
        self.fila_normal = Fila()

    def chegar(self, chegada, emergencia):
        if emergencia:
            self.fila_emergencia.enfileirar(chegada)
        else:
            self.fila_normal.enfileirar(chegada)

    def proximo(self):
        if not self.fila_emergencia.vazia():
            return self.fila_emergencia.primeiro()
        return self.fila_normal.primeiro()

    def chamar(self):
        if not self.fila_emergencia.vazia():
            return self.fila_emergencia.desenfileirar()
        return self.fila_normal.desenfileirar()

    def exibir(self):
        print("Emergência:")
        for c in self.fila_emergencia:
            print(f"   {c.nome_animal} - {c.queixa}")
        print("Normal:")
        for c in self.fila_normal:
            print(f"   {c.nome_animal} - {c.queixa}")


class NoSistema:
    def __init__(self, nome, codigo=None):
        self.nome = nome
        self.codigo = codigo
        self.estado = "Saudável"
        self.filhos = Lista()

    def adicionar_filho(self, nome, codigo=None):
        filho = NoSistema(nome, codigo)
        self.filhos.adicionar(filho)
        return filho

    def exibir(self, nivel=0):
        texto = "    " * nivel + "- " + self.nome
        if self.codigo is not None:
            texto += " [" + self.codigo + "]"
        if self.estado == "Alterado":
            texto += "   <-- ALTERADO"
        print(texto)
        for filho in self.filhos:
            filho.exibir(nivel + 1)

    def marcar_alterado(self, nome):
        if self.nome.lower() == nome.lower():
            self.estado = "Alterado"
            return True
        for filho in self.filhos:
            if filho.marcar_alterado(nome):
                return True
        return False


def criar_arvore():
    animal = NoSistema("Animal")

    digestorio = animal.adicionar_filho("Sistema digestório")
    digestorio.adicionar_filho("Estômago", "DIG-01")
    digestorio.adicionar_filho("Intestino", "DIG-02")

    respiratorio = animal.adicionar_filho("Sistema respiratório")
    respiratorio.adicionar_filho("Pulmões", "RES-01")
    respiratorio.adicionar_filho("Traqueia", "RES-02")

    pele = animal.adicionar_filho("Pele")
    pele.adicionar_filho("Pelos", "PEL-01")
    pele.adicionar_filho("Unhas", "PEL-02")

    return animal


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


class MedicamentoAplicado:
    def __init__(self, codigo, nome, quantidade):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade


class Procedimento:
    def __init__(self, nome, valor):
        self.nome = nome
        self.valor = valor


class Prontuario:
    def __init__(self, numero, chegada, veterinario):
        self.numero = numero
        self.nome_animal = chegada.nome_animal
        self.nome_tutor = chegada.nome_tutor
        self.cpf_tutor = chegada.cpf_tutor
        self.veterinario = veterinario
        self.data_hora = datetime.now()
        self.medicamentos = Lista()
        self.procedimentos = Lista()
        self.arvore = criar_arvore()
        self.alta = False

    def adicionar_medicamento(self, codigo, nome, quantidade):
        self.medicamentos.adicionar(MedicamentoAplicado(codigo, nome, quantidade))

    def remover_medicamento(self, codigo):
        for med in self.medicamentos:
            if med.codigo == codigo:
                return self.medicamentos.remover(med)
        return False

    def adicionar_procedimento(self, nome, valor):
        self.procedimentos.adicionar(Procedimento(nome, valor))

    def remover_procedimento(self, nome):
        for proc in self.procedimentos:
            if proc.nome == nome:
                return self.procedimentos.remover(proc)
        return False

    def valor_procedimentos(self):
        total = 0
        for proc in self.procedimentos:
            total += proc.valor
        return total

    def exibir(self):
        print(f"Prontuário {self.numero} - {self.nome_animal} (tutor {self.nome_tutor}, {self.veterinario})")
        for med in self.medicamentos:
            print(f"   Medicamento: {med.nome} x{med.quantidade}")
        for proc in self.procedimentos:
            print(f"   Procedimento: {proc.nome} (R$ {proc.valor:.2f})")


class Pagamento:
    def __init__(self, nome_pagador, numero_prontuario, forma, parcelas, valor_medicamentos, valor_procedimentos):
        self.nome_pagador = nome_pagador
        self.numero_prontuario = numero_prontuario
        self.forma = forma
        self.parcelas = parcelas if forma == "CARTAO" else 0
        self.valor_medicamentos = valor_medicamentos
        self.valor_procedimentos = valor_procedimentos
        self.valor_total = valor_medicamentos + valor_procedimentos
        self.data_hora = datetime.now()

    def exibir(self):
        print(f"Pagamento do prontuário {self.numero_prontuario} por {self.nome_pagador}")
        print(f"   Forma: {self.forma}", end="")
        if self.parcelas > 1:
            print(f" em {self.parcelas}x de R$ {self.valor_total / self.parcelas:.2f}", end="")
        print()
        print(f"   Medicamentos: R$ {self.valor_medicamentos:.2f}")
        print(f"   Procedimentos: R$ {self.valor_procedimentos:.2f}")
        print(f"   Total: R$ {self.valor_total:.2f}")


class Consumo:
    def __init__(self, numero_prontuario, cpf_tutor, nome_tutor, nome_animal, nome_produto, quantidade, valor):
        self.numero_prontuario = numero_prontuario
        self.cpf_tutor = cpf_tutor
        self.nome_tutor = nome_tutor
        self.nome_animal = nome_animal
        self.nome_produto = nome_produto
        self.quantidade = quantidade
        self.valor = valor


class Clinica:
    def __init__(self, consultorios):
        self.tutores = CadastroTutores()
        self.espera = SalaDeEspera()
        self.estoque = Estoque()
        self.consultorios_livres = consultorios
        self.prontuarios = Lista()
        self.pagamentos = Lista()
        self.consumos = Lista()
        self.proximo_numero = 1

    def registrar_chegada(self, cpf, nome_animal, queixa, emergencia=False):
        tutor = self.tutores.buscar_tutor(cpf)
        animal = self.tutores.buscar_animal(cpf, nome_animal)
        if tutor is None or animal is None:
            raise ValueError("Tutor ou animal não cadastrado.")
        self.espera.chegar(Chegada(animal.nome, tutor.nome, tutor.cpf, queixa), emergencia)

    def chamar_proximo(self, veterinario):
        if self.consultorios_livres == 0:
            raise ValueError("Nenhum consultório livre.")
        chegada = self.espera.chamar()
        if chegada is None:
            return None
        prontuario = Prontuario(self.proximo_numero, chegada, veterinario)
        self.proximo_numero += 1
        self.consultorios_livres -= 1
        self.prontuarios.adicionar(prontuario)
        return prontuario

    def buscar_prontuario(self, numero):
        for p in self.prontuarios:
            if p.numero == numero:
                return p
        raise ValueError("Prontuário não encontrado.")

    def adicionar_medicamento(self, numero, codigo, quantidade):
        prontuario = self.buscar_prontuario(numero)
        produto = self.estoque.buscar_produto(codigo)
        self.estoque.descartar_vencidos(date.today())
        if produto.quantidade_total() < quantidade:
            raise ValueError("Estoque insuficiente de " + produto.nome)
        prontuario.adicionar_medicamento(codigo, produto.nome, quantidade)

    def dar_alta(self, numero):
        prontuario = self.buscar_prontuario(numero)
        prontuario.alta = True
        self.consultorios_livres += 1
        return self.espera.proximo()

    def fechar_prontuario(self, numero, forma, parcelas=1):
        prontuario = self.buscar_prontuario(numero)
        forma = forma.upper()
        if not prontuario.alta:
            raise ValueError("O animal ainda não recebeu alta.")
        if forma not in ("PIX", "CARTAO", "DINHEIRO"):
            raise ValueError("Forma de pagamento inválida.")

        valor_medicamentos = 0
        for med in prontuario.medicamentos:
            valor = self.estoque.baixar(med.codigo, med.quantidade, date.today())
            self.consumos.adicionar(Consumo(prontuario.numero, prontuario.cpf_tutor, prontuario.nome_tutor,
                                            prontuario.nome_animal, med.nome, med.quantidade, valor))
            valor_medicamentos += valor

        pagamento = Pagamento(prontuario.nome_tutor, prontuario.numero, forma, parcelas,
                              valor_medicamentos, prontuario.valor_procedimentos())
        self.pagamentos.adicionar(pagamento)
        self.prontuarios.remover(prontuario)
        return pagamento

    def exibir_consumo_tutor(self, cpf):
        for c in self.consumos:
            if c.cpf_tutor == cpf:
                print(f"   {c.nome_animal}: {c.nome_produto} x{c.quantidade} = R$ {c.valor:.2f}")

    def conferencia(self):
        recebido = 0
        medicamentos_cobrados = 0
        for p in self.pagamentos:
            recebido += p.valor_total
            medicamentos_cobrados += p.valor_medicamentos
        baixado = 0
        for c in self.consumos:
            baixado += c.valor
        print(f"   Total recebido: R$ {recebido:.2f}")
        print(f"   Medicamentos cobrados: R$ {medicamentos_cobrados:.2f}")
        print(f"   Medicamentos baixados do estoque: R$ {baixado:.2f}")
        if abs(baixado - medicamentos_cobrados) < 0.01:
            print("   Confere!")
        else:
            print("   Os valores não batem!")
