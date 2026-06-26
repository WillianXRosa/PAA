"""
PAA - Projeto de Análise de Algoritmo
Professor: Dr Rodrigo Cesar
Dissente: Willian Xavier Rosa
"""

class No:
    def __init__(self, chave):
        self.chave = chave
        self.pai = None
        self.esquerda = None
        self.direita = None

class BST:
    def __init__(self):
        self.raiz = None  

    
    def busca_recursiva(self, x, k):
        if x is None or k == x.chave:
            return x
        if k < x.chave:
            return self.busca_recursiva(x.esquerda, k)
        else:
            return self.busca_recursiva(x.direita, k)

   
    def busca_iterativa(self, x, k):
        while x is not None and k != x.chave:
            if k < x.chave:
                x = x.esquerda
            else:
                x = x.direita
        return x

    
    def minimo(self, x):
        while x.esquerda is not None:
            x = x.esquerda
        return x

   
    def maximo(self, x):
        while x.direita is not None:
            x = x.direita
        return x

    
    def sucessor(self, x):
        if x.direita is not None:
            return self.minimo(x.direita)
        y = x.pai
        while y is not None and x == y.direita:
            x = y
            y = y.pai
        return y

    
    def inserir(self, z):
        y = None
        x = self.raiz

        while x is not None:
            y = x
            if z.chave < x.chave:
                x = x.esquerda
            else:
                x = x.direita

        z.pai = y

        if y is None:
            self.raiz = z  # Árvore estava vazia
        elif z.chave < y.chave:
            y.esquerda = z
        else:
            y.direita = z

    # Retorna lista ordenada
    def inorder(self, x, lista=None):
        if lista is None:
            lista = []
        if x is not None:
            self.inorder(x.esquerda, lista)
            lista.append(x.chave)
            self.inorder(x.direita, lista)
        return lista
    
    
    def transplant(self, u, v):
        # substituição da árvore enraizada em u pela árvore enraizada em v   
        if u.pai is None:         # a raiz é u
            self.raiz = v 
        
        elif u == u.pai.esquerda: # o filho esquerdo é u
            u.pai.esquerda = v
        
        else:                     # o filho direito é u
            u.pai.direita = v
            
        if v is not None:         # Atualiza o pai v, se v não for none
            v.pai = u.pai
            
            
    def delete(self, z): # removendo o nó z da árvore
        if z.esquerda is None:              # sem filho esquerda(0 ou 1 filho)
            self.transplant(z, z.direita)  
            
        elif z.direita is None:             # sem filho esquerda(1 filho)
            self.transplant(z, z.esquerda)
        
        else:                               # dois filhos
            y = self.minimu(z.direita)      # sucessor z menor à direita
            
            if y.pai != z:                  # se y não for o filho direto de z
                self.transplant(z,z.direita)# transplantando o y para a direita
                y.direita = z.direita
                y.direita.pai = y



arvore = BST()

for chave in [10, 5, 15, 3, 7, 12, 20]:
    arvore.inserir(No(chave))
    
print("Antes:", arvore.inorder(arvore.raiz)) 

no_remover = arvore.busca_recursiva(arvore.raiz, 3)
arvore.delete(no_remover)

print("Depois:", arvore.inorder(arvore.raiz)) 
