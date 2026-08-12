# Calculates Prime Factors
def PrimeFactorization(NumInput):
    cur = NumInput
    primefactors = []

    while True:
        curfactor = 2

        while curfactor * curfactor <= cur:
            if cur % curfactor == 0:
                cur = cur // curfactor
                primefactors.append(curfactor)
                break
            else:
                curfactor += 1
        else:
            primefactors.append(int(cur))
            break

    return primefactors


inp = input("prompt: ", )
print(inp)
inp = int(inp)

primefactors = PrimeFactorization(inp)

if (len(primefactors) <= 1):
    print(str(inp) + " is a prime number")
else:
    print("Prime factors of " + str(inp) + " are: " + str(primefactors))
