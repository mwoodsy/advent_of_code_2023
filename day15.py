data = 'slvc=3,zgg=7,nvzbz=8,mdfh-,gp=3,hqk=9'
data = 'rn=1,cm-,qp=3,cm=2,qp-,pc=4,ot=9,ab=5,pc-,pc=6,ot=7'
#data = 'cm-'

data = data.split(',')

import re
import time
from aoc import PuzzleInput 
data = PuzzleInput("15").makeList(str, ",")
start_time = time.time()




part1 = 0
for s in data:
    currVal = 0
    for c in s:
        currVal = ((ord(c) + currVal)*17)%256

    part1 += currVal

print("Part 1:", part1)
print("--- %s total seconds ---" % (time.time() - start_time))

boxes = {}
slots = []
for x in range(256):
    slots.append([])

for s in data:
    box = re.match("[a-zA-Z]+",s).group()
    slot = 0
    for c in box:
        slot = ((ord(c) + slot)*17)%256
    boxes[box] = slot
    if s.find('-') > -1:
        for l in slots[slot]:
            if l[0] == box:
                slots[slot].remove(l)
    else:
        i = 0
        for l in slots[slot]:
            if l[0] == box:
                slots[slot].remove(l)
                slots[slot].insert(i, [box, int(s.split('=')[1])])
                break
            i += 1
        if i == len(slots[slot]):
            slots[slot].append([box, int(s.split('=')[1])])

part2 = 0
for key in boxes:
    s = slots[boxes[key]]
    slot = 1
    focal = 0
    for l in s:
        if l[0] == key:
            focal += l[1]
            break
        slot += 1
    a = boxes[key] + 1
    b = slot
    c = focal
    part2 +=  a*b*c
    #print(f'{key}: {a} (box 0) * {b} (first slot) * {c} (focal length) = {a*b*c}')

print("Part 2:", part2)

print("--- %s total seconds ---" % (time.time() - start_time))