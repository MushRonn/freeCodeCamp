# My 4th certification in freeCodeCamp
# Implement the Tower of Hanoi Algorithm

def hanoi_solver(n):
    rods = [list(range(n, 0, -1)), [], []]
    states = [f'']