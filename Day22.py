import time
from collections import defaultdict




def solve(filename):
    result1, result2 = 0, 0
    
    # introduce one global counter for sequences and values in addition - to avoid for for loop
    total_pay_by_seq = defaultdict(lambda: 0)

    differences = [0]*2000 # reusing the same list to track the number deltas for part 2 for a slight 
                           # performance improvement

    for secret in map(int, open(filename).readlines()):
    #for secret in [123]: # to debug part 2

        pay_by_seq = {}

        for i in range(2000): 
            old_secret = secret
            # Calculate the result of multiplying the secret number by 64. 
            # Then, mix this result into the secret number. Finally, prune the secret number.

            # To prune the secret number, calculate the value of the secret number modulo 16777216. 
            # Then, the secret number becomes the result of that operation. 
            # (If the secret number is 100000000 and you were to prune the secret number, the secret 
            # number would become 16113920.)

            # To mix a value into the secret number, calculate the bitwise XOR of the given value 
            # and the secret number. Then, the secret number becomes the result of that operation. 
            # (If the secret number is 42 and you were to mix 15 into the secret number, the secret 
            # number would become 37.)

            secret = (secret ^ secret * 64) % 16777216
            # Calculate the result of dividing the secret number by 32. Round the result down 
            # to the nearest integer. Then, mix this result into the secret number. Finally, 
            # prune the secret number.
            secret = (secret ^ secret // 32) % 16777216
            # Calculate the result of multiplying the secret number by 2048. Then, mix this result 
            # into the secret number. Finally, prune the secret number.
            secret = (secret ^ secret * 2048) % 16777216

            differences[i] =  (secret % 10) - (old_secret % 10)

            if i >= 3:
                password = tuple(differences[i-3:i+1]) # password is the sequence of price changes
                if password not in pay_by_seq:
                    total_pay_by_seq[password] += secret % 10
                    pay_by_seq[password] = secret % 10

        result1 += secret

    result2 = max(total_pay_by_seq.values())
    return result1, result2

        


# print("Sample - Part 2 - R2 should be 23")
# start = time.time()
# p1, p2 = solve("input/input22-sample-part-2.txt")
# print("Part 1 (Example): ", p1)
# print("Part 2 (Example): ", p2)

start = time.time()
p1, p2 = solve("input/input22-sample.txt")
print("Part 1 (Example): ", p1)
print("Part 2 (Example): ", p2)

p1, p2 = solve("input/input22.txt")
print("Part 1 (Data): ", p1)
print("Part 2 (Data): ", p2)

print("Total time: ", time.time() - start)
