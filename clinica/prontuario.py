from datetime import datetime
from estruturas import Lista
from .arvore import criar_arvore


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
