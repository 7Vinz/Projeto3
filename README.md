# 🐾 Clínica Veterinária — Projeto de Estrutura de Dados

Oi! Este é o meu projeto da disciplina de **Estrutura de Dados**. A ideia era simular
o dia a dia de uma clínica veterinária: o animal chega, espera, é atendido, toma
remédio, recebe alta e o tutor paga. O mais importante pra mim foi **montar as
estruturas de dados do zero** (lista, fila, pilha e árvore) e depois usá-las nas
regras da clínica.

> **Aluno(a):** _seu nome aqui_
> **Disciplina:** Estrutura de Dados

---

## Como rodar

Só precisa do Python 3 (não instala nada extra):

```bash
python main.py
```

O `main.py` faz uma simulação completa: cadastra tutores, mexe no estoque, recebe
animais (um deles é emergência), atende, dá alta e fecha o pagamento. Dá pra ver
tudo acontecendo no terminal.

---

## Como o projeto está organizado

Separei em duas pastas para não misturar as coisas:

```
clinica-veterinaria/
├── main.py                 # a simulação do atendimento
├── estruturas/             # estruturas genéricas (não sabem nada de clínica)
│   ├── no.py               # nó usado por lista, fila e pilha
│   ├── lista.py            # lista encadeada
│   ├── fila.py             # fila (FIFO)
│   ├── pilha.py            # pilha (LIFO)
│   └── arvore.py           # árvore geral (de 0 a N filhos)
└── regras/                 # regras da clínica (usam as estruturas acima)
    ├── tutores.py          # tutores e animais
    ├── espera.py           # filas de espera e consultórios
    ├── diagnostico.py      # árvore de sistemas do animal
    ├── estoque.py          # produtos, lotes, validade e perdas
    ├── prontuario.py       # prontuário de atendimento
    ├── pagamento.py        # pagamento
    ├── consumo.py          # quem consumiu o quê
    ├── clinica.py          # junta tudo e controla o fluxo
    └── util.py             # formatar dinheiro e data
```

Eu **não usei** `list`, `dict`, `deque` nem nada pronto do Python pra guardar os
dados do problema. Tudo é feito com nós que apontam um pro outro (`No`).
Só usei coisas simples como números, textos e `datetime`.

---

## As estruturas que eu criei

| Estrutura | O que é | Onde uso |
|-----------|---------|----------|
| **Lista** | Lista encadeada | tutores, animais, produtos, prontuários, pagamentos, filhos da árvore |
| **Fila** | Primeiro a entrar, primeiro a sair | espera dos animais e lotes do estoque |
| **Pilha** | Último a entrar, primeiro a sair | percurso em profundidade da árvore |
| **Árvore** | Cada nó tem 0 a N filhos | sistemas do animal (diagnóstico) |

---

## Combinações de estruturas

Esta é a parte que o professor pediu pra explicar, então escrevi com calma.

### 1) Atendimento com prioridade: **Fila + Fila**

- **Classe:** `SalaDeEspera` (`regras/espera.py`)
- **Métodos:** `registrar_chegada()`, `ver_proximo()`, `chamar_proximo()`
- **Como funciona:** existem duas filas, a de emergência e a normal. Quem chega
  como emergência entra na fila de emergência; os outros entram na normal. Na hora
  de chamar, tiro da fila de emergência e, **só se ela estiver vazia**, tiro da normal.
- **Por que é adequada:** cada fila já garante a ordem de chegada dentro do próprio
  grupo, e a regra de prioridade fica bem simples de ler.
- **Desvantagem de usar uma fila só:** eu teria que percorrer a fila inteira procurando
  emergências, ou inserir no meio da fila. Isso é mais lento e mais fácil de errar.
  Com duas filas, entrar e sair continuam sendo O(1).

### 2) Estoque com vários lotes: **Lista de produtos + Fila de lotes**

- **Classes:** `Estoque` e `Produto` (`regras/estoque.py`)
- **Métodos:** `comprar_lote()`, `baixar()`, `descartar_vencidos()`, `ajustar_quantidade()`
- **Como funciona:** o `Estoque` tem uma **Lista** de `Produto`. Cada `Produto` tem uma
  **Fila** de `Lote`. Os lotes entram na fila na ordem da compra, então o mais antigo
  fica sempre na frente. Na baixa, procuro o produto na lista e vou consumindo a fila
  a partir do primeiro lote. Se o lote acaba, ele sai da fila e passo pro próximo.
- **Por que é adequada:** a lista resolve "achar o produto" e a fila resolve
  "consumir o mais antigo primeiro" (FIFO).
- **Desvantagem de usar uma estrutura só:** com só uma lista de lotes misturados,
  eu teria que procurar o lote mais antigo de cada produto toda vez. Com só uma fila,
  não teria como achar o produto específico sem desenfileirar tudo.
