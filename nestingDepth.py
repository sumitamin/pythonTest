import sys
import numpy as np
val = sys.stdin.read().split('\n')

totalSet = ''
currentCase = 0

for eachVal in val:

    if not eachVal:
        continue

    if not totalSet:
        totalSet = eachVal
        continue

    finalString = ''
    previousOpen = 0
    for eachChar in range(0, len(eachVal)):
        if previousOpen == 0:
            previousOpen = int(eachVal[eachChar])
            for eachParanthesis in range(0, int(eachVal[eachChar])):
                finalString = finalString+'('
            finalString=finalString+str(eachVal[eachChar])
        elif previousOpen > int(eachVal[eachChar]):
            for eachParanthesis in range(0, previousOpen - int(eachVal[eachChar])):
                finalString = finalString+')'
            previousOpen = int(eachVal[eachChar])
            finalString=finalString+str(eachVal[eachChar])
        elif previousOpen < int(eachVal[eachChar]):
            for eachParanthesis in range(0, int(eachVal[eachChar]) - previousOpen):
                finalString = finalString+'('
            previousOpen =  int(eachVal[eachChar])
            finalString=finalString+str(eachVal[eachChar])
        else:
            finalString = finalString+str(eachVal[eachChar])

    currentCase = currentCase + 1
    if previousOpen > 0:
        for eachParanthesis in range(0, int(previousOpen)):
            finalString = finalString+')'
        previousOpen = 0
    print('case #'+str(currentCase)+': '+str(finalString))
    finalString = ''

