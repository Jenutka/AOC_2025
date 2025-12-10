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
        position = (start + move) % 100
        zero_times = (start + move) // 100

    elif direction == "L":
        position = (start - move) % 100
        if (start - move) > 0:
            zero_times = 0
        elif (start - move) == 0:
            zero_times = 1
        else:
            if start == 0:
                zero_times = (abs(start - move)) // 100
            else:
                zero_times = (abs(start - move)) // 100 + 1
    else:
        position = None
        zero_times = 0

    return position, zero_times


for move in moves:
    direction = move[0]
    act_move = int(move[1])
    position, zero_times = rotate(start, direction=direction, move=act_move)
    start = position
    count += zero_times


print(count)
