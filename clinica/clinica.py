from datetime import date
from estruturas import Lista
from .tutores import CadastroTutores
from .espera import Chegada, SalaDeEspera
from .estoque import Estoque
from .prontuario import Prontuario
from .financeiro import Pagamento, Consumo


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
