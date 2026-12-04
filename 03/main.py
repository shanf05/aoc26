def is_tree_square(array, size, x, y):
    end_x = x + size - 1
    end_y = y + size - 1
    if end_x >= len(array) or end_y >= len(array[0]):
        print("out of bounds")
        return False
    return bool(array[x][y] and array[end_x][y] and array[x][end_y] and array[end_x][end_y])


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
                square_counter += is_tree_square(array, size, x, y)

    print(square_counter)
main()