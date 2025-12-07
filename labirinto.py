# Métodos de Busca
# Author: João Pedro Torres
# Data: 07/12/2025

import pygame
import random
import heapq
import math
import time
from collections import deque

# ===============================
# CONFIGURAÇÕES
# ===============================

pygame.font.init()

LARGURA = 600
ALTURA = 600
ALTURA_TELA = ALTURA + 50 
TAM_CEL = 10

LINHAS = ALTURA // TAM_CEL
COLS = LARGURA // TAM_CEL

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
CINZA = (180, 180, 180)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)

FONTE = pygame.font.SysFont("arial", 16)

nos_visitados = 0
tempo_execucao = 0.0
heuristica_atual = "manhattan"  # Opções: "manhattan", "euclidiana", "chebyshev"

# ===============================
# GERAÇÃO DO LABIRINTO
# ===============================

def gerar_labirinto():
    lab = [[1 for _ in range(COLS)] for _ in range(LINHAS)]

    def dfs(x, y):
        lab[y][x] = 0
        direcoes = [(1,0), (-1,0), (0,1), (0,-1)]
        random.shuffle(direcoes)

        for dx, dy in direcoes:
            nx, ny = x + dx*2, y + dy*2
            if 0 <= nx < COLS and 0 <= ny < LINHAS and lab[ny][nx] == 1:
                lab[y + dy][x + dx] = 0
                dfs(nx, ny)

    dfs(0, 0)
    return lab

def adicionar_loops(lab, quantidade=200):
    for _ in range(quantidade):
        x = random.randint(1, COLS - 2)
        y = random.randint(1, LINHAS - 2)
        lab[y][x] = 0

def escolher_inicio_fim(lab):
    inicio = (0, 0)
    fim = (COLS - 1, LINHAS - 1)

    if lab[fim[1]][fim[0]] == 1:
        for y in range(LINHAS - 1, -1, -1):
            for x in range(COLS - 1, -1, -1):
                if lab[y][x] == 0:
                    return inicio, (x, y)

    return inicio, fim


# ===============================
# BFS
# ===============================

def bfs(lab, inicio, fim):
    global nos_visitados, tempo_execucao

    t0 = time.time()

    fila = deque([inicio])
    visitado = set([inicio])
    pai = {inicio: None}

    nos_visitados = 1

    while fila:
        x, y = fila.popleft()

        if (x, y) == fim:
            tempo_execucao = time.time() - t0
            return reconstruir_caminho(pai, fim)

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < COLS and 0 <= ny < LINHAS:
                if lab[ny][nx] == 0 and (nx, ny) not in visitado:
                    visitado.add((nx, ny))
                    pai[(nx, ny)] = (x, y)
                    fila.append((nx, ny))
                    nos_visitados += 1

    tempo_execucao = time.time() - t0
    return None


# ===============================
# DFS
# ===============================

def dfs(lab, inicio, fim):
    global nos_visitados, tempo_execucao

    t0 = time.time()
    stack = [(inicio, [inicio])]
    visitados = set()

    nos_visitados = 0

    while stack:
        atual, caminho = stack.pop()

        if atual in visitados:
            continue
        visitados.add(atual)
        nos_visitados += 1

        if atual == fim:
            tempo_execucao = time.time() - t0
            return caminho

        x, y = atual
        vizinhos = [(x+1,y), (x-1,y), (x,y+1), (x,y-1)]

        for vx, vy in vizinhos:
            if 0 <= vx < COLS and 0 <= vy < LINHAS:
                if lab[vy][vx] == 0 and (vx,vy) not in visitados:
                    stack.append(((vx,vy), caminho + [(vx,vy)]))

    tempo_execucao = time.time() - t0
    return None

def h(a, b):
    (x1, y1) = a
    (x2, y2) = b
    dx = abs(x1 - x2)
    dy = abs(y1 - y2)

    if heuristica_atual == "manhattan":
        return dx + dy

    elif heuristica_atual == "euclidiana":
        return math.sqrt(dx*dx + dy*dy)

    elif heuristica_atual == "chebyshev":
        return max(dx, dy)

    return dx + dy  

