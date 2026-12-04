from datetime import datetime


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
