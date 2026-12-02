import os.path
import time

start_time = time.time()
INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')
TEST_INPUT_TXT = os.path.join(os.path.dirname(__file__), 'test_input.txt')


def read_input(filename, sep, type):
    with open(filename, "rt") as f:
        input  = f.read().splitlines()
    
    #print(input)
    return input


def part1(input):
    result = 0
    count_id = {}
    for item in input:
        if item in count_id:
            count_id[item] += 1
        else:
            count_id[item] = 1
        #print(item)
    
    count_top3 = list(sorted(count_id,key=count_id.get, reverse=True)[:3])
    result = int(count_top3[0]) * int(count_top3[1]) * int(count_top3[2])
        
    print('Part one:', result)


def part2(input):
    result = 0
    count_id = {}
    for item in input:
        if item in count_id:
            count_id[item] += 1
        else:
            count_id[item] = 1
        #print(item)
    
    count_bottom3 = list(sorted(count_id,key=count_id.get, reverse=False)[:3])
    result = int(count_bottom3[0]) * int(count_bottom3[1]) * int(count_bottom3[2])
        
    print('Part two:', result)    

if __name__ == '__main__':
    #input = read_input(TEST_INPUT_TXT, "", "list")
    input = read_input(INPUT_TXT, "", "list")
    part1(input)
    part2(input)


    print("program ended")
    end_time = time.time()
    print("--- %s seconds ---" % (end_time - start_time))
