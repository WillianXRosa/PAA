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
        self.inicio = None
    
    def  busca_list_sent(L,k):        
        x = L.inicio
        while x is not None and x.chave != k:
            x = x.proximo
            
        return x
    
    def insercao_list_sent(L,x):
        x.proximo = L.inicio
        x.anterior = None
        if L.inicio is not None:
            L.inicio.anterior = x
        
        L.inicio = x
            
    def remove_list_sent(L,x):
        if x.anterior is not None:
            x.anterior.proximo = x.proximo
            
        else:
            L.inicio = x.proximo
            
        if x.proximo is not None:
            x.proximo.anterior = x.anterior