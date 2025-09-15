data = ['#.##..##.',
'..#.##.#.',
'##......#',
'##......#',
'..#.##.#.',
'..##..##.',
'#.#.##.#.',
'',
'#...##..#',
'#....#..#',
'..##..###',
'#####.##.',
'#####.##.',
'..##..###',
'#....#..#',
'',
'..##....#......##',
'..##....#......##',
'###.####..###.###',
'#.##.##.###.#.##.',
'......##.####...#',
'#.##.###...######',
'.####.###.#...###']

from aoc import PuzzleInput 
data = PuzzleInput("13").makeList(str, "\n")
import time
start_time = time.time()


temp = []
mirrors = []
m = []
for d in data:
    d = [x for x in d]
    if d == []:
        mirrors.append(temp)
        temp = []
    else:
        temp.append(d)

mirrors.append(temp)

def canFixSmudge(a,b):
    i = 0
    count = 0
    while i < len(a):
        if a[i] != b[i]:
            count += 1
        i += 1
    return count == 1

def findHorizontal(map, smudge = False):
    val = -1
    i = 0 
    flag = False
    while i < len(map)-1:
        val = -1
        flag = False
        if smudge and canFixSmudge(map[i], map[i+1]):
            flag = True
        if map[i] == map[i+1] or flag:
            j = i
            k = i+1
            val = i
            while j > 0 and k < len(map)-1: 
                j -= 1
                k += 1
                if map[j] != map[k]:
                    if smudge and not flag:
                        flag = True
                        if not canFixSmudge(map[j], map[k]):
                            val = -1
                            break                      
                    else:
                        val = -1
                        break           
            if val >= 0 and (flag == smudge):
                val += 1
                break
                
        i += 1
        
    if smudge and not flag:
        val = -1

    return val

def findVertical(map, smudge = False):
    map = list(zip(*map[::-1]))
    return findHorizontal(map, smudge)


part1 = 0
part2 = 0
for m in mirrors:
    p1 = findHorizontal(m) * 100
    p2 = findHorizontal(m, True) * 100
    if p1 < 0:
        p1 = findVertical(m)
    if p2 < 0:
        p2 = findVertical(m, True)
    part1 += p1
    part2 += p2

print("Part 1:", part1) #30575
print("Part 2:", part2) #42947, 37478

print("--- %s total seconds ---" % (time.time() - start_time))
print('--------')

test = []



test.append(['.', '#', '#', '#', '.', '#', '#', '.', '.', '#', '#', '.', '#', '#', '#', '.', '.'])
test.append(['.', '.', '.', '#', '.', '.', '.', '#', '#', '.', '.', '.', '#', '.', '.', '.', '.'])
test.append(['.', '.', '#', '.', '#', '.', '#', '#', '#', '#', '.', '#', '.', '#', '.', '.', '.'])
test.append(['.', '#', '.', '.', '.', '#', '.', '.', '.', '#', '#', '.', '.', '.', '#', '.', '#'])
test.append(['.', '.', '.', '.', '.', '#', '.', '.', '.', '.', '#', '.', '.', '.', '.', '.', '#'])
test.append(['#', '.', '#', '#', '.', '#', '#', '.', '.', '#', '#', '.', '#', '#', '.', '#', '.'])
test.append(['.', '.', '.', '#', '.', '#', '#', '#', '#', '#', '#', '.', '#', '.', '.', '.', '#'])
test.append(['#', '.', '#', '.', '.', '#', '.', '#', '#', '.', '#', '.', '.', '#', '.', '#', '.'])
test.append(['.', '.', '.', '.', '#', '#', '.', '.', '.', '.', '#', '#', '.', '.', '.', '.', '#'])
test.append(['#', '#', '#', '#', '#', '#', '#', '.', '.', '#', '#', '#', '#', '#', '#', '#', '#'])
test.append(['#', '#', '.', '#', '.', '.', '#', '#', '#', '#', '.', '.', '#', '.', '#', '#', '.'])
test.append(['#', '.', '.', '#', '.', '.', '#', '.', '.', '#', '.', '.', '#', '.', '.', '#', '#'])
test.append(['#', '.', '.', '#', '.', '.', '#', '.', '.', '#', '.', '.', '#', '.', '.', '#', '#'])

#print(test)
#print(">", findHorizontal(test, True))# 57607, 57011, 44727, 49542, 49542
#print(">", findVertical(mirrors[2], True))# 57607, 57011, 44727, 49542, 49542
