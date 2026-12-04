from estruturas import Lista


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
