import heapq

file = open("./input")
id_dict = dict()
for line in file:
    id = int(line.strip())
    id_dict[id] = id_dict.get(id, 0) + 1
top_three = heapq.nlargest(3, id_dict, id_dict.get)
bottom_three = heapq.nsmallest(3, id_dict, id_dict.get)
print("top three:", top_three)
print("solution1:", top_three[0] * top_three[1] * top_three[2])
print("bottom three:", bottom_three)
print("solution2:", bottom_three[0] * bottom_three[1] * bottom_three[2])
file.close()