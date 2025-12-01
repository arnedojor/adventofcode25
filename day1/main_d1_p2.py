import math as math

# Get list of instructions
rotations = []
with open('input.txt', 'r') as file:
    for line in file:
        rotations.append(line)

count = 0
state = 50

for i in range(0,len(rotations)):
    direction = rotations[i][0]
    number = int(rotations[i][1:])

    extra_rounds = 0
    if number > 99:
        extra_rounds = math.floor(number/100)
    count = count + extra_rounds

    number = number%100
    if direction == 'R':
        new_state = state + number
        if new_state == 100:
            new_state = 0
        elif new_state > 100 and state != 0:
            new_state = new_state - 100
            count = count + 1
        elif new_state > 100:
            new_state = new_state - 100
    else:
        new_state = state - number
        if new_state < 0 and state != 0:
            new_state = new_state + 100
            count = count + 1
        elif new_state < 0:
            new_state = new_state + 100

    state = new_state
    if state == 0:
        count = count + 1

    print(f"The lock points to {state}")
    print(f"The zero has been passed: {count} times")


print(count)