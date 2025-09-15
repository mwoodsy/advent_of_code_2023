from aoc import PuzzleInput 
import re

data = PuzzleInput("3").makeList(str, "\n")

dataX=[
'467..114..',
'...*......',
'..35..633.',
'......#...',
'617*......',
'.....+.58.',
'..592.....',
'......755.',
'...$.*....',
'.664.598..']

scIndMap = []
nMap = []
nIndMap=[]
for row in data:
    numbers = re.finditer(r'\d{1,4}', row)
    numbers2 = re.findall(r'\d{1,4}', row)
    nInd = [[m.start(0), m.end(0)-1] for m in numbers]
    specChars = re.finditer(r'[`!@#$%^&*()_+\-=\[\]{};:"\\|,<>\/?~]', row)
    scInd = [m.start(0) for m in specChars]
    scIndMap.append(scInd)
    nIndMap.append(nInd)
    nMap.append(numbers2)

row = 0
mL = len(nMap)-1
rL = len(data[0])-1
def IsNearSpecialChar(i, pos):
    top = []
    mid = scIndMap[i]
    below = []
    r = list(range(pos[0]-1,pos[1]+2))

    if row != 0 :
        top = scIndMap[i-1]
    if i != mL:
        below = scIndMap[i+1]

    all = top + mid + below

    near = list(set(r) & set(all))
    return len(near) > 0
    
part1 = []
for num in nMap:
    i = 0
    for n in num:
        search = IsNearSpecialChar(row, nIndMap[row][i])
        if (search):
            part1.append(int(n))

        i += 1
    
    row += 1


print("Part 1:", sum(part1))


def getNearNumbers(i, p):
    near = []
    up = []
    if i > 0:
        j = 0
        for n in nMap[i-1]:
            r = nIndMap[i-1][j]
            up.append(list(range(r[0]-1,r[1]+2)))
            j += 1
    j = 0
    for u in up:
        if p in u:
            near.append(int(nMap[i-1][j]))
        j += 1

    down = []
    if i != mL:
        j = 0
        for n in nMap[i+1]:
            r = nIndMap[i+1][j]
            down.append(list(range(r[0]-1,r[1]+2)))
            j += 1
    j = 0
    for d in down:
        if p in d:
            near.append(int(nMap[i+1][j]))
        j += 1

    same = []
   
    j = 0
    for n in nMap[i]:
        r = nIndMap[i][j]
        same.append(list(range(r[0]-1,r[1]+2)))
        j += 1
    
    j = 0
    for s in same:
        if p in s:
            near.append(int(nMap[i][j]))
        j += 1

    
    return near


row = 0
part2 = []
for sR in scIndMap:
    for s in sR:
        near = getNearNumbers(row, s)
        if len(near) == 2:
            part2.append(near[0]*near[1])
    row += 1

print("Part 2:", sum(part2))