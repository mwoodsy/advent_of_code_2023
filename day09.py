from aoc import PuzzleInput 

data = PuzzleInput("9").makeList(str, "\n")
#data = ['0 3 6 9 12 15', '1 3 6 10 15 21', '10 13 16 21 30 45']
#data = ['10 13 16 21 30 45']
import time
start_time = time.time()

exValues = []
for history in data:
    hList = []
    hList.append([int(n) for n in history.split(' ')])
    
    while list(hList[-1]) != [0] * len(hList[-1]):
        t = hList[-1]
        hList.append([j-i for i, j in zip(t[:-1], t[1:])])

    last = 0
    first = 0
    for h in reversed(hList):
        l = h[-1]+last
        f = h[0] - first
        h.append(l)
        h.insert(0,f)
        last = l
        first = f

    exValues.append([first,last])

exSums = [ sum(x) for x in zip(*exValues) ]

print("Part 1:", exSums[1])
print("Part 2:", exSums[0])


print("--- %s total seconds ---" % (time.time() - start_time))