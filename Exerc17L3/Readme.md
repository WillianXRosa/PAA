## PAA - Projeto de Análise de Algoritmo

**Professor:** Dr. Rodrigo Cesar  
**Discente:** Willian Xavier Rosa  

--- 

## Exercício 17- MinStack

A MinStack foi implementada utilizando duas pilhas:
- Pilha principal (S) -> Armazena todos os elementos.
- Pilha auxiliar (M) -> Armazena o menor elementa até cada nível.

a) a) - Descreva a ideia da solução (use uma estrutura auxiliar).
 A MinStack é uma estrutura de dados baseada no conceito de Pilhas (LIFO - primeiro a entrar, último a sair) sua funcionalidade fundamental é de retornar o menor elemento de uma Pilha em tempo constante de O(1). Sua função é otimizar o custo de busca do menor elemento de uma pilha, já que o tempo de percorrer toda pilha tradicional para encontrar o elemento de menor valor é O(n) que torna o processo mais lento, a MinStack é capas de fazer está ação de forma instantânea independente de quantos elementos existirem na pilha, mantendo sempre o menor elemento atualizado s cada operação Push. Este processo é feito através da implementação de uma pilha auxiliar que armazena o valor mínimo de cada elemento inserido na pilha principal. O processo é executado na operação Push(x), inserimos x na pilha principal e, na pilha auxiliar, inserimos o menor valor entre x e o topo da pilha auxiliar. Isso faz com que o topo da pilha auxiliar sempre contenha o menor elemento da pilha principal. Assim as operações Push, Pop, Top e Min são todas realizadas em tempo O(1) no pior caso, assim cada operação envolve inserção e remoção no topo das pilhas.

b) -Argumente por que o espaço total ainda é O(n).
  O espaço total d MinStack é O(n) por que utilizamos duas pilhas: a pilha principal e a pilha auxiliar. Na pilha principal armazena todos os n elementos inseridos, a pilha auxiliar no pior caso (inserções em ordem decrecente) também armazena n elementos, portanto o espaço total é 2(n), que é O(n), pelo fato de fatores constantes serem desprezados na analise assintótica. 

c) - Inclua casos de teste com pelo menos três sequências distintas, incluindo uma com elementos repetidos.

Feita a implemantação do algoritmo MinStack (Arquivo - exerc17_pilha_minsatck.py), para validar a corretude da implementação, foram criados tres casos de testes con sequência distintas: 
- 1ª - (5,3,7,9,6,8) - Testa uma sequência aleatória sem repetições.
- 2ª - (5,2,2,9,6,8) - Testa uma sequência com elementos repetidos onde o elemento 2 aparece duas vezes. 
- 3ª - (9,8,6,2,7,3) - Testa uma sequência em ordem decrescente onde o mínimo é atualizado a cada inserção

Também foi feita a implementação do arquivo de teste individual TestMinStack (Arquivo - teste_minstactk.py) utilizando a bibliotéca unittest do Python, que permite verificar imediatamente se uma função ou estrutura de dados produz resultados esperados. 

Os testes realizados confirmaram o funcionamento correto da estrutura MinStack. No teste manual as operações Min() e Top() retornaram os resultados esperados após as inserções e remoções de elementos.
Nos teste unitários todos os resultados retornaram com sucesso, comprovando que o MinStack mantém complecidade O(1) em todas as operações e retorna corretamente o menor elemento em qualquer estado da pilha.
 