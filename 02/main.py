file = open("./input")
program = file.read().strip()
file.close()
sequence = "roygbv"     #len = 6
curr_position = 'r'
distance = 0
for i in range(len(program)):
    curr_instruction = program[i]
    distance += 1
    curr_position = sequence[distance % 6]
    while curr_position != curr_instruction:
        distance += 1
        curr_position = sequence[distance % 6]

print(distance)