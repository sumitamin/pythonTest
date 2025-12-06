import numpy as np
import sys
data = sys.stdin.read().split('\n')

testCase = int(data[0])
currentScenarios = 0
startInterator = 1

while (testCase > 0 and testCase != currentScenarios):
    if (data[startInterator] and data[startInterator+1]):
        
        noOfHouseAndBudget = data[startInterator].split(" ")
        noOfHouse = int(noOfHouseAndBudget[0])
        budget = int(noOfHouseAndBudget[1])

        availableHouse = data[startInterator+1].split(" ")
        npAvailableHouse = np.array(availableHouse)
        npAvailableHouseInt = npAvailableHouse.astype(np.int)
        npAvailableHouseIntAsc = np.sort(npAvailableHouse)

        if (npAvailableHouseIntAsc[0]):
            calcBudget = int(npAvailableHouseIntAsc[0])
            totalHouse = 0
            while (calcBudget <= budget and npAvailableHouseIntAsc[totalHouse+1]):
                totalHouse = totalHouse + 1
                calcBudget = calcBudget + int(npAvailableHouseIntAsc[totalHouse])


        currentScenarios = currentScenarios + 1
        startInterator = startInterator + 2
        print('Case #'+str(currentScenarios)+': '+str(totalHouse))
    