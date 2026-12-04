from .no import No


class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def enfileirar(self, dado):
        novo = No(dado)
        if self.fim is None:
            self.inicio = novo
        else:
            self.fim.proximo = novo
        self.fim = novo
        self.tamanho += 1

    def desenfileirar(self):
        if self.inicio is None:
            return None
        no = self.inicio
        self.inicio = no.proximo
        if self.inicio is None:
            self.fim = None
        self.tamanho -= 1
        return no.dado

    def primeiro(self):
        if self.inicio is None:
            return None
        return self.inicio.dado

    def vazia(self):
        return self.tamanho == 0

    def __iter__(self):
        atual = self.inicio
        while atual is not None:
            yield atual.dado
            atual = atual.proximo

    def __len__(self):
        return self.tamanho
