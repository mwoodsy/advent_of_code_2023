from aoc import PuzzleInput 
import re

data = PuzzleInput("1").makeList(str, "\n")


def wordToNumber(word):
    if word == 'zero':
        return '0'
    elif word == 'one':
        return '1'
    elif word == 'two':
        return '2'
    elif word == 'three':
        return '3'
    elif word == 'four':
        return '4'
    elif word == 'five':
        return '5'
    elif word == 'six':
        return '6'
    elif word == 'seven':
        return '7'
    elif word == 'eight':
        return '8'
    elif word == 'nine':
        return '9'
    else:
        return word
    
part1 = 0
part2 = 0
for row in data:

    temp = re.findall(r'\d{1}', row)
    part1 += int(temp[0]+temp[-1])

    temp2 = re.findall(r'(?=(\d{1}|zero|one|two|three|four|five|six|seven|eight|nine))', row)
    t1 = wordToNumber(temp2[0])
    t2 = wordToNumber(temp2[-1])
    part2 += int(t1+t2)


print("part 1:", part1)
print("part 2:", part2)
#--- 0.00958704948425293  total seconds ---