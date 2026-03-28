#!/usr/bin/env python3
"""minimax_ttt - Tic-tac-toe with minimax AI."""
import sys

def show(board):
    for i in range(3):
        row = ' | '.join(board[i*3+j] or str(i*3+j+1) for j in range(3))
        print(f"  {row}")
        if i < 2: print("  ---------")

def winner(b):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,c,d in lines:
        if b[a] and b[a]==b[c]==b[d]: return b[a]
    return None

def minimax(b, is_max, alpha=-10, beta=10):
    w = winner(b)
    if w == 'O': return 1
    if w == 'X': return -1
    if all(b): return 0
    if is_max:
        best = -10
        for i in range(9):
            if not b[i]:
                b[i] = 'O'
                best = max(best, minimax(b, False, alpha, beta))
                b[i] = None
                alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    else:
        best = 10
        for i in range(9):
            if not b[i]:
                b[i] = 'X'
                best = min(best, minimax(b, True, alpha, beta))
                b[i] = None
                beta = min(beta, best)
                if beta <= alpha: break
        return best

def ai_move(b):
    best_score, best_move = -10, 0
    for i in range(9):
        if not b[i]:
            b[i] = 'O'; score = minimax(b, False); b[i] = None
            if score > best_score: best_score, best_move = score, i
    return best_move

def play():
    b = [None]*9
    print("Tic-Tac-Toe (you=X, AI=O)\n"); show(b)
    while True:
        try: move = int(input("\nYour move (1-9): ")) - 1
        except: break
        if move < 0 or move > 8 or b[move]: print("Invalid!"); continue
        b[move] = 'X'
        w = winner(b)
        if w: show(b); print(f"\n{'You win!' if w=='X' else 'AI wins!'}"); return
        if all(b): show(b); print("\nDraw!"); return
        am = ai_move(b); b[am] = 'O'
        show(b)
        w = winner(b)
        if w: print(f"\n{'You win!' if w=='X' else 'AI wins!'}"); return
        if all(b): print("\nDraw!"); return

def main():
    play()

if __name__ == '__main__': main()
