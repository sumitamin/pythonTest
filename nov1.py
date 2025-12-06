import numpy as np
import sys
data = sys.stdin.read().split('\n')
numArray = data[0].split(' ')
arrayVal = np.array(numArray)
for i in range(arrayVal.size-1):
    matching = np.where(arrayVal == str(int(data[1]) - int(arrayVal[i])) )
    if (matching and matching[0].size > 0):
        print(matching[0][0])
        print(matching[0].size)
