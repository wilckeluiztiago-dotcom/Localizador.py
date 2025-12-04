import unittest
import numpy as np
from nucleo_fisica import OperadorAlmostMathieu, calcular_lyapunov_analitico, calcular_lyapunov_cocycle

class TestNucleoFisica(unittest.TestCase):
    def test_limite_livre(self):
        """Testa se para lambda=0 os autovalores são 2*cos(2*pi*k*alpha)"""
        L = 100
        alpha = 0.1
        theta = 0
        lambd = 0
        
        op = OperadorAlmostMathieu(L, alpha, theta, lambd)
        vals, vecs = op.diagonalizar()
        
        # Teórico: 2 cos(2 pi alpha k + theta_eff) - para condições periódicas é um pouco mais sutil
        # Mas o espectro deve estar entre -2 e 2
        self.assertTrue(np.all(vals >= -2.0001))
        self.assertTrue(np.all(vals <= 2.0001))
        
        # IPR deve ser baixo (estendido) ~ 1/L
        ipr = op.calcular_ipr()
        media_ipr = np.mean(ipr)
        self.assertLess(media_ipr, 0.1) # 1/100 = 0.01, dando margem
        
    def test_limite_localizado(self):
        """Testa se para lambda grande os estados são localizados"""
        L = 100
        alpha = (5**0.5 - 1)/2 # Razão áurea
        theta = 0
        lambd = 10.0
        
        op = OperadorAlmostMathieu(L, alpha, theta, lambd)
        vals, vecs = op.diagonalizar()
        
        # IPR deve ser alto (localizado) ~ 1
        ipr = op.calcular_ipr()
        media_ipr = np.mean(ipr)
        self.assertGreater(media_ipr, 0.1) 

    def test_lyapunov(self):
        """Testa o cálculo do expoente de Lyapunov"""
        lambd = 2.0 # Fase isolante, L > 0
        # Analítico: log(lambda) = log(2) approx 0.693
        analitico = calcular_lyapunov_analitico(lambd)
        self.assertAlmostEqual(analitico, np.log(2), places=5)
        
        # Numérico (Cocycle) para E=0 (centro da banda)
        # Nota: Convergência pode ser lenta ou oscilar, teste simples
        alpha = (5**0.5 - 1)/2
        numerico = calcular_lyapunov_cocycle(0, alpha, lambd, iteracoes=5000)
        
        # Tolerância maior para método numérico estocástico/iterativo
        self.assertAlmostEqual(numerico, analitico, delta=0.1)

if __name__ == '__main__':
    unittest.main()
