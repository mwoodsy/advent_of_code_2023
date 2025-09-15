from aoc import PuzzleInput 
import numpy as np

data = PuzzleInput("2").makeList(str, "\n")



#12 red cubes, 13 green cubes, and 14 blue cubes
dataX = [
'Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green',
'Game 2: 1 blue, 2 green; 3 green, 4 blue, 1 red; 1 green, 1 blue',
'Game 3: 8 green, 6 blue, 20 red; 5 blue, 4 red, 13 green; 5 green, 1 red',
'Game 4: 1 green, 3 red, 6 blue; 3 green, 6 red; 3 green, 15 blue, 14 red',
'Game 5: 6 red, 1 blue, 3 green; 2 blue, 1 red, 2 green']

MAX_RED = 12
MAX_GREEN = 13
MAX_BLUE = 14

def getGameCounts(g):
    rgb = [0,0,0] # R,G,B
    cubes = g.split(',')
    for c in cubes:
        p = c.split()
        if p[1] == 'red':
            rgb[0] = int(p[0])
        elif p[1] == 'green':
            rgb[1] = int(p[0])
        elif p[1] == 'blue':
            rgb[2] = int(p[0])
        else:
            print("UNKNOWN ERRROR ERROR ERROR")
    return rgb

gameNumber = 1
possible = 0
impossible = 0
game2 = 0
for row in data:
    game = row.split(':')[1]
    subGames = game.split(';')
    flag = 0
    for g in subGames:
        shown = getGameCounts(g)
        if(MAX_RED < shown[0] or MAX_GREEN < shown[1] or MAX_BLUE < shown[2]):
            impossible += gameNumber
            flag = 1
            break
    if flag == 0:
        possible += gameNumber

    t = []
    for g in subGames:
        shown = getGameCounts(g)
        t.append(shown)

    rgb = np.array(t).T.tolist()
    #print(t)
    #print(rgb)

    mRed = max(rgb[0])
    mGreen = max(rgb[1])
    mBlue = max(rgb[2])

    power = mRed * mGreen * mBlue
    game2 += power



    gameNumber += 1
        
#print(impossible)
print("Part 1:",possible)
print("Part 2:",game2)

        
        



#--- 0.00958704948425293  total seconds ---