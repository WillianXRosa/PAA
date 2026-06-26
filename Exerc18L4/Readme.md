<div style="text-align: justify;">

## Disciplina: PAA - Projeto de Análise de Algoritmo  

**Professor:** Dr. Rodrigo Cesar  
**Discente:** Willian Xavier Rosa  

---
## Exercício 18 Lista 4 - ABB Básica - Transplant

Após a implementação os teste apresentaram os seguintes resultados:

#### 1º teste: Remoção de nó sem filhos (folha)
- **Árvore:** `[10, 5, 15, 3, 7, 12, 20]`
- **Remover:** `3`
- **Antes:** `[3, 5, 7, 10, 12, 15, 20]`
- **Depois:** `[5, 7, 10, 12, 15, 20]`

#### 2º teste: Remoção de nó com um filho
- **Remover:** `15` (tem filho `20`)
- **Antes:** `[5, 7, 10, 12, 15, 20]`
- **Depois:** `[5, 7, 10, 12, 20]`

#### 3º teste: Remoção de nó com dois filhos
- **Remover:** `10` (raiz)
- **Antes:** `[5, 7, 10, 12, 20]`
- **Depois:** `[5, 7, 12, 20]`

#### 4 teste: Remoção da raiz (com dois filhos)
- **Remover:** `12`
- **Antes:** `[5, 7, 12, 20]`
- **Depois:** `[5, 7, 20]`

</div>