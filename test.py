import sys
import numpy as np
val = sys.stdin.read().split('\n')
noOfCases = -1
currentCasesNo = 0
matrixLength = 0
currentLength = 0
currentRow = 0
currentColumn = 0
arr = np.array([])

for eachVal in val:
    
    if (eachVal.strip() == ''):
        continue

    if (noOfCases == -1):
        noOfCases = int(eachVal)
        continue
    elif (matrixLength == 0):
        matrixLength = int(eachVal)
        arr = np.array([])
        continue
    else:
        tempArr = [int(j) for j in eachVal.split(' ')]

        if arr.size == 0:
            arr = np.array([tempArr])
        else:    
            arr = np.append(arr,[tempArr], axis = 0)
        if matrixLength == 1:
            rows = arr.shape[0]
            duplicateColumn = 0
            duplicateRow = 0
            trace = np.trace(arr)
            for i in range(1):
                for j in range(rows):
                    getColArrayCount = arr[i:,j]
                    uniqueCount = np.unique(getColArrayCount)
                    if (getColArrayCount.size - uniqueCount.size) != 0:
                        duplicateColumn = duplicateColumn + 1  

            for i in range(rows):
                for j in range(1):
                    getColArrayCount = arr[i,j:]
                    uniqueCount = np.unique(getColArrayCount)
                    if (getColArrayCount.size - uniqueCount.size) != 0:
                      duplicateRow = duplicateRow + 1  

            currentCasesNo = currentCasesNo + 1
            print('Case #'+str(currentCasesNo)+': '+str(trace)+' '+str(duplicateRow)+' '+str(duplicateColumn))

    
    matrixLength = matrixLength - 1