def a_estrela(lab, inicio, fim):
    global nos_visitados, tempo_exec, caminho_global

    aberta = []
    heapq.heappush(aberta, (0, inicio))

    pai = {inicio: None}
    g_score = {inicio: 0}

    nos_visitados = 0  

    inicio_tempo = time.time()

    while aberta:
        _, atual = heapq.heappop(aberta)
        nos_visitados += 1

        if atual == fim:
            tempo_exec = (time.time() - inicio_tempo) * 1000
            caminho_global = reconstruir_caminho(pai, fim)
            return caminho_global

        x, y = atual
        vizinhos = [
            (x+1, y),
            (x-1, y),
            (x, y+1),
            (x, y-1),
        ]

        for nx, ny in vizinhos:
            if 0 <= nx < COLS and 0 <= ny < LINHAS:
                if lab[ny][nx] == 0:

                    novo_g = g_score[atual] + 1

                    if (nx, ny) not in g_score or novo_g < g_score[(nx, ny)]:
                        g_score[(nx, ny)] = novo_g
                        f = novo_g + h((nx, ny), fim)
                        heapq.heappush(aberta, (f, (nx, ny)))
                        pai[(nx, ny)] = atual

    tempo_exec = (time.time() - inicio_tempo) * 1000
    caminho_global = None
    return None

def reconstruir_caminho(pai, fim):
    caminho = []
    atual = fim
    while atual is not None:
        caminho.append(atual)
        atual = pai[atual]
    caminho.reverse()
    return caminho


# ===============================
# DESENHO
# ===============================

def desenhar_labirinto(tela, lab, inicio, fim):
    offset_y = 50 # deslocamento para baixo para a barra de botões

    for y in range(LINHAS):
        for x in range(COLS):
            cor = PRETO if lab[y][x] == 1 else BRANCO
            pygame.draw.rect(tela, cor, (x*TAM_CEL, y*TAM_CEL + offset_y, TAM_CEL, TAM_CEL))

    pygame.draw.rect(tela, VERDE, (inicio[0]*TAM_CEL, inicio[1]*TAM_CEL + offset_y, TAM_CEL, TAM_CEL))
    pygame.draw.rect(tela, VERMELHO, (fim[0]*TAM_CEL, fim[1]*TAM_CEL + offset_y, TAM_CEL, TAM_CEL))



def desenhar_caminho(tela, caminho):
    offset_y = 50

    if caminho and len(caminho) > 2:
        caminho = caminho[1:-1]

    for (x, y) in caminho:
        pygame.draw.rect(tela, AZUL, (x*TAM_CEL, y*TAM_CEL + offset_y, TAM_CEL, TAM_CEL))


def desenhar_botoes(tela):
    # barra de fundo
    pygame.draw.rect(tela, (30, 30, 30), (0, 0, LARGURA, 50))

    # botão BFS
    pygame.draw.rect(tela, (70, 130, 180), (10, 10, 150, 30))
    tela.blit(FONTE.render("Tecla B - BFS", True, (255, 255, 255)), (25, 15))

    # botão DFS
    pygame.draw.rect(tela, (180, 70, 70), (180, 10, 150, 30))
    tela.blit(FONTE.render("Tecla D - DFS", True, (255, 255, 255)), (195, 15))

    # botão A*
    pygame.draw.rect(tela, (70, 180, 70), (350, 10, 150, 30))
    tela.blit(FONTE.render("Tecla A (1,2,3) - A*", True, (255, 255, 255)), (360, 15))



