from datetime import date, timedelta
from clinica import Clinica


def titulo(texto):
    print()
    print("=== " + texto + " ===")


hoje = date.today()
clinica = Clinica(consultorios=2)
tutores = clinica.tutores
estoque = clinica.estoque

titulo("1. TUTORES E ANIMAIS")
tutores.cadastrar_tutor("Maria Silva", "111", "(19) 99999-1111")
tutores.cadastrar_animal("111", "Rex", "Cachorro", "SRD", 5)
tutores.cadastrar_animal("111", "Mimi", "Gato", "Siamês", 2)
tutores.cadastrar_tutor("João Souza", "222", "(19) 98888-2222")
tutores.cadastrar_animal("222", "Thor", "Cachorro", "Labrador", 3)
tutores.cadastrar_tutor("Ana Lima", "333", "(19) 97777-3333")
tutores.cadastrar_animal("333", "Nina", "Cachorro", "Poodle", 4)
tutores.cadastrar_tutor("Carlos Dias", "444", "(19) 96666-4444")
tutores.cadastrar_animal("444", "Bolt", "Cachorro", "Beagle", 1)

print("Buscar tutor 111:", tutores.buscar_tutor("111").nome)
print("Buscar animal Thor do tutor 222:", tutores.buscar_animal("222", "Thor").raca)
print("Remover animal Bolt:", tutores.remover_animal("444", "Bolt"))
print("Remover tutor Carlos:", tutores.remover_tutor("444"))

titulo("2. ESTOQUE")
estoque.cadastrar_produto("ANT01", "Antibiótico", 10)
estoque.cadastrar_produto("VER01", "Vermífugo", 5)
estoque.cadastrar_produto("ATA01", "Atadura", 10)

estoque.comprar_lote("ANT01", "VetFarma", 20, 35, hoje - timedelta(days=60), hoje + timedelta(days=200), 6)
estoque.comprar_lote("ANT01", "VetFarma", 22, 40, hoje - timedelta(days=10), hoje + timedelta(days=300), 10)
estoque.comprar_lote("VER01", "PetSaúde", 8, 15, hoje - timedelta(days=200), hoje - timedelta(days=10), 5)
estoque.comprar_lote("VER01", "PetSaúde", 9, 16, hoje - timedelta(days=5), hoje + timedelta(days=400), 8)
estoque.comprar_lote("ATA01", "MaterialVet", 2, 5, hoje - timedelta(days=20), hoje + timedelta(days=700), 12)

print("Estoque inicial:")
estoque.exibir()

print("\nDescartando lotes vencidos:")
estoque.descartar_vencidos(hoje)
estoque.exibir_perdas()

print("\nInventário: só tem 9 ataduras no lote 1")
estoque.ajustar_quantidade("ATA01", 1, 9)

titulo("3. CHEGADA DOS ANIMAIS")
clinica.registrar_chegada("111", "Rex", "Vômito")
clinica.registrar_chegada("222", "Thor", "Ferimento na pata")
clinica.registrar_chegada("333", "Nina", "Atropelamento", emergencia=True)
clinica.registrar_chegada("111", "Mimi", "Falta de apetite")
clinica.espera.exibir()
print("Próximo a ser atendido:", clinica.espera.proximo().nome_animal)

titulo("4. CHAMANDO PARA OS CONSULTÓRIOS")
nina = clinica.chamar_proximo("Dra. Paula")
print("Consultório ocupado por", nina.nome_animal)
rex = clinica.chamar_proximo("Dr. Marcos")
print("Consultório ocupado por", rex.nome_animal)
try:
    clinica.chamar_proximo("Dra. Paula")
except ValueError as erro:
    print("Erro:", erro)

titulo("5. ATENDIMENTO DA NINA")
nina.arvore.marcar_alterado("Pulmões")
nina.arvore.marcar_alterado("Pelos")
nina.arvore.exibir()

clinica.adicionar_medicamento(nina.numero, "ATA01", 3)
nina.adicionar_procedimento("Consulta", 120)
nina.adicionar_procedimento("Curativo", 80)
nina.exibir()

proximo = clinica.dar_alta(nina.numero)
print("Alta! Próximo da fila:", proximo.nome_animal)
clinica.fechar_prontuario(nina.numero, "PIX").exibir()

titulo("6. ATENDIMENTO DO REX")
rex.arvore.marcar_alterado("Estômago")
rex.arvore.exibir()

try:
    clinica.fechar_prontuario(rex.numero, "PIX")
except ValueError as erro:
    print("Erro:", erro)

clinica.adicionar_medicamento(rex.numero, "ANT01", 8)
rex.adicionar_procedimento("Consulta", 120)
rex.adicionar_procedimento("Exame", 150)
print("O tutor não autorizou o exame, removendo...")
rex.remover_procedimento("Exame")
rex.exibir()

clinica.dar_alta(rex.numero)
clinica.fechar_prontuario(rex.numero, "CARTAO", parcelas=3).exibir()

titulo("7. CONSUMO E CONFERÊNCIA")
print("Consumo da Maria Silva:")
clinica.exibir_consumo_tutor("111")
print("Conferência:")
clinica.conferencia()

print("\nEstoque no fim do dia:")
estoque.exibir()
print("\nAinda esperando:")
clinica.espera.exibir()
