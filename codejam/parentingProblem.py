import numpy as np
import sys
data = sys.stdin.read().split('\n')

nset = int(data[0])
line = 1
arraylenth = 0

def checkIfSameList(list):
    firstItem = list[0]
    output = list[0]
    for eachInd in range(1,len(list)):
        if (firstItem != list[eachInd]):
            output = False
            break
    
    return output

for eachset in range(0,nset):
    line = line + arraylenth + 1
    arraylenth = int(data[line-1])
    totalArray = data[line:(arraylenth+line)]
    listOfWork = ''
    

    for ind, eachData in enumerate(totalArray):
        if (ind == 0): listOfWork = 'J'
        elif (listOfWork != 'IMPOSSIBLE'):
            eachDay = eachData.split(' ')
            conflictWork = []
            conflictParent = []
            for prevInd in range(0,ind):
                eachPrev = totalArray[prevInd].split(' ')
                arrayOfWork = []
                arrayOfWork[:] = listOfWork
                if (max(int(eachDay[0]),int(eachPrev[0])) < min(int(eachDay[1]), int(eachPrev[1]))):
                # if (int(eachDay[0]) >= int(eachPrev[1]) or int(eachDay[1]) <= int(eachPrev[0])):
                    continue
                conflictWork.append(prevInd)

                conflictParent.append(arrayOfWork[prevInd])

            if (not conflictWork): listOfWork = listOfWork + 'J'
            else:
                occupiedParent = checkIfSameList(conflictParent)
                if (not occupiedParent):
                    listOfWork = 'IMPOSSIBLE'
                elif (occupiedParent == 'J'):
                    listOfWork = listOfWork + 'C'
                else:
                    listOfWork = listOfWork + 'J'
        
    print('Case #'+str(eachset+1)+': '+listOfWork)
                
