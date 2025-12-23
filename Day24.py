import time
from itertools import product
from collections import defaultdict
import re

class Assignment: 
    def __init__(self, target, op1, op2, operation):
        self.target = target
        self.op1 = op1
        self.op2 = op2
        self.operation = operation
        self.output = None

def recursive_eval(assignments, variables, start):
    #print("Solving for ", start)
    if start in assignments:
        current = assignments[start]
        left = recursive_eval(assignments, variables, current.op1)
        right = recursive_eval(assignments, variables, current.op2)

        if current.operation == "AND":
            output = left & right
        elif current.operation == "OR":
            output = left | right
        elif current.operation == "XOR":
            output = left ^ right
        else:
            print("Error: Invalid operation", current.operation)
        assignments[start].output = output
        return output
    elif start in variables:
        return variables[start]
    else:
        print("Error: Invalid start", start)


def solve(filename):
    result1, result2 = 0, 0

    definitions, logic = open(filename).read().split("\n\n")

    variables = {}
    z_bitcount = 0
    for definition in definitions.split("\n"):
        name, value = definition.strip().split(": ")
        variables[name] = int(value)

    assignments =  {}
    for assignment in re.findall("(\w+)\s+(\w+)\s+(\w+) \-\> (\w+)", logic):
        assignments[assignment[3]] = Assignment(assignment[3], assignment[0], assignment[2], assignment[1])
        op1 = assignment[0]
        op2 = assignment[2]
        operation = assignment[1]
        if assignment[3].startswith("z"):
            z_bitcount += 1

    bit_list = [0] *z_bitcount

    for target in assignments.keys():
        if target.startswith("z"):
            position = int(target[1:])
            assignments[target].output = recursive_eval(assignments, variables, target)
            bit_list[position] = assignments[target].output
    
    bit_list = list(reversed(bit_list))
    for bit in bit_list:
        result1 = (result1 << 1) | bit

    # Calculate correct addition outcome for part 2
    add1, add2 = 0, 0
    x_bit_list = [0] *z_bitcount
    y_bit_list = [0] *z_bitcount

    for i in range(z_bitcount-1):
        x_bit_list[i] = variables["x"+str(i).zfill(2)] 
        y_bit_list[i] = variables["y"+str(i).zfill(2)] 
    x_bit_list = list(reversed(x_bit_list))
    y_bit_list = list(reversed(y_bit_list))

    for bit in x_bit_list:
        add1 = (add1 << 1) | bit
    for bit in y_bit_list:
        add2 = (add2 << 1) | bit
    print(add1, add2, add1+add2)

    # part 2
    c_out = {}
    c_out[0] = get_target(assignments, "x00", "y00", "AND")
    result2 = []
    
    z = 1
    while z < z_bitcount-1:
        # We identify and fix pairs of incorrect wires one at a time. Once fixed, we re-run the level, 
        # to see if there is another set of switched wires and to check and set the carry-out for the next level
        # print(" === Round", z, "===")
        z_var = "z" + str(z).rjust(2, "0")
        x_var = "x" + str(z).rjust(2, "0")
        y_var = "y" + str(z).rjust(2, "0")
        addition_xor = get_target(assignments, x_var, y_var, "XOR")
        # print("Addition XOR", x_var, y_var,"->", addition_xor,"[OK]")
        # if not addition_xor:
        #     print("  Error: No XOR addition of", x_var,"and", y_var)

        # print("Carry-in:", c_out[z-1])
        swap_targets = set()

        c_in_and_result = get_target(assignments, addition_xor, c_out[z-1], "AND")
        addition_output = get_target(assignments, addition_xor, c_out[z-1], "XOR")
        new_carry = get_target(assignments, x_var, y_var, "AND")
        carry_out = get_target(assignments, c_in_and_result, new_carry, "OR")


        if c_in_and_result == False and addition_output == False:
            # We know from the prior round that the carry-in has been properly calculated and assigned.
            # That implies that the output from xNN XOR yNN has its wires swapped
            swap_targets.add(addition_xor)
            # identify proper c_in_and_result so we can use that later
            target, op = get_target_and_missing_op(assignments, c_out[z-1], "AND")
            swap_targets.add(op)
        elif addition_output and addition_output != z_var:
            # print("XOR between carry-in and addition result:", addition_xor, c_out[z-1],"->",addition_output)
            # We know that both inputs to the XOR operation are correct (one because carry-in is assumed to be
            # correct and the other because we have checked above that the XOR addition feeds into both AND and XOR).
            # Hence, if this XOR is not connected to the output zNN, this one is wrong (and implies a swap between
            # addition output and zNN)
            # print(" -> Error: XOR addition for", addition_xor, c_out[z-1], "incorrectly stored in", addition_output)
            swap_targets.add(addition_output)
            swap_targets.add(z_var)

        # print("New carry from AND between", x_var,"and",y_var,"->", new_carry)
        elif not carry_out:
            # one of the two inputs to our OR operation is misdirected
            # print(" -> Error: No target found for calculating new carry-out for level", z)
            # print("         c_in_and_result", c_in_and_result, "or new carry", new_carry)
            target, op = get_target_and_missing_op(assignments, c_in_and_result, "OR")
            if target:
                # print("xNN AND yNN is wrongly connected")
                swap_targets.add(op)
                swap_targets.add(new_carry)
            else:
                # print("Output of AND with carry_in is wrongly connected")
                target, op = get_target_and_missing_op(assignments, new_carry, "OR")
                if target:
                    swap_targets.add(c_in_and_result)
                    swap_targets.add(op)
        else:
            # Check if carry_out is properly connected to next level's XOR and AND. Otherwise wires are crossed here
            # print("New carry-out from OR", c_in_and_result,"and",new_carry,"->", carry_out)
            and_target, and_op = get_target_and_missing_op(assignments, carry_out, "AND")
            xor_target, xor_op = get_target_and_missing_op(assignments, carry_out, "XOR")
            if not (and_target and xor_target):
                print("New carry-out is incorrectly connected")
                swap_targets.add(carry_out)

        c_out[z] = carry_out


        if len(swap_targets) == 2:

            # print("  =====> Correcting crossed wires", swap_targets)
            swap_1 = swap_targets.pop()
            swap_2 = swap_targets.pop()
            result2.append(swap_1)
            result2.append(swap_2)

            tmp_assignment = assignments[swap_2]
            assignments[swap_2] = assignments[swap_1]
            assignments[swap_2].target = swap_2
            assignments[swap_1] = tmp_assignment
            assignments[swap_1].target = swap_1  

            #if not carry_out:
             #   carry_out = get_target(assignments, c_in_and_result, new_carry, "OR")

        else:
            z += 1        

    result2 = ",".join(sorted(result2))

    result3 = 0
    bit_list = [0] *z_bitcount

    for target in assignments.keys():
        if target.startswith("z"):
            position = int(target[1:])
            assignments[target].output = recursive_eval(assignments, variables, target)
            bit_list[position] = assignments[target].output
    
    bit_list = list(reversed(bit_list))
    for bit in bit_list:
        result3 = (result3 << 1) | bit
    print(result3)
    return result1, result2

