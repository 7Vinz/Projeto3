from datetime import datetime
from estruturas import Fila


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
