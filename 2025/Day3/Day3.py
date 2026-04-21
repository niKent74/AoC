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
    voltage = 0
    #print(input)
    for line in input:
        n = len(line)
        best = 0
        for i in range(n - 1):
        # Try every possible second digit (must be to the right of first)
            for j in range(i + 1, n):
                value = int(line[i] + line[j])
                best = max(best, value)
        #print(best)
        voltage = voltage + best
        
    print('Part one:', voltage)


def part2(input):
    voltage = 0
    for line in input:
        n = len(line)
        result = ""
        start = 0  # we can only pick from this index onwards
        
        for pick in range(12):
            remaining = 12 - pick - 1  # how many more digits we need after this one
            # we can pick from start up to n - remaining - 1
            # (must leave enough digits to the right)
            end = n - remaining  # exclusive
            best_digit = "0"
            best_pos = start
            for i in range(start, end):
                if line[i] > best_digit:
                    best_digit = line[i]
                    best_pos = i
            
            result += best_digit
            start = best_pos + 1  # next pick must come after this position
        
        voltage += int(result)
    
    print('Part two:', voltage)


if __name__ == '__main__':
    #input = read_input(TEST_INPUT_TXT, "\n", "list")
    input = read_input(INPUT_TXT, "\n", "list")
    
    part1(input)
    part2(input)



print("program ended")
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
