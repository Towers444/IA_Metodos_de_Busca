# 🧭 Algoritmos de Busca em Labirintos – BFS, DFS e A* (com heurísticas)

Este projeto apresenta a implementação e comparação de três algoritmos clássicos de busca utilizados em Inteligência Artificial: **BFS**, **DFS** e **A\***. A aplicação utiliza **Python + Pygame** para gerar labirintos aleatórios e visualizar em tempo real o funcionamento de cada algoritmo, destacando seu desempenho e o caminho encontrado.

---

## 🚀 Funcionalidades

- Geração automática de labirintos aleatórios  
- Visualização gráfica do processo de busca  
- Implementação dos algoritmos:
  - **BFS** (Busca em Largura)  
  - **DFS** (Busca em Profundidade)  
  - **A\*** com três heurísticas:
    - Distância de **Manhattan**
    - Distância **Euclidiana**
    - Distância de **Chebyshev**
- Medição de métricas:
  - Tempo de execução  
  - Nós visitados  
  - Tamanho do caminho final  

---

## 🎮 Controles

| Tecla | Função |
|------|--------|
| **B** | Executa o BFS |
| **D** | Executa o DFS |
| **A** | Executa o A\* |
| **1 / 2 / 3** | Selecionam heurísticas do A\* (Manhattan / Euclidiana / Chebyshev) |
| **R** | Gera um novo labirinto |
| **ESC** | Encerra o programa |

---

## 📊 Objetivo do Projeto

O objetivo é analisar e comparar o comportamento dos algoritmos de busca em diferentes cenários, observando:

- Velocidade para encontrar a solução  
- Quantidade de nós explorados  
- Influência das heurísticas no desempenho do A\*  
- Diferenças nos caminhos encontrados  

Este estudo permite compreender, na prática, as diferenças entre estratégias de busca informada e não informada.

## 📦 Instalação

Antes de executar o projeto, certifique-se de instalar o **Pygame**.  
Você pode instalar usando:

```bash
pip install pygame
