# Atividade 7 — Estruturas de Dados II

**Disciplina:** Estruturas de Dados II

**Linguagem:** Python

---

## Execução

```bash
python3 tabela_dispersao.py
```

---

## Questão 1 — Tabela de Dispersão (Encadeamento Exterior)

Implementação da classe `TabelaDispersaoEncadeamento` — tabela de dispersão com tratamento de colisões pelo método de encadeamento exterior (listas ligadas).

### Parâmetros do Exercício

| Parâmetro | Valor |
|---|---|
| Tamanho da tabela | $m = 9$ |
| Função hash | $h(k) = k \mod 9$ |
| Chaves | $(5, 28, 19, 15, 20, 33, 12, 17, 10)$ |

### Propriedades do Encadeamento Exterior

| Propriedade | Descrição |
|---|---|
| Estrutura auxiliar | Lista ligada em cada posição da tabela |
| Colisões | Elementos com mesmo hash são adicionados à lista da posição |
| Fator de carga | $\alpha = n / m$ (pode ser $> 1$) |
| Sem limite fixo | A tabela aceita mais elementos que seu tamanho |

### Operações Implementadas

| Método | Descrição | Complexidade (média) |
|---|---|---|
| `inserir(chave)` | Insere no início da lista da posição $h(k)$ | $O(1)$ |
| `buscar(chave)` | Percorre a lista na posição $h(k)$ | $O(1 + \alpha)$ |
| `remover(chave)` | Busca e remove da lista encadeada | $O(1 + \alpha)$ |
| `exibir()` | Imprime todas as posições da tabela | $O(m + n)$ |

### Resultado da Execução

![Questão 1-1](imagens/ex1_1.png)
![Questão 1-2](imagens/ex1_2.png)
![Questão 1-3](imagens/ex1_3.png)
![Questão 1-4](imagens/ex1_4.png)

---

## Questão 2 — Tabela de Dispersão (Endereçamento Aberto)

Implementação da classe `TabelaDispersaoEndAberto` — tabela de dispersão com tratamento de colisões por endereçamento aberto, utilizando três métodos de sondagem.

### Parâmetros do Exercício

| Parâmetro | Valor |
|---|---|
| Tamanho da tabela | $m = 11$ |
| Função hash auxiliar | $h'(k) = k$ |
| Chaves | $(10, 22, 31, 4, 15, 28, 17, 88, 59)$ |

### Métodos de Sondagem

#### Tentativa Linear

$$h(k, i) = (h'(k) + i) \mod m$$

| Propriedade | Descrição |
|---|---|
| Incremento | Constante ($+1$ por tentativa) |
| Vantagem | Simples de implementar |
| Desvantagem | Agrupamento primário (*primary clustering*) |

#### Tentativa Quadrática ($c_1 = 1$, $c_2 = 3$)

$$h(k, i) = (h'(k) + c_1 \cdot i + c_2 \cdot i^2) \mod m$$

| Propriedade | Descrição |
|---|---|
| Incremento | Quadrático ($1, 1+3, 1+12, \ldots$) |
| Vantagem | Reduz agrupamento primário |
| Desvantagem | Agrupamento secundário (*secondary clustering*) |

#### Dispersão Dupla

$$h(k, i) = (h_1(k) + i \cdot h_2(k)) \mod m$$

Onde $h_1(k) = k$ e $h_2(k) = 1 + (k \mod (m - 1))$.

| Propriedade | Descrição |
|---|---|
| Incremento | Depende da chave via $h_2(k)$ |
| Vantagem | Melhor distribuição, evita ambos os agrupamentos |
| Requisito | $h_2(k)$ nunca deve ser $0$ |

### Operações Implementadas

| Método | Descrição | Complexidade (média) |
|---|---|---|
| `inserir(chave, metodo)` | Insere usando o método de sondagem especificado | $O(1 / (1 - \alpha))$ |
| `buscar(chave, metodo)` | Busca percorrendo a sequência de sondagem | $O(1 / (1 - \alpha))$ |
| `remover(chave, metodo)` | Remoção preguiçosa (*lazy deletion*) | $O(1 / (1 - \alpha))$ |
| `exibir()` | Imprime todas as posições da tabela | $O(m)$ |

### Remoção Preguiçosa (*Lazy Deletion*)

| Aspecto | Descrição |
|---|---|
| Marcação | Posição removida é marcada como `REMOVIDO` em vez de `∅` |
| Inserção | Posições `REMOVIDO` podem ser reutilizadas |
| Busca | Posições `REMOVIDO` não interrompem a busca |

### Resultado da Execução

![Questão 2-1](imagens/ex2_1.png)
![Questão 2-2](imagens/ex2_2.png)
![Questão 2-3](imagens/ex2_3.png)
![Questão 2-4](imagens/ex2_4.png)
![Questão 2-5](imagens/ex2_5.png)
![Questão 2-6](imagens/ex2_6.png)
![Questão 2-7](imagens/ex2_7.png)
![Questão 2-8](imagens/ex2_8.png)
![Questão 2-9](imagens/ex2_9.png)
![Questão 2-10](imagens/ex2_10.png)
![Questão 2-11](imagens/ex2_11.png)
