data = ['O....#....',
'O.OO#....#',
'.....##...',
'OO.#O....O',
'.O.....O#.',
'O.#..O.#.#',
'..O..#O..O',
'.......O..',
'#....###..',
'#OO..#....']


from aoc import PuzzleInput 
data = PuzzleInput("14").makeList(str, "\n")
import time
start_time = time.time()


i = 0
for d in data:
    data[i] = [*d]
    i += 1

def find_all(a_str, sub):
    start = 0
    while True:
        start = a_str.find(sub, start)
        if start == -1: return
        yield start
        start += len(sub) # use start += 1 to find overlapping matches

def rollPlatform():
    while True:
        row = 0
        for r in data:
            move = False
            if row > 0:
                zeros = list(find_all(''.join(r), 'O'))
                for z in zeros:
                    if data[row-1][z] == '.':
                        move = True
                        data[row-1][z] = 'O'
                        data[row][z] = '.'
                if move:
                    break
            row += 1
        if row == len(data) and not move:
            break

rollPlatform()
part1 = 0
value = len(data)
for r in data:
    part1 += r.count('O') * value
    value -= 1

print("Part 1:", part1)

def rotate(m):
   return [list(reversed(col)) for col in zip(*m)]


data = rotate(data)
rollPlatform()
data = rotate(data)
rollPlatform()
data = rotate(data)
rollPlatform()
data = rotate(data)



print("--- %s total seconds ---" % (time.time() - start_time))
def getLoad():
    load = 0
    value = len(data)
    for r in data:
        load += r.count('O') * value
        value -= 1
    return load

i = 2
while i <= 1000000:
    rollPlatform()
    #print("Part 2:", getLoad())
    data = rotate(data)
    rollPlatform()
    #print("Part 2:", getLoad())
    data = rotate(data)
    rollPlatform()
    #print("Part 2:", getLoad())
    data = rotate(data)
    rollPlatform()
    data = rotate(data)
    print("Part 2:", getLoad(), i)
    i += 1
    
for d in data:
    print(''.join(d))
exit()
data = rotate(data)
rollPlatform()
part2 = 0
value = len(data)
for r in data:
    part2 += r.count('O') * value
    value -= 1


print("Part 2:", part2)

print("--- %s total seconds ---" % (time.time() - start_time))
