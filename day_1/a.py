data = open("input", "r")

moves = []

for line in data:
    direction_with_move = []
    direction_with_move.append(line.strip()[0])
    direction_with_move.append(line.strip()[1:])
    moves.append(direction_with_move)

start = 50

count = 0


def rotate(start, direction, move):
    if direction == "R":
        modulo = (start + move) % 100
        position = modulo

    elif direction == "L":
        modulo = (start - move) % 100
        position = modulo
    else:
        position = None

    return position


for move in moves:
    direction = move[0]
    act_move = int(move[1])
    position = rotate(start, direction=direction, move=act_move)
    start = position
    if position == 0:
        count += 1
    else:
        continue


print(count)
