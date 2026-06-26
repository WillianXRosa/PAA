<div style="text-align: justify;">

## PAA - Projeto de Análise de Algoritmo

**Professor:** Dr. Rodrigo Cesar  
**Discente:** Willian Xavier Rosa  

---



## Exercício 18 - Lista duplamente encadeada com sentinela

Após a implementação e comparação de uma Lista Duplamente Encadeada com sentinela e uma versão sem sentinela, observa-se que a utilização de um nó sentinela proporciona um código mais limpo, conciso e com menor propensão a erros.

A utilização do sentinela apresenta como principal vantagem a eliminação de três verificações condicionais (if): uma na operação de inserção e duas na remoção. Na versão sem sentinela era necessário verificar se o nó a ser inserido ou removido era o primeiro ou o último da lista, tratando casos de referências nulas (None). Já na versão com sentinela essas verificações são desnecessárias, pois o sentinela atua como um marcador fixo que sempre irá existir, pois não será removido, garantindo que todo nó válido tenha um sucessor e um predecessor, mesmo que seja a própria sentinela.

Outro ponto positivo, é que a sentinela torna as operações mais uniformes e robustas, pois elimina a necessidade de tratar exeções para listas vazias, ou para inserções e remoções no início e no fim. Reduzindo assim a complexidade cognitiva do código facilitando sua manutenção e depuração.
Em ambas implementações, as complexidades assintóticas permanecem inalteradas: List-Search executa em O(n), enquanto List-Insert e List-Delete executam em O(1).
Portanto, embora a versão sem sentinela seja funcional e amplamente utilizada, a implementação com sentinela é considerada uma forma mais elegante e segura, especialmente em cenários em que a lista sofre muitas operações de inserção e remoção.

</div>