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
    
    
#Criando a arvore.
arvore = BST()
    
# Inserindo elementos
#nos = [10, 5, 15, 3, 7, 12, 20]
#nos = [19, 6, 13, 8, 4, 17, 23]
#nos = [4, 6, 9, 11, 17, 19, 27]
nos = [24, 22, 20, 13, 11, 10, 7]
    
for chave in nos:
    novo_no = No(chave)
    arvore.inserir(novo_no)
        
# Testando as funções
print("Busca recursiva (7):", arvore.busca_recursiva(arvore.raiz, 7).chave)
print("Busca iterativa (24):", arvore.busca_iterativa(arvore.raiz, 24).chave)
print("Mínimo:", arvore.minimo(arvore.raiz).chave)
print("Máximo:", arvore.maximo(arvore.raiz).chave)
print("Sucessor de 11:", arvore.sucessor(arvore.busca_recursiva(arvore.raiz, 11)).chave)
print("In-order:", arvore.inorder(arvore.raiz))
   