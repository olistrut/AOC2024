import time

day = 25
start0 = time.time()
for i in range(0,day):
    print("Day", str(i+1).rjust(2, "0"),"=========================")
    exec(open("Day"+str(i+1).rjust(2, "0")+".py").read())

print("================================")
print("Grand Total: ", round((time.time()-start0)/1, 3))
