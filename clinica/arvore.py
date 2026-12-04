from estruturas import Lista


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
