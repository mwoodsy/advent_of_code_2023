from aoc import PuzzleInput 
data = PuzzleInput("10").makeList(str, "\n")
#data = ["-L|F7","7S-7|","L|7||","-L-J|","L|-JF"]

map =[]
for m in data:
    map.append([*m])
print(map[36][108])



last = 'up'
s = [37,108]
step = 1
while True:
    here = map[s[0]][s[1]]
    if here == 'S':
        break
    step += 1

    if last == 'left':
        if here == "-":
            map[s[0]][s[1]] = "━"
            s[1] += 1
            last = "left"
        elif here == "J":
            map[s[0]][s[1]] = "┛"
            s[0] -= 1
            last = "down"
        elif here == "7":
            map[s[0]][s[1]] = "┓"
            s[0] += 1
            last = "up"
    elif last == 'right':
        if here == "-":
            map[s[0]][s[1]] = "━"
            s[1] -= 1
            last = "right"
        elif here == "L":
            map[s[0]][s[1]] = "┗"	
            s[0] -= 1
            last = "down"
        elif here == "F":
            map[s[0]][s[1]] = "┏"
            s[0] += 1
            last = "up"

    elif last == 'up':
        if here == "|":
            map[s[0]][s[1]] = "┃"
            s[0] += 1
            last = "up"
        elif here == "J":
            map[s[0]][s[1]] = "┛"
            s[1] -= 1
            last = "right"
        elif here == "L":
            map[s[0]][s[1]] = "┗"
            s[1] += 1
            last = "left"

    elif last == 'down':
        if here == "|":
            map[s[0]][s[1]] = "┃"
            s[0] -= 1
            last = "down"
        elif here == "7":
            map[s[0]][s[1]] = "┓"
            s[1] -= 1
            last = "right"
        elif here == "F":
            map[s[0]][s[1]] = "┏"
            s[1] += 1
            last = "left"
        
print("Part 1:",step/2) 

for x in map:
    print(''.join(x))