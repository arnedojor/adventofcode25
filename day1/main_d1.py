# Get list of instructions
rotations = []
with open('input.txt', 'r') as file:
    for line in file:
        rotations.append(line)

count = 0
state = 50

for i in range(0,len(rotations)):
    direction = rotations[i][0]
    number = int(rotations[i][1:])%100

    if direction == 'R':
        new_state = state + number
        if new_state > 99:
            new_state = new_state - 100
    else:
        new_state = state - number
        if new_state < 0:
            new_state = new_state + 100

    state = new_state
    if state == 0:
        count = count + 1


print(count)


