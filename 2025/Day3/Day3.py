import os.path
import time

start_time = time.time()
INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')
TEST_INPUT_TXT = os.path.join(os.path.dirname(__file__), 'test_input.txt')


def read_input(filename, sep, type):
    with open(filename, "rt") as f:
        input  = f.read().split(sep)
    
    print(input)
    return input


def part1(input):
    voltage = 0
    for line in input:
        print(line)
        line_lst= [num for num in line]
        print(len(line_lst))
        first = 0
        second = 0
        for i in line_lst:
            if first < int(i) * 10:
                first = int(i) * 10
            elif first > int(i) * 10 and second < int(i):
                second = int(i)
                
                
        print('first:', first)
        print('second:', second)
        
        
        
    print('Part one:', voltage)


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
    input = read_input(TEST_INPUT_TXT, "\n", "list")
    #input = read_input(INPUT_TXT, ",", "list")
    
    part1(input)
    #part2(input)



print("program ended")
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
