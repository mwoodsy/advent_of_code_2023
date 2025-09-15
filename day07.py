from aoc import PuzzleInput 
import math

data = PuzzleInput("7").makeList(str, "\n")
#data = PuzzleInput("7", "code", 28).makeList(str, "\n")

FIVEKIND = 7
FOURKIND = 6
FULLHOUSE = 5
THREEKIND = 4
TWOPAIR = 3
ONEPAIR = 2
HIGHCARD = 1

def getScore(ht,cards, wild = False):
    cards = cards.replace('2','02')
    cards = cards.replace('3','03')
    cards = cards.replace('4','04')
    cards = cards.replace('5','05')
    cards = cards.replace('6','06')
    cards = cards.replace('7','07')
    cards = cards.replace('8','08')
    cards = cards.replace('9','09')
    cards = cards.replace('T','10')
    if wild:
        cards = cards.replace('J','00')
    else:
        cards = cards.replace('J','11')
    cards = cards.replace('Q','12')
    cards = cards.replace('K','13')
    cards = cards.replace('A','14')

    score = (ht*100000000000) + int(cards)

    return score


def getHandType(cards, wilds = False):
    ht = HIGHCARD
    w = 0
    counts = [0]

    if(wilds):
        w = cards.count('J')
    else:
        counts.append(cards.count('J'))

    counts.append(cards.count('2'))
    counts.append(cards.count('3'))
    counts.append(cards.count('4'))
    counts.append(cards.count('5'))
    counts.append(cards.count('6'))
    counts.append(cards.count('7'))
    counts.append(cards.count('8'))
    counts.append(cards.count('9'))
    counts.append(cards.count('T'))
    counts.append(cards.count('Q'))
    counts.append(cards.count('K'))
    counts.append(cards.count('A'))
    counts = sorted(counts, reverse=True)

    if wilds:
        counts[0] += w
    
    counts = [x for x in counts if x != 0]
    
    if counts[0] == 5:
        ht = FIVEKIND
    elif counts[0] == 4:
        ht = FOURKIND
    elif counts[0] == 3 and counts[1] == 2:
        ht = FULLHOUSE
    elif counts[0] == 3:
        ht = THREEKIND
    elif counts[0] == 2 and counts[1] == 2:
        ht = TWOPAIR
    elif counts[0] == 2:
        ht = ONEPAIR
    else:
        ht = HIGHCARD

    return ht

hands = []
for h in data:
    h = h.split(' ')
    h[1] = int(h[1])
    p1 = getHandType(h[0])
    p2 = getHandType(h[0],True)
    h.append(getScore(p1, h[0]))
    h.append(getScore(p2, h[0], True))
    hands.append(h)

hands = sorted(hands, key=lambda x: x[2], reverse=False)

part1 = 0
i = 1
for h in hands:
    part1 += h[1] * i
    i += 1

print("Part 1:",part1)

hands = sorted(hands, key=lambda x: x[3], reverse=False)

part2 = 0
i = 1
for h in hands:
    part2 += h[1] * i
    i += 1


print("Part 2:",part2)