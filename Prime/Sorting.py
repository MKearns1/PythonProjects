Numbers = [9, 7, 8, 4, 5, 3, 1, 2, 6]


pp = []

depth = 0


def BubbleSort(numbers):

    for x in range(0, len(numbers)):
        for i in range(0, len(numbers)-1):
            if numbers[i] > numbers[i+1]:
                temp = numbers[i+1]
                numbers[i+1] = numbers[i]
                numbers[i] = temp


def MergeSort(numbers):
    low = 0
    hi = numbers // 2


def Divide(numbers, low, high):

    if low == high:
        return

    global depth
    depth += 1
    mid = ((low + high) // 2)
   # print("low: "+str(low) + " mid: "+str(mid)+" high: "+str(high))

    # if mid <= 0:
    #     return

    Divide(numbers, low, mid)
    Divide(numbers, mid+1, high)

    Merge(numbers, low, mid, high)


def Merge(nm, low, mid, high):

    print(str(low) + "  " + str(mid) + "    " + str(high))

    templist = nm.copy()

    l = 0 + low
    r = 0 + mid+1
    i = 0

    for o in range(low, high+1):

        if l > mid:
            templist[o] = nm[r]
            r += 1
            continue
        if r > high:
            templist[o] = nm[l]
            l += 1
            continue
        if nm[l] < nm[r]:
            templist[o] = nm[l]
            l += 1
            continue
        else:
            templist[o] = nm[r]
            r += 1
            continue

    for o in range(low, high+1):
        nm[o] = templist[o]

   # nm = templist
    return


pp = [4, 3, 2, 1]
v = [20, 124, 532, 1, 454]

Divide(v, 0, len(v)-1)
print(v)
