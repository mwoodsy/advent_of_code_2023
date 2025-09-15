from aoc import PuzzleInput 
data = PuzzleInput("16", "code", 5).makeList(str, "\n")

map = []

for m in data:
    hList = []
    map.append([n for n in m])

for r in map:
    print(''.join(r))

map[0][0] = '>'

for r in map:
    print(''.join(r))

energized = []

maxY = len(map)-1
maxX = len(map[0])-1
loop = 0
while True:
    y = 0
    for row in map:
        x = 0
        for c in row:
            if c == '>' and x < maxX:
                nextChar = map[y][x+1]
                if nextChar == '.':
                    map[y][x+1] = '>'
                elif nextChar == '|':
                    if y != 0:
                        map[y-1][x+1] = '^'
                    if y < maxY:
                        map[y+1][x+1] = 'v'
                elif nextChar == '-':
                    if x+1 < maxX:
                        map[y][x+2] = '>'
                elif nextChar == '\\':
                    if y < maxY:
                        map[y+1][x+1] = 'v'
                elif nextChar == '/':
                    if y != 0:
                        map[y-1][x+1] = '^'
            elif c == '<' and x != 0:
                nextChar = map[y][x-1]
                if nextChar == '.':
                    map[y][x-1] = '<'
                elif nextChar == '|':
                    if y != 0:
                        map[y-1][x-1] = '^'
                    if y < maxY:
                        map[y+1][x-1] = 'v'
                elif nextChar == '-':
                    if x != 1:
                        map[y][x-2] = '<'
                elif nextChar == '\\':
                    if y != 0:
                        map[y-1][x+1] = '^'
                elif nextChar == '/':
                    if y < maxY:
                        map[y+1][x+1] = 'v'

            elif c == 'v' and y < maxY:
                nextChar = map[y+1][x]
                if nextChar == '.':
                    map[y+1][x] = 'v'
                elif nextChar == '-':
                    if x != 0:
                        map[y+1][x-1] = '<'
                    if x < maxX:
                        map[y+1][x+1] = '>'
                elif nextChar == '|':
                    if y+1 < maxY:
                        map[y+2][x] = 'v'
                elif nextChar == '\\':
                    if x < maxX:
                        map[y+1][x+1] = '>'
                elif nextChar == '/':
                    if x != 0:
                        map[y+1][x-1] = '<'

            elif c == '^' and y != 0:
                nextChar = map[y-1][x]
                if nextChar == '.':
                    map[y-1][x] = '^'
                elif nextChar == '-':
                    if x != 0:
                        map[y-1][x-1] = '<'
                    if x < maxX:
                        map[y-1][x+1] = '>'
                elif nextChar == '|':
                    if y != 1:
                        map[y-2][x] = '^'
                elif nextChar == '\\':
                    if x != 0:
                        map[y-1][x-1] = '<'
                elif nextChar == '/':
                    if x < maxX:
                        map[y+1][x+1] = '>'




            x += 1
        y += 1
    loop += 1
    if loop == 20:
        break
            

print("XXXXXXXXXX")
for r in map:
    print(''.join(r))
