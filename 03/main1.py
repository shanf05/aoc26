def is_tree_square(array, size, rot, x, y):
    end_x = x + size - 1
    end_y = y + size - 1
    if end_x >= len(array) or end_y >= len(array[0]):
        print("out of bounds")
        return False

    return bool(array[x+rot][y] and array[end_x][y+rot] and array[x][end_y-rot] and array[end_x-rot][end_y])


def main():
    square_counter = 0
    with open("./input") as file:
        lines = [line.strip() for line in file if line.strip()]

    array = [[1 if c == '#' else 0 for c in line] for line in lines]

    #for x in array:
    #    print(*x, sep="\t")

    rows, cols = len(array), len(array[0])

    for x in range(rows):
        for y in range(cols):
            max_size = min(rows - x, cols - y)
            for size in range(2, max_size + 1):
                for rotation in range(size-1):   #for a n*n grid, there are n-1 rotation permutations
                    square_counter += is_tree_square(array, size, rotation, x, y)
                    #print(rotation)

    print(square_counter)
main()