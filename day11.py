from aoc import PuzzleInput 


data = PuzzleInput("11").makeList(str, "\n")
#data = PuzzleInput("11", "code", 2).makeList(str, "\n")

import time
start_time = time.time()

EXPAND = 999999
rInd = []
cInd = []

def expandUniverse():
    row = len(data[0])*'.'
    r = 0
    while r < len(data):
        if data[r] == row:
            rInd.append(r)
        r += 1
    '''
    for i in reversed(rInd):
        data.insert(i, row)
    '''
    c = 0
    while c < len(data[0]):
        foundGalaxy = False
        for r in data:
            if r[c] != '.':
                foundGalaxy = True
                break
        if not foundGalaxy:
            cInd.append(c)
        c += 1
    '''
    for c in reversed(cInd):
        d = 0
        for r in data:
            r = r[:c] + '.' + r[c:]
            data[d] = r
            d += 1
    '''

def findGalaxies():
    galaxies = []    
    r = 0
    for row in data:
        cG = [pos for pos, char in enumerate(row) if char == '#']
        for c in cG:
            galaxies.append([r,c])
        r += 1
    return galaxies

def manhattan_distance(point1, point2):
    distance = 0
    for x1, x2 in zip(point1, point2):
        difference = x2 - x1
        absolute_difference = abs(difference)
        distance += absolute_difference

    return distance
    
def between(l1,a,b):
    low = min([a,b])
    high = max([a,b])
    l2 = []
    for i in l1:
        if(i >= low and i <= high):
            l2.append(i)
    return len(l2)

expandUniverse()

galaxies = findGalaxies()

mDist = []
mmDist = []

b = 1
pair = 1
while 0 < len(galaxies):
    g = galaxies[0]
    for g1 in galaxies:
        if g1 != g:
            m = manhattan_distance(g, g1)
            c = between(cInd, g[1],g1[1])
            r = between(rInd, g[0],g1[0])
            mDist.append(m+c+r)
            mm = m + (c*EXPAND) + (r*EXPAND)
            mmDist.append(mm)
            pair += 1
    del galaxies[0]
    b += 1

print("Part 1:",sum(mDist))
print("Part 2:",sum(mmDist))


print("--- %s total seconds ---" % (time.time() - start_time))
