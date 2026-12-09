from collections import Counter


distance_mapping = {
    'r': {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5},
    'o': {'r': 5, 'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4},
    'y': {'r': 4, 'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3},
    'g': {'r': 3, 'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2},
    'b': {'r': 2, 'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1},
    'v': {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6},
}


def sanitize_input(filename):
    with open(filename, "r") as f:
        data = f.readlines()
    return [line.strip('\n') for line in data]


def day_1():
    data = sanitize_input("input_day_1")
    c = Counter(data)
    
    most_common = [int(key) for key, _ in c.most_common(3)]
    id_product = most_common[0] * most_common[1] * most_common[2]
    print(f"ID Product most common: {id_product}")

    least_common = [int(key) for key, _ in c.most_common()[-3:]]
    id_product_least = least_common[0] * least_common[1] * least_common[2]
    print(f"ID Product least common: {id_product_least}")


def rearaanger(instruction):
    rearranged = f"{'r' * instruction.count('r')}{'v' * instruction.count('v')}{'b' * instruction.count('b')}{'g' * instruction.count('g')}{'y' * instruction.count('y')}{'o' * instruction.count('o')}"
    return rearranged



def day_2():
    with open("input_day_2", "r") as f:
        instruction = f.readline().strip('\n')
    # instruction = 'roygbv'
    # instruction = 'vbgyor'
    total_distance = distance_mapping['r'][instruction[0]]
    for i in range(0, len(instruction)-1):
        total_distance += distance_mapping[instruction[i]][instruction[i+1]]
        print(total_distance)
    print(f"Total distance: {total_distance}")

    optimized = rearaanger(instruction)
    optimized_distance = distance_mapping['r'][optimized[0]]
    for i in range(0, len(optimized)-1):
        optimized_distance += distance_mapping[optimized[i]][optimized[i+1]]
    print(f"Optimized distance: {optimized_distance}")




def main():
    # day_1()
    day_2()

if __name__ == "__main__":
    main()
