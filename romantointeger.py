#https://leetcode.com/problems/roman-to-integer/
s = 'MCMXCIV'
numeral = {
    "I" : 1,
    "V" : 5,
    "X" : 10,
    "L" : 50,
    "C" : 100,
    "D" : 500,
    "M" : 1000
}

total = 0
old = 0

for c in s:
    current = numeral[c]
    total += current
    if current > old:
        total = total - 2*old
    old = current

print(total)