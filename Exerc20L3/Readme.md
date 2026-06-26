<div style="text-align: justify;">

## Disciplina: PAA - Projeto de Análise de Algoritmo  

**Professor:** Dr. Rodrigo Cesar  
**Discente:** Willian Xavier Rosa  

---
## Exercício 20 - LRU Cache 

## Justificativa da Complexidade O(1)

A implementação do **LRU (Least Recently Used)** combina duas estruturas de dados complementares: uma **Tabela Hash** e uma **Lista Duplamente Encadeada com Sentinela**, a fim de otimizar o uso da memória cache.

### Tabela Hash

A Tabela Hash (`cache`) é responsável por mapear cada chave ao seu respectivo nó na lista, garantindo que as operações de busca, inserção e remoção sejam realizadas em **tempo constante O(1)**, sem que seja necessário percorrer toda a estrutura.

### Lista Duplamente Encadeada com Sentinela

A Lista Encadeada com Sentinela mantém a ordem de uso dos elementos:
- Os nós **mais recentemente utilizados** ficam próximos à sentinela `tail`.
- Os nós **menos recentes** ficam próximos à sentinela `head`.

Isso permite que o elemento a ser removido (*Least Recently Used*) seja identificado e descartado em **O(1)**, simplesmente acessando o nó seguinte à `head`.

### Combinação das Estruturas

A combinação dessas duas estruturas garante que todas as operações principais da **LRU Cache** — `get(key)` e `put(key, value)` — sejam executadas em **O(1) no pior caso**, uma vez que:

- **Buscas e atualizações** são feitas diretamente pela Tabela Hash.
- **Movimentação de nós** (para atualizar a ordem de uso) e **remoção do nó menos recente** são feitas por manipulação direta de ponteiros na Lista Duplamente Encadeada, sem necessidade de percorrê-la.

Assim, a complexidade assintótica permanece **constante e independente** do número de elementos armazenados na cache, garantindo eficiência mesmo para grandes quantidades.

---

## Invariante de Conexão entre as Estruturas

> A lista duplamente encadeada mantém os elementos em ordem de uso, do mais antigo (após a sentinela `head`) para o mais recente (antes da sentinela `tail`). A tabela hash guarda um ponteiro para cada nó, permitindo acesso direto a qualquer posição da lista em **O(1)**.

</div>