def assignment_by_operation(assignments, op1, op2, operation):
    for k, v in assignments.items():
        if (v.op1 == op1 and v.op2 == op2 and v.operation == operation) or (v.op1 == op2 and v.op2 == op1 and v.operation == operation):
            return v
    return None

def assignment_by_operation_missing_op(assignments, op1, operation):
    for k, v in assignments.items():
        if (v.op1 == op1 and v.operation == operation) or (v.op2 == op1 and v.operation == operation):
            return v
    return None

def get_target(assignments, op1, op2, operation):
    if assignment_by_operation(assignments, op1, op2, operation):
        assignment = assignment_by_operation(assignments, op1, op2, operation)
        return assignment.target
    return False

def get_target_and_missing_op(assignments, op1, operation):
    assignment = assignment_by_operation_missing_op(assignments, op1, operation)
    if assignment:
        if assignment.op1 == op1:
            return assignment.target, assignment.op2
        else:
            return assignment.target, assignment.op1
    return False, False



start = time.time()
#p1, p2 = solve("input/input24-sample.txt")
#print("Part 1 (Example): ", p1)
#print("Part 2 (Example): ", p2)

# kwb,qkf,z12,z16 is not the right answer


p1, p2 = solve("input/input24.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)
print("Part 2 should be cph,jqn,kwb,qkf,tgr,z12,z16,z24")
print("Total time: ", time.time() - start)
