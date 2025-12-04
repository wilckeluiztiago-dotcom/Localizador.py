# Simulador de Localização de Anderson - Artur Avila

**Autor:** Luiz Tiago Wilcke  
**Versão:** 1.0.0

## Visão Geral

Este software é um simulador científico desenvolvido em Python para estudar o fenômeno da **Localização de Anderson** em materiais quase-periódicos, com foco no **Operador Almost Mathieu**. O projeto incorpora conceitos da Teoria Espectral Global desenvolvida pelo matemático brasileiro **Artur Avila** (Medalha Fields).

O simulador permite visualizar a transição de fase metal-isolante, a estrutura fractal do espectro (Borboleta de Hofstadter) e o comportamento dos autovetores (estendidos vs. localizados).

## Funcionalidades

*   **Cálculo Espectral**: Diagonalização exata do Hamiltoniano Almost Mathieu.
*   **Visualização Interativa**:
    *   Densidade de Estados (DOS).
    *   Autovetores (Probabilidade $|\psi_n|^2$).
    *   Diagrama de Fase (Espectro vs Desordem).
*   **Teoria Integrada**: Explicação das equações e resultados teóricos de Avila (Fórmula de Lyapunov).
*   **Interface Gráfica**: Controle em tempo real dos parâmetros $\lambda$ (desordem), $\alpha$ (frequência) e $\theta$ (fase).

## Requisitos

*   Python 3.8+
*   Bibliotecas (instaladas via `venv`):
    *   `numpy`
    *   `scipy`
    *   `matplotlib`
    *   `Pillow`

## Instalação

Recomenda-se o uso de um ambiente virtual para evitar conflitos com o sistema.

1.  Clone o repositório ou baixe os arquivos.
2.  Crie e ative um ambiente virtual:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # No Linux/Mac
    ```
3.  Instale as dependências:
    ```bash
    pip install numpy scipy matplotlib Pillow
    ```

## Como Usar

Com o ambiente virtual ativado, execute:

```bash
python main.py
```

### Parâmetros do Modelo

*   **Tamanho (L)**: Número de sítios da rede (tamanho da matriz).
*   **Frequência ($\alpha$)**: Frequência do potencial quase-periódico. Valores irracionais (como a Razão Áurea $\approx 0.618$) geram quase-periodicidade.
*   **Fase ($\theta$)**: Fase do potencial.
*   **Desordem ($\lambda$)**: Parâmetro de acoplamento.
    *   $\lambda < 1$: Fase Metálica (Estados Estendidos).
    *   $\lambda > 1$: Fase Isolante (Localização de Anderson).
    *   $\lambda = 1$: Ponto Crítico.

## Estrutura do Código

*   `main.py`: Ponto de entrada.
*   `nucleo_fisica.py`: Implementação do Hamiltoniano e cálculos físicos.
*   `interface.py`: Interface gráfica (GUI) com Tkinter.
*   `visualizacao.py`: Funções de plotagem com Matplotlib.
*   `test_fisica.py`: Testes unitários.

## Referências

*   Avila, A. "Global theory of one-frequency Schrödinger operators". *Acta Mathematica*, 2015.
*   Hofstadter, D. R. "Energy levels and wave functions of Bloch electrons in rational and irrational magnetic fields". *Phys. Rev. B*, 1976.
