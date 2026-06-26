"""
PAA - Projeto de Análise de Algoritmo
Professor: Dr Rodrigo Cesar
Dissente: Willian Xavier Rosa
"""

import unittest
from exerc17_pilha_minstack import MinStack

class TestMinStack2(unittest.TestCase):
    def test_sequencia_aleatoria(self):
        ms = MinStack()
        for x in [5, 3, 7, 9, 6, 8]:
            ms.push(x)
        self.assertEqual(ms.min(), 3)
        self.assertEqual(ms.top(), 8)

    def test_sequencia_com_repetidos(self):
        ms = MinStack()
        for x in [5, 2, 2, 9, 6, 8]:
            ms.push(x)
        self.assertEqual(ms.min(), 2)  
        self.assertEqual(ms.top(), 8)

    def test_sequencia_decrescente(self):
        ms = MinStack()
        for x in [9, 8, 6, 2, 3, 7]:
            ms.push(x)
        self.assertEqual(ms.min(), 2)  
        self.assertEqual(ms.top(), 7)

if __name__ == '__main__':
    unittest.main()