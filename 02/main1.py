sequence = "roygbv"     #len = 6

def get_distance(a, b):
    if a == b:
        return 6
    pos_a = sequence.find(a)
    pos_b = sequence.find(b)
    dist = pos_b - pos_a
    if dist < 0:
        return 6 + dist
    return dist


def main():
    file = open("./input")
    program = file.read().strip()
    curr_position = 'r'
    distance = 0
    new_program = ""
    instr_count = dict()

    for i in range(len(program)):
        instr = program[i]
        instr_count[instr] = instr_count.get(instr, 0) + 1

    print(instr_count)

    for i in range(len(program)):
        instr_max = ''
        dist_max = 0

        for j in range(6):
            instr = sequence[j]
            dist = get_distance(curr_position, instr)
            if dist > dist_max and instr_count.get(instr, 0) != 0:
                dist_max = dist
                instr_max = instr
                if dist == 6:
                    break

        new_program += instr_max
        curr_position = instr_max
        instr_count[instr_max] = instr_count.get(instr_max, 0) - 1



    print(new_program)

main()
#print(get_distance('y', 'r'))
#print(get_distance('y', 'o'))
#print(get_distance('y', 'y'))
#print(get_distance('y', 'g'))
#print(get_distance('y', 'b'))
#print(get_distance('y', 'v'))