def desenhar_estatisticas(tela, algoritmo):

    global heuristica_atual
    global nos_visitados, tempo_exec, caminho_global

    pygame.draw.rect(tela, (40, 40, 40), (LARGURA, 0, 200, ALTURA_TELA))

    fonte = pygame.font.SysFont("arial", 20)

    tela.blit(fonte.render("Algoritmo:", True, BRANCO), (LARGURA + 20, 20))
    tela.blit(fonte.render(f"{algoritmo}", True, (0, 200, 255)), (LARGURA + 20, 50))

    tela.blit(fonte.render("Nós visitados:", True, BRANCO), (LARGURA + 20, 100))
    tela.blit(fonte.render(str(nos_visitados), True, BRANCO), (LARGURA + 20, 130))

    tela.blit(fonte.render("Tempo (ms):", True, BRANCO), (LARGURA + 20, 180))
    tela.blit(fonte.render(f"{tempo_exec:.4f}", True, BRANCO), (LARGURA + 20, 210))

    tamanho_caminho = len(caminho_global) if caminho_global else 0

    tela.blit(fonte.render("Tamanho caminho:", True, BRANCO), (LARGURA + 20, 260))
    tela.blit(fonte.render(str(tamanho_caminho), True, BRANCO), (LARGURA + 20, 290))

    if algoritmo == "A*":
        tela.blit(fonte.render("Heurística:", True, BRANCO), (LARGURA + 20, 340))
        tela.blit(fonte.render(heuristica_atual, True, (200, 200, 0)), (LARGURA + 20, 370))



def executar_algoritmo(nome, lab, inicio, fim):
    global caminho_global, nos_visitados, tempo_exec

    inicio_t = time.time()

    if nome == "BFS":
        caminho_global = bfs(lab, inicio, fim)
    elif nome == "DFS":
        caminho_global = dfs(lab, inicio, fim)
    else:
        caminho_global = a_estrela(lab, inicio, fim)

    tempo_exec = time.time() - inicio_t


# ===============================
# LOOP PRINCIPAL
# ===============================

def main():
    pygame.init()
    tela = pygame.display.set_mode((LARGURA + 200, ALTURA_TELA))
    pygame.display.set_caption("Busca em Labirinto - BFS / DFS / A*")

    fonte = pygame.font.SysFont("arial", 20)
    global heuristica_atual

    # ----------- GERAR LABIRINTO -----------
    labirinto = gerar_labirinto()
    adicionar_loops(labirinto, quantidade=300)

    inicio = (1, 1)
    fim = (COLS - 2, LINHAS - 2)

    algoritmo_atual = "BFS"

    # ----------- INICIALIZA PRIMEIRO ALGORITMO -----------
    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)

    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            if evento.type == pygame.KEYDOWN:

                # Troca de algoritmo
                if evento.key == pygame.K_b:
                    algoritmo_atual = "BFS"
                    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)

                elif evento.key == pygame.K_d:
                    algoritmo_atual = "DFS"
                    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)

                elif evento.key == pygame.K_a:
                    algoritmo_atual = "A*"
                    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)

                # Troca de heurística
                elif evento.key == pygame.K_1:
                    heuristica_atual = "manhattan"
                    algoritmo_atual = "A*"
                    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)

                elif evento.key == pygame.K_2:
                    heuristica_atual = "euclidiana"
                    algoritmo_atual = "A*"
                    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)

                elif evento.key == pygame.K_3:
                    heuristica_atual = "chebyshev"
                    algoritmo_atual = "A*"
                    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)

                # Reset do labirinto
                elif evento.key == pygame.K_r:
                    labirinto = gerar_labirinto()
                    adicionar_loops(labirinto, quantidade=300)
                    executar_algoritmo(algoritmo_atual, labirinto, inicio, fim)


        # ----------- DESENHO PRINCIPAL -----------
        desenhar_labirinto(tela, labirinto, inicio, fim)
        desenhar_caminho(tela, caminho_global)
        desenhar_botoes(tela)
        desenhar_estatisticas(tela, algoritmo_atual)

        pygame.display.flip()
        pygame.time.delay(30)

    pygame.quit()

if __name__ == "__main__":
    main()
