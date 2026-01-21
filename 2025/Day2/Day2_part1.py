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
    count = 0
    for line in input:
        rg_start = int(line.split("-")[0])
        rg_end = int(line.split("-")[1])
        for i in range(rg_start, rg_end):
            #print(i)
            nb_chr = len(str(i))
            milieu = nb_chr //2
            if nb_chr % 2 == 0:
                gauche = str(i)[:milieu]
                droite = str(i)[milieu:]
            #print(nb_chr)
            print(gauche)
            print(droite)


    print('Part one:', count)



if __name__ == '__main__':
    input = read_input(TEST_INPUT_TXT, ",", "list")
    #input = read_input(INPUT_TXT, "", "list")
    part1(input)



print("program ended")
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
