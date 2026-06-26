<div style="text-align: justify;">

## PAA - Projeto de Análise de Algoritmo

**Professor:** Dr. Rodrigo Cesar  
**Discente:** Willian Xavier Rosa  

---


## Exercício 19 - Justificativa do rehash()

Embora a operação rehash() tenha custo O(n) para inserir todas as chaves, ela só é exucutado quando o fator de carga α atinge o valor 1.0. Como a capacidade da tabela dobra a cada rehash, e o número de inserções entre dois rehash é proporcional ao tamanho da tabela, o custo total de todas as reinserções ao longo de uma sequência de n inserções é O(n). Portanto, dividindo esse custo total pelo número de operações, obtém-se um custo amortizado de θ(1) por inserção.

</div>