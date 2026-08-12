Input = input("Number: ")

steps = 1
cur = int(Input)

while cur > 1:
    steps += 1
    if cur % 2 == 0:
        cur /= 2
        continue
    cur *= 3
    cur += 1

print(steps)
