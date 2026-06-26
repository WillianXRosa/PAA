"""
PAA - Projeto de Análise de Algoritmo
Professor: Dr Rodrigo Cesar
Dissente: Willian Xavier Rosa
"""

class No:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}               # Mapeando a chave → nó
        self.head = No()              # Sentinela (mais antigo)
        self.tail = No()              # Sentinela (mais recente)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _adicionar(self, no):
        # Inserindo o nó imediatamente antes da tail (posição mais recente).
        prev = self.tail.prev
        prev.next = no
        no.prev = prev
        no.next = self.tail
        self.tail.prev = no

    def _remover(self, no):
        # Removendo um nó da lista duplamente encadeada.
        prev = no.prev
        nxt = no.next
        prev.next = nxt
        nxt.prev = prev

    def _mover_para_frente(self, no):
        # Removendo o nó e o reinserindo na frente (mais recente).
        self._remover(no)
        self._adicionar(no)

    def _remover_lru(self):
        # Removendo o nó menos recentemente usado (após a head).
        lru = self.head.next
        if lru == self.tail:  # Se a Lista está vazia (não deveria acontecer)
            return
        self._remover(lru)
        del self.cache[lru.key]

    def get(self, key):
        if key not in self.cache:
            return -1
        no = self.cache[key]
        self._mover_para_frente(no)
        return no.value

    def put(self, key, value):
        # Caso 1: Chave já existe -> atualiza e move para frente
        if key in self.cache:
            no = self.cache[key]
            no.value = value
            self._mover_para_frente(no)
            return

        # Caso 2: Chave nova -> insere
        novo = No(key, value)
        self.cache[key] = novo
        self._adicionar(novo)

        # Caso 3: Excedeu a capacidade -> remove o LRU (da frente da lista)
        if len(self.cache) > self.capacity:
            self._remover_lru()
            

           
    
            
    