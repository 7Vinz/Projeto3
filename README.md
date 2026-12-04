Link do Vídeo: https://youtu.be/8FiqHErIbQM

# 🐾 Clínica Veterinária — Projeto de Estrutura de Dados

Este é o meu projeto da disciplina de **Estrutura de Dados**. Ele simula o dia a dia de uma
clínica veterinária: o animal chega, espera, é atendido, toma remédio, recebe alta e o tutor
paga. Eu criei as estruturas (lista, fila e árvore) do zero, sem usar `list`, `dict` ou `deque`
do Python para guardar os dados.

> **Aluno(a):** _seu nome aqui_

## Como rodar

```bash
python main.py
```

Só precisa do Python 3. O `main.py` faz uma simulação completa e mostra tudo no terminal.

## Arquivos

| Arquivo | O que tem |
|---------|-----------|
| `estruturas.py` | `No`, `Lista` e `Fila` (estruturas genéricas, não sabem nada de clínica) |
| `clinica.py` | As regras da clínica: tutores, espera, diagnóstico, estoque, prontuário, pagamento e consumo |
| `main.py` | A simulação do atendimento |

## Estruturas

- **Lista:** lista encadeada. Uso para tutores, animais, produtos, prontuários, pagamentos e filhos da árvore.
- **Fila:** primeiro a entrar, primeiro a sair. Uso para a espera dos animais e para os lotes do estoque.
- **Árvore:** a classe `NoSistema` (em `clinica.py`) guarda nome, código e estado (Saudável/Alterado) e
  tem uma **Lista** de filhos, então pode ter de 0 a N filhos. Não é binária nem de busca. O percurso em
  pré-ordem (pai primeiro, depois os filhos) é feito por recursão no método `exibir()`.

## Combinações de estruturas

### 1) Atendimento com prioridade: Fila + Fila
- **Classe e métodos:** `SalaDeEspera` → `chegar()`, `proximo()`, `chamar()`
- **Como funciona:** tem uma fila de emergência e uma fila normal. Para chamar o próximo, tiro da
  emergência e, só se ela estiver vazia, tiro da normal.
- **Por que é adequada:** cada fila já respeita a ordem de chegada dentro do seu grupo.
- **Desvantagem de uma fila só:** eu teria que procurar as emergências no meio da fila ou inserir no meio,
  o que é mais lento e mais complicado. Com duas filas, entrar e sair é sempre O(1).

### 2) Estoque com lotes: Lista de produtos + Fila de lotes
- **Classes e métodos:** `Estoque` e `Produto` → `comprar_lote()`, `baixar()`, `descartar_vencidos()`, `ajustar_quantidade()`
- **Como funciona:** o `Estoque` tem uma **Lista** de `Produto` e cada `Produto` tem uma **Fila** de `Lote`.
  Os lotes entram na ordem da compra, então o mais antigo fica na frente. Na baixa, acho o produto na
  lista e consumo a fila a partir do primeiro lote.
- **Por que é adequada:** a lista resolve "achar o produto" e a fila resolve "consumir o mais antigo primeiro".
- **Desvantagem de uma estrutura só:** com uma lista única de lotes, eu teria que procurar o lote mais antigo
  de cada produto a cada baixa. Com uma fila única, não teria como achar um produto específico.
- Para descartar lotes vencidos, tiro cada lote da fila e, se ainda estiver bom, coloco de volta no final.
  Assim a ordem se mantém e o lote vencido vira uma `Perda`.

### 3) Tutores e animais: Lista de tutores + Lista de animais
- **Classes e métodos:** `CadastroTutores` e `Tutor` → `buscar_tutor()`, `buscar_animal()`, `cadastrar_animal()`, `remover_animal()`
- **Como funciona:** o `CadastroTutores` tem uma **Lista** de `Tutor` e cada `Tutor` tem a sua própria
  **Lista** de `Animal`. Para achar um animal, procuro o tutor pelo CPF e depois o animal pelo nome.
- **Por que é adequada:** um tutor pode ter quantos animais quiser, sem limite.
- **Desvantagem de uma lista só:** eu teria que repetir os dados do tutor em cada animal, e dois animais com
  o mesmo nome (dois "Thor") se confundiriam sem o CPF.

## Fluxo do atendimento

1. O animal chega e entra na fila normal ou na de emergência.
2. Se tem consultório livre, `chamar_proximo()` chama o próximo da fila e abre o prontuário.
3. No diagnóstico, marco os itens alterados na árvore.
4. Medicamentos e procedimentos são adicionados (e podem ser removidos) no prontuário.
5. Na alta, o consultório é liberado e o sistema indica o próximo da fila.
6. No fechamento (só depois da alta), dou baixa no estoque pelo lote mais antigo, registro o consumo
   e o pagamento (PIX, cartão à vista/parcelado ou dinheiro).

## Decisões que tomei

- A baixa no estoque acontece **no fechamento** do prontuário. Ao adicionar o medicamento, só confiro se
  tem quantidade. Assim, se o tutor não autorizar algo, eu só removo do prontuário.
- O valor cobrado é o **preço de venda do lote** de onde o produto saiu.
- Os consultórios são só um contador de quantos estão livres.
- Marcar item alterado na árvore é pelo nome (ex.: "Pulmões").
- Cartão parcelado é sem juros.

## Complexidade

**T** = tutores, **A** = animais do tutor, **P** = produtos, **L** = lotes, **N** = nós da árvore.

| Operação | Complexidade |
|----------|--------------|
| Entrar na fila, sair da fila, ver o primeiro | O(1) |
| Adicionar na lista (vai até o final) | O(n) |
| Remover ou buscar na lista | O(n) |
| Buscar animal (tutor + animal) | O(T + A) |
| Próximo animal da espera | O(1) |
| Exibir a árvore (pré-ordem) | O(N) |
| Descartar lotes vencidos | O(L) no total |
| Baixa de estoque | O(P + L) |
