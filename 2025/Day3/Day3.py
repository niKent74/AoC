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
    invalid = 0
    for line in input:
        rg_start = int(line.split("-")[0])
        rg_end = int(line.split("-")[1])
        for i in range(rg_start, rg_end + 1):
            # print(i)
            if len(str(i)) % 2 == 0:
                left = (str(i)[:len(str(i))//2])
                # print(left)
                right = (str(i)[len(str(i))//2:])
                # print(right)
                if left == right:
                    #print(left, '=', right)
                    invalid += i

    print('Part one:', invalid)


def part2(input):
    invalid = 0
    previous_i = 0
    for line in input:
        rg_start = int(line.split("-")[0])
        rg_end = int(line.split("-")[1])
        for i in range(rg_start, rg_end + 1):
            # print(i)
            #print(len(str(i)))
            for j in range(1, len(str(i))+1):
                #print(j)
                if len(str(i)) % j == 0:
                    #TODO need to refactor this part in order to be able to have more than 2 parts 
                    chunks = [str(i)[k:k+j] for k in range(0, len(str(i)), j)]
                    #print(chunks)
                    #print(set(chunks))
                    #print(len(set(chunks)))
                    if len(chunks) > 1 and len(set(chunks)) <= 1:
                        #print(i)
                        if i != previous_i:
                            invalid += i
                        previous_i = i

    print('Part two:', invalid)



if __name__ == '__main__':
    #input = read_input(TEST_INPUT_TXT, ",", "list")
    input = read_input(INPUT_TXT, ",", "list")
    
    part1(input)
    part2(input)



print("program ended")
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
