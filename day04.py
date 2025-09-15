from aoc import PuzzleInput 


data = PuzzleInput("4").makeList(str, "\n")


dataX = [
'Card 1: 41 48 83 86 17 | 83 86  6 31 17  9 48 53',
'Card 2: 13 32 20 16 61 | 61 30 68 82 17 32 24 19',
'Card 3:  1 21 53 59 44 | 69 82 63 72 16 21 14  1',
'Card 4: 41 92 73 84 69 | 59 84 76 51 58  5 54 83',
'Card 5: 87 83 26 28 32 | 88 30 70 12 93 22 82 36',
'Card 6: 31 18 13 56 72 | 74 77 10 23 35 67 36 11']

import time
start_time = time.time()

part1 = 0
part2 = [1]*len(data)

game = 0
for row in data:
    card = row.split(':')[1]
    numbers = card.split('|')
    wNumbers = [int(n) for n in numbers[0].split() ]
    mNumbers = [int(n) for n in numbers[1].split() ]
    winners = list(set(wNumbers) & set(mNumbers))

    if len(winners) > 0:
        part1 += 2**(len(winners)-1)
        g = 1
        for w in winners:
            part2[game+g] += 1 * part2[game]
            g += 1
    game += 1


print("Part 1:",part1)
print("Part 2:",sum(part2))

print("--- %s total seconds ---" % (time.time() - start_time))