Input = input("Number: ")

Number = int(Input)
cur = Number
total = 1

while cur > 0:
    total *= cur
    cur -= 1

print(total)
