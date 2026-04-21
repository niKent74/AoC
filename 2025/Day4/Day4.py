import os.path
import time

start_time = time.time()
INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')
TEST_INPUT_TXT = os.path.join(os.path.dirname(__file__), 'test_input.txt')


def read_input(filename, sep, type):
    with open(filename, "rt") as f:
        input  = f.read().split(sep)
    
    # print(input)
    return input


def part1(input):

        
    print('Part one:', voltage)


def part2(input):

    
    print('Part two:', voltage)


if __name__ == '__main__':
    input = read_input(TEST_INPUT_TXT, "\n", "list")
    #input = read_input(INPUT_TXT, "\n", "list")
    
    part1(input)
    part2(input)



print("program ended")
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
