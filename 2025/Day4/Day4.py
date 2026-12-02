import os.path
import time

start_time = time.time()
INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')
TEST_INPUT_TXT = os.path.join(os.path.dirname(__file__), 'test_input.txt')
cont = True

def read_input(filename, sep, type):
    with open(filename, "rt") as f:
        input  = f.read().split(sep)
    
    return input


def part1(input, r, c):
    rows, cols = len(input), len(input[0])
    directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    count = 0
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and input[nr][nc] == '@':
            count += 1
    return count


def part2(input, r, c):
    rows, cols = len(input), len(input[0])
    directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    count = 0
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and input[nr][nc] == '@':
            count += 1
    return count
    
    print('Part two:')


if __name__ == '__main__':
    input = read_input(TEST_INPUT_TXT, "\n", "list")
    input2 = [list(line) for line in input]
    #input = read_input(INPUT_TXT, "\n", "list")
    # print(input2)
    rows, cols = len(input), len(input[0])
    
    part1_sum = sum(
    1 for r in range(rows) for c in range(cols)
    if input[r][c] == '@' and part1(input, r, c) < 4
    )
    print("Part 1: ", part1_sum)
    
    compteur = 0
    
    while cont is True:
        
        for r in range(rows):
            for c in range(cols):
                print(input2[r][c])
                compteur_int = 0
                if input2[r][c] == '@' and part2(input2, r, c) < 4:
                    compteur_int += 1
                    input2[r][c] = 'x'
        
        print(compteur_int)
        if compteur_int > 0:
            compteur += compteur_int
        else:
            print("Part 2: ", compteur)
            cont = False
    
    #print(input)
    #part1(input)
    #part2(input)



print("program ended")
end_time = time.time()
print("--- %s seconds ---" % (end_time - start_time))
