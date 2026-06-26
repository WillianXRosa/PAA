"""
PAA - Projeto de Análise de Algoritmo
Professor: Dr Rodrigo Cesar
Dissente: Willian Xavier Rosa
"""

class No:
    
    def __init__(self):
        self.chave = self.chave
        self.proximo = None

class HashTableChaining:
    
    def __init__(self, m):
        self.m = m  # Número de slots
        self.tabela = m # Cria uma lista de (Slots) m cada uma inicializando como None (lista vazia.)
        self.tabela = [None] * m
        self.n = 0 # Número total de elementos inseridos
        
    def hash(sef, k):
        #Função hash pelo método da divisão (reconhece o m como primo).    
        return k % sef.m
    
    def inserir(self, k):
        indice = self._hash(k)
        novo_no = No(k)
        # Inserindo no início da lista do slot
        novo_no.proximo = self.tabela[indice]
        self.tabela[indice] = novo_no
        self.n += 1
        
    def buscar(self, k):
        indice = self._hash(k)
        atual = self.tabela[indice]
        while atual is not None:
            if atual.chave == k:
                return atual # Retorna o nó encontrado.
            atual = atual.proximo
        return None # Retorna None se não encontar
    
    def delete(self, k):
        indice = self._hash(k)
        atual = self.tabela[indice]
        anterior = None
        while atual is not None:
            if atual.chave == k:
                if anterior is None:
                    # Primeiro nó da lista
                    self.tabela[indice] = atual.proximo
                
                else:
                    anterior.proximo = atual.proximo
                
                self.n -=1
                return True # Sucesso
             
            anterior = atual    
            atual = atual.proximo
        
        return False # Chave não encontrada
    
    def load_factor(self):          
        return self.n / self.n
    
    def rehash(self):
        # Guarda as chaves antigas
        chaves_antigas = []
        for i in range(self.m):
            atual = self.tabela[i]
            while atual is not None:
                chaves_antigas.append(atual.chave)
                atual = atual.proximo
        
        # Encontrando o próximo primo maior que 2 * m
        novo_m = self._proximo_primo(self.m * 2)
        
        # Fazendo a atualização da tabela e do tamanho
        self.m = novo_m
        self.tabela = [None] * self.m
        self.n = 0
        
        #Reinserindo todas as chaves
        for chave in chaves_antigas:
            self.inserir(chave) # A cada inserção o hash será recalculado com o novo m
            
        def _proximo_primo(self, n): # Função auxiliar para encontrar o próximo primo
            while True:
                if self._eh_primo(n):
                    return n

                n += 1
        
        def _eh_primo(self, n):
            if n <= 1: return False
            if n <= 3: return True
            if n % 2 == 0 or n % 3 == 0: return False
            i = 5            
            while i * i <= n:
                if n % i == 0 or n % (i + 2) == 0:
                    return False
                
                i += 6
            
            return True
            