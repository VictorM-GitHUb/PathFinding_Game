import random
from collections import deque
import time
import heapq

# ================= MOVIMENTOS =================
def move_up(board, position):
    row, col = position
    if row > 0 and board[row-1][col] != '|':
        return (row-1, col)
    return position
 
def move_down(board, position):
    row, col = position
    if row < len(board)-1 and board[row+1][col] != '|':
        return (row+1, col)
    return position

def move_left(board, position):
    row, col = position
    if col > 0 and board[row][col-1] != '|':
        return (row, col-1)
    return position

def move_right(board, position):
    row, col = position
    if col < len(board[0])-1 and board[row][col+1] != '|':
        return (row, col+1)
    return position

# ================= ATUALIZA TABULEIRO =================
def update_board(board, old_pos, new_pos, end):
    r1, c1 = old_pos
    r2, c2 = new_pos

    # limpa posição antiga
    if old_pos != end:
        board[r1][c1] = '.'

    # coloca V na nova posição
    if new_pos != end:
        board[r2][c2] = 'V'

# ================= PRINT =================
def print_board(board):
    for row in board:
        print(' '.join(row))

# ================= BFS =================
def bfs(board, start, end):
    explored = 0
    invalid = 0

    queue = deque([(start, [])])
    visited = set([start])

    while queue:
        position, path = queue.popleft()
        explored += 1

        if position == end:
            return path, explored, invalid

        row, col = position
        for dr, dc, move in [(-1,0,'W'), (1,0,'S'), (0,-1,'A'), (0,1,'D')]:
            nr, nc = row + dr, col + dc

            if not (0 <= nr < len(board) and 0 <= nc < len(board[0])):
                invalid += 1
                continue

            if board[nr][nc] == '|':
                invalid += 1
                continue

            new_pos = (nr, nc)

            if new_pos not in visited:
                visited.add(new_pos)
                queue.append((new_pos, path + [move]))

    return None, explored, invalid

# ================= DFS =================
def dfs(board, start, end):
    explored = 0
    invalid = 0

    stack = [(start, [])]
    visited = set([start])

    while stack:
        position, path = stack.pop()
        explored += 1

        if position == end:
            return path, explored, invalid

        row, col = position

        for dr, dc, move in [(-1,0,'W'), (1,0,'S'), (0,-1,'A'), (0,1,'D')]:
            nr, nc = row + dr, col + dc

            if not (0 <= nr < len(board) and 0 <= nc < len(board[0])):
                invalid += 1
                continue

            if board[nr][nc] == '|':
                invalid += 1
                continue

            new_pos = (nr, nc)

            if new_pos not in visited:
                visited.add(new_pos)
                stack.append((new_pos, path + [move]))

    return None, explored, invalid

# ================= HEURÍSTICA =================
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ================= A* =================
def astar(board, start, end):
    explored = 0
    invalid = 0

    open_list = []
    heapq.heappush(open_list, (0, start, []))
    visited = set()

    while open_list:
        _, position, path = heapq.heappop(open_list)
        explored += 1

        if position == end:
            return path, explored, invalid

        if position in visited:
            continue

        visited.add(position)

        row, col = position
        for dr, dc, move in [(-1,0,'W'), (1,0,'S'), (0,-1,'A'), (0,1,'D')]:
            nr, nc = row + dr, col + dc

            if not (0 <= nr < len(board) and 0 <= nc < len(board[0])):
                invalid += 1
                continue

            if board[nr][nc] == '|':
                invalid += 1
                continue

            new_pos = (nr, nc)

            if new_pos not in visited:
                cost = len(path) + 1 + heuristic(new_pos, end)
                heapq.heappush(open_list, (cost, new_pos, path + [move]))

    return None, explored, invalid

# ================= SOLVER =================
def solve_game(board, start, end):
    method = input("Qual método quer usar (bfs, dfs, astar): ").lower()

    if method == "bfs":
        path, explored, invalid = bfs(board, start, end)
    elif method == "dfs":
        path, explored, invalid = dfs(board, start, end)
    elif method == "astar":
        path, explored, invalid = astar(board, start, end)
    else:
        print("Método inválido.")
        return

    if path is None:
        print("Não foi possível encontrar solução.")
        return

    print("\nResolvendo...\n")
    time.sleep(1)

    for move in path:
        old_pos = start

        if move == 'W':
            start = move_up(board, start)
        elif move == 'S':
            start = move_down(board, start)
        elif move == 'A':
            start = move_left(board, start)
        elif move == 'D':
            start = move_right(board, start)

        update_board(board, old_pos, start, end)

        print_board(board)
        print("\n")
        time.sleep(0.3)

    print("\nResultado:")
    print(f"Movimentos reais: {len(path)}")
    print(f"Nós explorados: {explored}")
    print(f"Tentativas inválidas: {invalid}")

# ================= JOGO =================
def main_game():
    def create_board(size):
        return [['.' for _ in range(size)] for _ in range(size)]
    
    def place_obstacles(board, num):
        for _ in range(num):
            while True:
                r = random.randint(0, len(board)-1)
                c = random.randint(0, len(board)-1)
                if board[r][c] == '.':
                    board[r][c] = '|'
                    break

    size = int(input("Tamanho do tabuleiro: "))
    board = create_board(size)

    start = (0,0)
    end = (size-1, size-1)

    board[start[0]][start[1]] = 'V'
    board[end[0]][end[1]] = 'O'

    place_obstacles(board, size)

    print_board(board)

    if input("Resolver automaticamente? (S/N): ").upper() == 'S':
        solve_game(board, start, end)

main_game()