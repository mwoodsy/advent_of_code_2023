data = ['???.### 1,1,3',             #1 arrangement
'.??..??...?##. 1,1,3',       #4 arrangements
'?#?#?#?#?#?#?#? 1,3,1,6',    #1 arrangement
'????.#...#... 4,1,1',       #1 arrangement
'????.######..#####. 1,6,5',  #4 arrangements
'?###???????? 3,2,1']         #10 arrangements
#data = ['?###???????? 3,2,1']
from aoc import PuzzleInput 
data = PuzzleInput("12").makeList(str, "\n")
import time
import functools
import threading

import re
start_time = time.time()

rows = []
rows2 = []
damage = []
damage2 = []
for d in data:
    temp = d.split(' ')
    rows.append('.'+temp[0]+'.')
    damage.append([int(n) for n in temp[1].split(',') ])

    temp[0] = '.'+temp[0]+'?'+temp[0]+'?'+temp[0]+'?'+temp[0]+'?'+temp[0]+'.'
    temp[1] = temp[1]+','+temp[1]+','+temp[1]+','+temp[1]+','+temp[1]
    rows2.append(temp[0])
    damage2.append([int(n) for n in temp[1].split(',') ])


def makeAllCombos(r):
    allCombos = []
    d = r.replace('?', '#', 1)
    o = r.replace('?', '.', 1)
    if '?' in d:
         allCombos = makeAllCombos(d) + makeAllCombos(o)
    else:
        allCombos.append(d)
        allCombos.append(o)

    return allCombos
    

def getCount(combo, dam):
    count = 0
    for a in combo:
        possible = True
        for d in dam:
            try:
                t = a.split('.'+('#'*d)+'.', 1)
                if '#' in t[0]:
                    raise Exception('found #')
                a = '.' + t[1]
            except:
                possible = False
                break
        if possible and '#' not in a:
            count += 1
        
    return count
   
r = len(damage)
i = 0
part1 = 0
while i < r:
    part1 += getCount(makeAllCombos(rows[i]), damage[i])
    i += 1

print("Part 1:", part1)
print("--- %s total seconds ---" % (time.time() - start_time))

@functools.cache
def makeGearCombos(n):
    format_str = f"0{n}b"
    max_binary_number = 2**n
    a = [''.join(list(format(i, format_str))).replace('0','#').replace('1','?')+'.' for i in range(max_binary_number)]
    a = a + [''.join(list(format(i, format_str))).replace('0','#').replace('1','?')+'?' for i in range(max_binary_number)]
    return a

@functools.cache
def find_all(a_str, sub):
    start = 0
    while True:
        start = a_str.find(sub, start)
        if start == -1: return
        yield start
        start += 1 # use start += 1 to find overlapping matches

@functools.cache
def getRow(r,l,key,sz):
    start = r[0:l]
    end = r[l + len(key):]
    newRow = ""
    if '#' not in start:
        newRow = start.replace('?','.') +'1'*sz
        if len(end) > 0:
            newRow += end
    return newRow
        

def getValidRows(gears, rows):
    #print('in',rows)
    validRows = []
    for r in rows:
        gearHash = {}
        for g in gears:
            gearHash[g] = list(find_all(r, g))
        for key in gearHash:
            for l in gearHash[key]:
                if l >= 0:
                    for g in gears:
                        newRow = getRow(r, l, key, len(gears[0]))
                        if len(newRow) > 0:
                            validRows.append(newRow)
                        

                            
                        

    my_set = {s for s in validRows}
    return list(my_set)




def getValue(r, dam):
    print(r,dam)
    rList = [r]
    for d in dam:
        g = makeGearCombos(d)
        rList = getValidRows(g, rList)
        print(d, len(rList))
    print("l",len(rList))
    return len(rList)

import gc
gc.collect()
part2 = 0
i = 11
while i < len(rows2):
    print("i",i)
    gc.collect()
    part2 += getValue(rows2[i],damage2[i])
    
    i += 1
print(part2)
print("--- %s total seconds ---" % (time.time() - start_time))