from aoc import PuzzleInput 
import math


data = PuzzleInput("8").makeList(str, "\n")
#data = PuzzleInput("8", "code", 20).makeList(str, "\n")

import time
start_time = time.time()

DIRECTIONS = data[0]

del data[0]
del data[0]

startingPoints = []
endingPoints = []

network = {}
for el in data:
    temp = el.split(' = ')
    key = temp[0]
    temp[1] = temp[1].replace('(','')
    temp[1] = temp[1].replace(')','')
    values = temp[1].split(', ')
    network[key] = values
    # Part 2 lists
    if key[2] == 'A':
        startingPoints.append(key)
    if key[2] == 'Z':
        endingPoints.append(key)


def getSteps(sPoint, endList):
    l = len(DIRECTIONS)
    current = network[sPoint]
    i = 0
    steps = 0
    while True:
        steps += 1
        d = DIRECTIONS[i]
        c = current[0] if d == 'L' else current[1]

        if c in endList:
            break

        current = network[c]
        i = (i+1)%l 

    return steps


print("Part 1:",getSteps('AAA',['ZZZ'])) #11309


gSteps = []
for ghost in startingPoints:
    gSteps.append(getSteps(ghost, endingPoints))

print("Part 2:",math.lcm(*gSteps)) #13740108158591
print("--- %s total seconds ---" % (time.time() - start_time))