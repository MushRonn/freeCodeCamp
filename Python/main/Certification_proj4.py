# My 4th certification in freeCodeCamp
# Implement the Tower of Hanoi Algorithm

def hanoi_solver(n):
    rods = [list(range(n, 0, -1)), [], []]
    states = [f'{rods[0]} {rods[1]} {rods[2]}']

    def move_disks(count, source, auxiliary, destination):
        if count == 0:
            return

        move_disks(count - 1, source, destination, auxiliary)

        disk = rods[source].pop()
        rods[destination].append(disk)
        states.append(f'{rods[0]} {rods[1]} {rods[2]}')

        move_disks(count - 1, auxiliary, source, destination)

    move_disks(n, 0, 1, 2)
    return '\n'.join(states)