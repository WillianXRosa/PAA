"""
PAA - Projeto de Análise de Algoritmo
Professor: Dr Rodrigo Cesar
Dissente: Willian Xavier Rosa
"""

import unittest
from exerc17_pilha_minstack import MinStack

class TestMinStack(unittest.TestCase):
    
    def test_minimo(self):
        
        s = MinStack() # (5,3,7,9,6,8 / 5,2,2,9,6,8 / 9,8,6,2,7,3)
        s.push(9)
        s.push(8)
        s.push(6)
        s.push(2)
        s.push(7)
        s.push(3)
        
        self.assertEqual(s.min(),2)
    
    def test_top(self):
        
        s = MinStack()
        s.push(8)
        s.push(6)
        
        self.assertEqual(s.top(), 6)
    
    def test_pop(self):
        
        s = MinStack()
        s.push(5)
        s.push(3)
        
        s.pop()
        
        self.assertEqual(s.top(), 5)
        
if __name__ == "__main__":
    unittest.main()
        
        
        