- **Detalhe sobre lotes vencidos:** numa fila só se mexe no começo e no fim. Por isso,
  para descartar os vencidos eu tiro cada lote e, se ele ainda estiver bom, coloco de
  volta no final. A ordem dos lotes continua a mesma.

### 3) Tutores e animais: **Lista de tutores + Lista de animais**

- **Classes:** `CadastroTutores` e `Tutor` (`regras/tutores.py`)
- **Métodos:** `buscar_tutor()`, `buscar_animal()`, `cadastrar_animal()`, `remover_animal()`
- **Como funciona:** o `CadastroTutores` tem uma **Lista** de `Tutor`, e cada `Tutor`
  tem a sua própria **Lista** de `Animal`. Para achar um animal, primeiro procuro o
  tutor pelo CPF e depois procuro o animal pelo nome na lista dele.
- **Por que é adequada:** um tutor pode ter quantos animais quiser, sem limite, e a
  busca só olha os animais daquele tutor.
- **Desvantagem de usar uma lista só:** eu teria que repetir os dados do tutor em cada
  animal, ou procurar o animal na clínica inteira (sem o CPF, dois animais chamados
  "Thor" se confundiriam).

### Bônus: a árvore também combina estruturas

Na `Arvore` (`estruturas/arvore.py`), cada nó guarda seus filhos numa **Lista**, e o
percurso em pré-ordem usa uma **Pilha** em vez de recursão.

---

## Diagnóstico: a árvore de sistemas

A árvore é **geral**: não é binária e não é de busca. Cada nó pode ter qualquer
quantidade de filhos.

```
- Animal
    - Sistema digestório
        - Estômago [DIG-01]
        - Intestino [DIG-02]
    - Sistema respiratório
        - Pulmões [RES-01]
        - Traqueia [RES-02]
    - Pele
        - Pelos [PEL-01]
        - Unhas [PEL-02]
```

- A `Arvore` (genérica) fica em `estruturas/` e a `Diagnostico` (regra da clínica) fica
  em `regras/`. Cada prontuário tem a sua própria árvore.
- Para exibir, uso a pré-ordem (pai primeiro, depois os filhos) com uma pilha: tiro um
  nó, mostro, e empilho os filhos de trás pra frente pra o primeiro filho sair antes.
- Dá pra marcar um item como **Alterado** pelo nome ou pelo código.

---

## Fluxo do atendimento (o que o `main.py` simula)

1. **Chegada:** o animal entra na fila normal ou na de emergência.
2. **Chamada:** quando tem consultório livre, `chamar_proximo()` pega o próximo e abre o prontuário.
3. **Diagnóstico:** marco os itens alterados na árvore.
4. **Medicamentos e procedimentos:** vão sendo adicionados ao prontuário (e podem ser removidos).
5. **Alta:** o consultório é liberado e o sistema já indica quem é o próximo da fila.
6. **Fechamento:** só depois da alta. Baixa o estoque (lote mais antigo primeiro),
   registra o consumo e o pagamento (PIX, cartão à vista/parcelado ou dinheiro).

Também tem um alerta quando um produto fica abaixo do estoque mínimo, e um relatório
de **conferência** que compara o que saiu do estoque com o que foi cobrado.

---

## Decisões que tomei

- **A baixa no estoque acontece no fechamento do prontuário**, não quando o remédio é
  adicionado. O enunciado fala nos dois momentos, e achei que assim faz mais sentido,
  porque o tutor pode não autorizar algo e eu retiro do prontuário sem ter que
  "devolver" nada pro estoque. Quando o remédio é adicionado, o sistema só **confere**
  se tem quantidade suficiente.
- O valor cobrado de cada medicamento é o **preço de venda do lote** de onde ele saiu.
  Se a baixa pega dois lotes com preços diferentes, o valor soma cada parte com o preço do seu lote.
- Cartão parcelado é sem juros (só divide o total).
- A classificação de emergência é informada na chegada (`emergencia=True`).
- Os lotes entram na fila na ordem em que são comprados.

## Complexidade (resumo)

Considerando **T** = tutores, **A** = animais de um tutor, **P** = produtos, **L** = lotes,
**N** = nós da árvore.

| Operação | Complexidade |
|----------|--------------|
| Entrar na fila / sair da fila / ver o primeiro | O(1) |
| Empilhar / desempilhar | O(1) |
| Adicionar na lista (guardo o `fim`) | O(1) |
| Remover ou buscar na lista | O(n) |
| Buscar animal (tutor + animal) | O(T + A) |
| Próximo animal da espera | O(1) |
| Exibir a árvore (pré-ordem) | O(N) |
| Descartar lotes vencidos | O(L) no total |
| Baixa de estoque | O(P + L) |

## O que eu melhoraria

- Um menu interativo no lugar da simulação fixa.
- Salvar os dados em arquivo.
- Classificar emergência automaticamente a partir da queixa.
- Testes automatizados.
