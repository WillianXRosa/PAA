"""
PAA - Projeto de Análise de Algoritmo
Professor: Dr Rodrigo Cesar
Dissente: Willian Xavier Rosa
"""
class MinStack: 
    
    def __init__(self):
        self.stack = [] # Pilha principal
        self.min_stack = []  # Pilha de minimos
        
    
    def push(self, x):
        self.stack.append(x) # Inserindo o elemento na pilha principal
        
        # Atualizando a pilha de mínimos
        if not self.min_stack or x <= self.min_stack[-1]:
            self.min_stack.append(x)
        
        else:
            self.min_stack.append(self.min_stack[-1])
        
    def pop(self):
        if not self.stack: # Verificando se a pilha está vazia.
            raise Exception("Underflow: Pilha Vazia.")
        
        # Removendo de ambas as pilhas
        self.stack.pop()
        self.min_stack.pop()
    
    def top(self): # Faz o returno do topo sem removeção do elemento
        if not self.stack:
            raise Exception("Underflow: Pilha vazia.")
        
        return self.stack[-1]

    def min(self): # Retorna o mínimo atual
        if not self.min_stack:
            raise Exception("Underflow: Pilha vazia.")
        
        return self.min_stack[-1]
    

ms = MinStack() # (5,3,7,9,6,8 / 5,2,2,9,6,8 / 9,8,6,2,7,3)
ms.push(9)
ms.push(8)
ms.push(6)
ms.push(2)
ms.push(7)
ms.push(3)


print(ms.min())
print(ms.top())

ms.pop()
print(ms.min())

ms.pop()
print(ms.min()) 
            