import time

class States:
    UNDEFINED = -1
    END = 0
    START = 1
    M1 = 2
    COMMA = 3
    M2 = 4


def solve(filename):

    def consume(subString, data):
        nonlocal pos
        if data[pos:pos+len(subString)] == subString:
            pos += len(subString)
            return True
        else:
            return False

    def consumeNumber(data):
        nonlocal pos
        num = ""
        while data[pos].isdigit():
            num += data[pos]
            pos += 1

        return num
    
    file = open(filename)
    
    result1 = 0
    result2 = 0

    data = file.read()

    DO = True

    state = States.UNDEFINED
    pos = 0

    while pos < len(data):
        match state:
            case States.UNDEFINED:
                    if consume("mul(", data):
                        state = States.START
                        m1 = ""
                        m2 = ""
                    elif consume("do()", data):
                        DO = True
                    elif consume("don't()", data):
                        DO = False
                    else:
                        pos += 1
            case States.START:
                if m1 := consumeNumber(data):
                    state = States.M1
                else:
                    state = States.UNDEFINED
            case States.M1:
                if consume(",", data):
                    state = States.COMMA
                else:
                    state = States.UNDEFINED
            case States.COMMA:
                if m2 := consumeNumber(data):
                    state = States.M2
                else:
                    state = States.UNDEFINED
            case States.M2:
                if consume(")", data):
                    state = States.UNDEFINED
                    result1 += int(m1)*int(m2)
                    if DO == True:
                        result2 += int(m1)*int(m2)
                else:
                    state = States.UNDEFINED

            
    return result1, result2


start = time.time()

filename = "input/input03-sample.txt"
p1, p2 = solve(filename)
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)


filename = "input/input03.txt"

p1, p2 = solve(filename)
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
