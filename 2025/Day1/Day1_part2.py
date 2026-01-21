import os.path
import time

start_time = time.time()
INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')
TEST_INPUT_TXT = os.path.join(os.path.dirname(__file__), 'test_input.txt')


def read_input(filename, sep, type):
    with open(filename, "rt") as f:
        input  = f.read().splitlines()
    
    return input


def part1(input, init):
    count = 0
    for line in input:
        direction = line[0]
        step = int(line[1:])
        print(direction)
        print(step)
        for i in range(step):
            init += 1 if direction == 'R' else -1

            if init % 100 == 0:
                count += 1

    print('Part two:', count)



if __name__ == '__main__':
    #input = read_input(TEST_INPUT_TXT, "", "list")
    input = read_input(INPUT_TXT, "", "list")
    start_point = 50
    part1(input, start_point)



print("program ended")
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
