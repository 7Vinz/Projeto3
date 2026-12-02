class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class Lista:
    def __init__(self):
        self.inicio = None
        self.tamanho = 0

    def adicionar(self, dado):
        novo = No(dado)
        if self.inicio is None:
            self.inicio = novo
        else:
            atual = self.inicio
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo
        self.tamanho += 1

    def remover(self, dado):
        anterior = None
        atual = self.inicio
        while atual is not None:
            if atual.dado is dado:
                if anterior is None:
                    self.inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                self.tamanho -= 1
                return True
            anterior = atual
            atual = atual.proximo
        return False

    def __iter__(self):
        atual = self.inicio
        while atual is not None:
            yield atual.dado
            atual = atual.proximo

    def __len__(self):
        return self.tamanho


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
