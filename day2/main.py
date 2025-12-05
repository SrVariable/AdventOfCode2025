import sys

def part_one(filename):
    def get_invalid_ids(n1, n2):
        sumIDs = 0

        for i in range(n1, n2 + 1):
            numStr = str(i)
            numLength = len(numStr)
            if (numLength % 2 == 0):
                if (numStr[0:numLength // 2] == numStr[numLength // 2:]):
                    sumIDs += i

        return sumIDs

    line = ""
    with open(filename) as f:
        line = f.read()

    line = line[:-1]
    nranges = line.split(',')

    result = 0
    for nrange in nranges:
        [n1, n2] = nrange.split('-')
        result += get_invalid_ids(int(n1), int(n2))

    print("Result: ", result)

    return result

def part_two(filename):
    def check_pattern(numStr, currentLength, maxLength):
        if currentLength > maxLength // 2:
            return 0

        maxIterations = maxLength // currentLength - 1

        prevIndex = 0
        currIndex = currentLength
        for i in range(0, maxIterations):
            if (numStr[prevIndex:currIndex] == numStr[currIndex:currIndex + currentLength]):
                prevIndex = currIndex
                currIndex += currentLength
            else:
                return check_pattern(numStr, currentLength + 1, maxLength)

        if (maxLength % currentLength != 0):
            return 0

        return int(numStr)

    def get_invalid_ids(n1, n2):
        sumIDs = 0

        for i in range(n1, n2 + 1):
            numStr = str(i)
            numLength = len(numStr)

            sumIDs += check_pattern(numStr, 1, numLength)

        return sumIDs

    line = ""
    with open(filename) as f:
        line = f.read()

    line = line[:-1]
    nranges = line.split(',')

    result = 0
    for nrange in nranges:
        [n1, n2] = nrange.split('-')
        result += get_invalid_ids(int(n1), int(n2))

    print("Result: ", result)

    return result

filename = 'input.txt'
if (len(sys.argv) > 1):
    filename = sys.argv[1]

part_one(filename)
part_two(filename)
