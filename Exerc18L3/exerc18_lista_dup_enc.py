"""
PAA - Projeto de Análise de Algoritmo
Professor: Dr Rodrigo Cesar
Dissente: Willian Xavier Rosa
"""
class No:
    
    def __init__(self, chave):
        self.chave = chave
        self.proximo = None
        self.anterior = None
        
class  DoublyLinkedList:
    
    def __init__(self):    
        # A sentinela nil aponta para si mesma no início    
        self.nil = No(None)
        self.nil.proximo = self.nil
        self.nil.anterior = self.nil
        
    def busca(self, k):
        # A busca é realizada a partir do primeiro nó real (nil. proximo)
        x = self.nil.proximo
        while x != self.nil and x.chave != k:
            x = x.proximo
        
        return x if x != self.nil else None # Retorna não se não encontrar          
     
    def insercao(self,x):
        # Inserção realizada no início após o sentinela
        x.proximo = self.nil.proximo
        x.anterior = self.nil
        self.nil.proximo.anterior = x
        self.nil.proximo = x
      
    def remocao(self,x):
        # Removendo o nó x dado o ponteiro
        x.anterior.proximo = x.proximo
        x.proximo.anterior = x.anterior
          
            
        
        
        
        
    