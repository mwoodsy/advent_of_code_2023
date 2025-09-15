from aoc import PuzzleInput 
import math

data = PuzzleInput("6").makeList(str, "\n")
#data = PuzzleInput("6", "code", 0).makeList(str, "\n")

import time
start_time = time.time()

times = data[0].split(':')[1]
t2 = int(times.replace(" ", "")) 
times = [int(t) for t in times.split()]
dists = data[1].split(':')[1]
d2 = int(dists.replace(" ", "")) 
dists = [int(d) for d in dists.split()]

def getDistance(btn, time):
    if 0 > btn > time:
        return 0
    else:
        return (time-btn)*btn

def getWins(t, d):
    
    wins = 0
    s = 0
    while s <= d:
        if(getDistance(s,t)>d):
            wins += 1
        s += 1
    return wins
    
    #fw = math.ceil((-t - math.sqrt(t**2 - 4 * d))/2)
    #lw = math.floor((-t + math.sqrt(t**2 - 4 * d))/2)
    #return lw - fw + 1

part1 = 1
for r in range(len(times)):
    part1 *= getWins(times[r], dists[r])

print("Part 1:", part1)


firstWin = 0
lastWin = d2
s = 0
while s < d2:
    if(getDistance(s,t2)>d2):
            firstWin = s
            break
    s += 1

f = t2
while f > 0:
    if(getDistance(f,t2)>d2):
            lastWin = f
            break
    f -= 1


#part2 = getWins(t2, d2)
part2 = lastWin - firstWin + 1
print("Part 2:", part2)


print("--- %s total seconds ---" % (time.time() - start_time))