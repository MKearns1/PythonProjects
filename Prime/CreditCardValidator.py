Input = input("Enter Credit Card Number: ").replace(' ', '')
# Input = str(Input).strip()
CardDigits = list(map(int, list(Input)))

for index, number in enumerate(CardDigits):
    if index % 2 == 0:
        # print("even")
        CardDigits[index] *= 2
        if CardDigits[index] > 9:
            CardDigits[index] = (CardDigits[index] % 10) + \
                ((CardDigits[index]//10) % 10)

    # else:
     #   print("odd")

total = 0
for number in CardDigits:
    total += number

if total % 10 == 0:
    print("VALID")
else:
    print("INVALID")
