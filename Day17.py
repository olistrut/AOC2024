import time
import re
from collections import defaultdict
import itertools

class Registers: 
    def __init__(self, A, B, C):
        self.A = A
        self.B = B
        self.C = C

def combo(regs, op):
    if op <= 3:
        return op
    elif op == 4:
        return regs.A
    elif op == 5:
        return regs.B
    elif op == 6:
        return regs.C
    elif op == 7:
        print("Error: Invalid combo operand")
        return -1

def run(regs, commands):
    result = []
    ip = 0
    while ip < len(commands):
        cmd = int(commands[ip])
        op2 = int(commands[ip + 1])
        # print("IP: ", ip, " cmd: ", cmd, " op2: ", op2, "Regs: ", regs.A, regs.B, regs.C)

        match cmd:
            case 0: # adv - division of A by combo register
                op2 = pow(2, combo(regs, op2))
                regs.A = regs.A // op2
                ip += 2
            case 1: # bxl - bitwise XOR of B and literal operand
                regs.B = regs.B ^ op2
                ip += 2
            case 2: # bst - combo operand mod 8 written to B
                regs.B = combo(regs, op2) % 8
                ip += 2

            case 3: # jnz - nop if A register is 0. Oherwise jumps by setting the instruction pointer to the value of its literal operand
                if regs.A == 0:
                    ip += 2
                else:
                    ip = op2
            case 4: # bxc - calculates the bitwise XOR of reg B and reg C, then stores the result in reg B. (For legacy reasons, this instruction reads an operand but ignores it.)
                regs.B = regs.B ^ regs.C
                ip += 2
            case 5: # out - calculates the value of its combo operand modulo 8, then outputs that value. (If a program outputs multiple values, they are separated by commas.)
                result.append(combo(regs, op2) % 8)
                ip += 2
            case 6: # bdv - works exactly like the adv instruction except that the result is stored in the C register. (The numerator is still read from the A register.)
                op2 = pow(2, combo(regs, op2))
                regs.B = regs.A // op2
                ip += 2
            case 7: # cdv - works exactly like the adv instruction except that the result is stored in the C register. (The numerator is still read from the A register.)
                op2 = pow(2, combo(regs, op2))
                regs.C = regs.A // op2
                ip += 2
    return result

def dectooct(dec):
    result = 0
    mult = 1
    while dec > 0:
        r1 = dec % 8 
        result += r1 * mult
        dec = dec // 8
        mult *= 10
    
    return result

def octtodec(oct):
    result = 0
    
    # Initializing base value 
    # to 1, i.e 8^0 
    base = 1
  
    while (oct): 
  
        # Extracting last digit 
        last_digit = oct % 10
        oct = int(oct / 10) 
  
        result += last_digit * base 
  
        base = base * 8
  
    return result


def solve(filename):
    result1, result2 = 0, 0

    input = open(filename).read().strip()
    matches = re.search("Register A: (\d+)\nRegister B: (\d+)\nRegister C: (\d+)\n\nProgram: ([\d\,]+)", input)
    regs = Registers(int(matches.group(1)), int(matches.group(2)), int(matches.group(3)))
    
    commands = matches.group(4).split(",")

    result1 = run(regs, commands)

    # Just to understand the structure of input to output
    # for i in range(0,100):
    #     regs.A = i
    #     regs.B = 0
    #     regs.C = 0
    #     print(i, dectooct(i), run(regs, commands))

    candidates = [0]
    outputTail = 0
    for pos, c in enumerate(reversed(commands)):
        outputTail  = int(c) * 10 ** pos + outputTail
        nextLevelCandidates = []
        for candidate in candidates:
            candidate *= 10 # shift one digit to the left (calculating in decimal, but these are oct)
            for i in range(0, 8):
                regs.A = octtodec(candidate)
                regs.B = 0
                regs.C = 0
                r = run(regs, commands)
                if int("".join(map(str, r))) == outputTail:
                    nextLevelCandidates.append(candidate)
                candidate += 1
        candidates = nextLevelCandidates
    
    if len(candidates) > 0:
        result2 = octtodec(min(candidates))
    else:
        result2 = None

    return result1, result2


start = time.time()
p1, p2 = solve("input/input17-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input17.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
