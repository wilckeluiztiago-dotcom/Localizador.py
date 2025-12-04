import numpy as np
from scipy.sparse import diags, linalg
import scipy.sparse as sparse

class OperadorAlmostMathieu:
    """
    Implementa o Operador Almost Mathieu (H), um operador de Schrödinger discreto quase-periódico.
    
    O operador atua em l^2(Z) definido por:
    (H u)_n = u_{n+1} + u_{n-1} + 2 * lambda * cos(2 * pi * (alpha * n + theta)) * u_n
    
    Parâmetros:
    - L (int): Tamanho do sistema (número de sítios).
    - alpha (float): Frequência (frequentemente irracional, e.g., Razão Áurea).
    - theta (float): Fase.
    - lambd (float): Parâmetro de acoplamento/desordem.
    """
    
    def __init__(self, L, alpha, theta, lambd):
        self.L = L
        self.alpha = alpha
        self.theta = theta
        self.lambd = lambd
        self.hamiltoniano = None
        self.autovalores = None
        self.autovetores = None

    def construir_hamiltoniano(self):
        """
        Constrói a matriz esparsa representando o Hamiltoniano.
        """
        # Termos fora da diagonal (Hopping)
        # u_{n+1} + u_{n-1}
        # Em condições de contorno periódicas, conecta 0 e L-1
        diagonais = [np.ones(self.L-1), np.ones(self.L-1), np.ones(1), np.ones(1)]
        offsets = [1, -1, self.L-1, -(self.L-1)]
        
        # Termo Potencial (Diagonal)
        # V_n = 2 * lambda * cos(2 * pi * (alpha * n + theta))
        n = np.arange(self.L)
        potencial = 2 * self.lambd * np.cos(2 * np.pi * (self.alpha * n + self.theta))
        
        diagonais.append(potencial)
        offsets.append(0)
        
        # Cria a matriz esparsa
        # Nota: Para condições de contorno abertas, remova os termos de borda (offsets L-1 e -(L-1))
        # Aqui usaremos Periódicas para melhor aproximação espectral
        self.hamiltoniano = diags(diagonais, offsets, shape=(self.L, self.L), format='csc')
        
    def diagonalizar(self):
        """
        Calcula todos os autovalores e autovetores do Hamiltoniano.
        Retorna: (autovalores, autovetores)
        """
        if self.hamiltoniano is None:
            self.construir_hamiltoniano()
            
        # Para matrizes densas ou pequenas, eigh é eficiente. 
        # Para muito grandes, usaríamos eigsh do scipy.sparse.linalg, mas queremos todo o espectro aqui.
        # Convertendo para denso para usar eigh (simétrico/hermitiano)
        H_denso = self.hamiltoniano.toarray()
        self.autovalores, self.autovetores = np.linalg.eigh(H_denso)
        
        return self.autovalores, self.autovetores

    def calcular_ipr(self):
        """
        Calcula a Razão de Participação Inversa (Inverse Participation Ratio - IPR) para cada autovetor.
        IPR = sum(|psi_n|^4) / (sum(|psi_n|^2))^2
        Para estados normalizados, denominador é 1.
        
        IPR ~ 1/L -> Estendido
        IPR ~ O(1) -> Localizado
        """
        if self.autovetores is None:
            self.diagonalizar()
            
        # Autovetores retornados por eigh já são normalizados
        # autovetores[:, i] é o i-ésimo autovetor
        ipr = np.sum(np.abs(self.autovetores)**4, axis=0)
        return ipr

def calcular_lyapunov_cocycle(E, alpha, lambd, iteracoes=10000):
    """
    Calcula o expoente de Lyapunov usando a iteração de cocycles de matrizes de transferência.
    
    M_n(E) = [[E - V_n, -1],
              [1,        0]]
              
    Onde V_n = 2 * lambda * cos(2 * pi * alpha * n)
    
    L(E) = lim (1/N) * log || M_N ... M_1 ||
    """
    import numpy as np
    
    vec = np.random.rand(2)
    vec = vec / np.linalg.norm(vec)
    
    log_norm_sum = 0.0
    
    # Pré-cálculo de constantes
    dois_pi_alpha = 2 * np.pi * alpha
    
    for n in range(1, iteracoes + 1):
        V_n = 2 * lambd * np.cos(dois_pi_alpha * n)
        
        # Aplicação da matriz M_n ao vetor
        # M_n = [[E - V_n, -1], [1, 0]]
        # [x_new] = [ (E - V_n)*x - y ]
        # [y_new] = [ x ]
        
        x_new = (E - V_n) * vec[0] - vec[1]
        y_new = vec[0]
        
        vec = np.array([x_new, y_new])
        
        norm = np.linalg.norm(vec)
        vec = vec / norm
        
        log_norm_sum += np.log(norm)
        
    return log_norm_sum / iteracoes

def calcular_lyapunov_analitico(lambd):
    """
    Fórmula para o expoente de Lyapunov no espectro para o modelo Almost Mathieu.
    L(E) = max(0, log(lambda)) para E no espectro.
    """
    return max(0, np.log(abs(lambd))) if lambd != 0 else 0
