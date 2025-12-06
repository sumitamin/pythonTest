import numpy as np
import sys
data = sys.stdin.read().split('\n')

scenarios = 0
currentScenarios = 0
C = np.array([])
J = np.array([])
activity = 0
response = ''
assignedParent = ''

activityAlloted = False

for val in data:

    if not val:
        continue

    if currentScenarios == scenarios and scenarios != 0:
        continue

    if scenarios == 0:
        scenarios = int(val)
        continue

    if activity == 0:
        activity = int(val)
        continue

    if C.size == 0 and ( assignedParent != 'C' or (assignedParent == 'C' and J.size != 0  )):
        tempArray = val.split(' ')
        C = np.array([tempArray])
        response = response+'C'
    elif response != 'IMPOSSIBLE':
        tempArray = val.split(' ')
        CEligibity = 0
        for eachC in C:
            if (max(int(eachC[0]),int(tempArray[0])) < min(int(eachC[1]),int(tempArray[1]))):
            # if ((int(eachC[0]) <=  int(tempArray[0]) and int(eachC[1]) >  int(tempArray[0]) ) or (int(eachC[0]) <=  int(tempArray[1]) and int(eachC[1]) >  int(tempArray[1]) ) ):
                CEligibity = CEligibity + 1

        if CEligibity == 0 and C.size != 0:
            C = np.append(C,[tempArray],axis = 0)
            response = response + 'C'
            activityAlloted = True

        if activityAlloted != True and J.size == 0 and ( assignedParent != 'J' or (assignedParent == 'J' and C.size != 0)  ):
            tempArray = val.split(' ')
            J = np.array([tempArray])
            response = response+'J'
            activityAlloted = True

        if activityAlloted != True:
            JEligibity = 0
            for eachJ in J:
                if (max(int(eachJ[0]), int(tempArray[0])) < min(int(eachJ[1]), int(tempArray[1]))):
                # if ((int(eachJ[0]) <=  int(tempArray[0]) and int(eachJ[1]) >  int(tempArray[0]) ) or (int(eachJ[0]) <=  int(tempArray[1]) and int(eachJ[1]) >  int(tempArray[1]) ) ):
                     JEligibity =  JEligibity + 1

            if (JEligibity == 0):
                J = np.append(J,[tempArray],axis = 0)
                response = response + 'J'
                activityAlloted = True

        if activityAlloted != True:
            response = 'IMPOSSIBLE'

    activity = activity - 1
    activityAlloted = False

    if activity == 0:
        currentScenarios = currentScenarios + 1
        print('Case #'+str(currentScenarios)+': '+response)
        
        if response != 'IMPOSSIBLE':
            assignedParent = response[0]
        
        response = ''
        C = np.array([])
        J = np.array([])


#  ---------------- original with min max --------- 
# import numpy as np
# import sys
# data = sys.stdin.read().split('\n')

# scenarios = 0
# currentScenarios = 0
# C = np.array([])
# J = np.array([])
# activity = 0
# response = ''

# activityAlloted = False

# for val in data:

#     if not val:
#         continue
    
#     if currentScenarios == scenarios and scenarios != 0:
#         continue

#     if scenarios == 0:
#         scenarios = int(val)
#         continue

#     if activity == 0:
#         activity = int(val)
#         continue

#     if val and C.size == 0:
#         tempArray = val.split(' ')
#         C = np.array([tempArray])
#         response = response+'C'
#     elif val and J.size == 0:
#         tempArray = val.split(' ')
#         J = np.array([tempArray])
#         response = response+'J'
#     elif response != 'IMPOSSIBLE':
#         tempArray = val.split(' ')
#         CEligibity = 0
#         for eachC in C:
#             if ( max(int(eachC[0]), int(tempArray[0])) <  min(int(eachC[1]), int(tempArray[1])) ):
#                 CEligibity = CEligibity + 1
                
#         if CEligibity == 0 and C.size != 0:
#             C = np.append(C,[tempArray],axis = 0)
#             response = response + 'C'
#             activityAlloted = True

#         if activityAlloted != True:
#             JEligibity = 0
#             for eachJ in J:
#                 if ( max(int(eachJ[0]), int(tempArray[0])) <  min(int(eachJ[1]), int(tempArray[1])) ):
#                     JEligibity = JEligibity + 1
                    
#             if (JEligibity == 0):        
#                 J = np.append(J,[tempArray],axis = 0)
#                 response = response + 'J'
#                 activityAlloted = True

#         if activityAlloted != True:
#             response = 'IMPOSSIBLE'

#     activity = activity - 1
#     activityAlloted = False

#     if activity == 0:
#         currentScenarios = currentScenarios + 1
#         print('Case #'+str(currentScenarios)+': '+response)
#         response = ''
#         C = np.array([])
#         J = np.array([])


# ----------------------------- second attempt ---------------------------
# import numpy as np
# import sys
# data = sys.stdin.read().split('\n')

# scenarios = 0
# currentScenarios = 0
# C = np.array([])
# J = np.array([])
# activity = 0
# response = ''
# assignedParent = ''

# activityAlloted = False

# for val in data:

#     if not val:
#         continue

#     if currentScenarios == scenarios and scenarios != 0:
#         continue

#     if scenarios == 0:
#         scenarios = int(val)
#         continue

#     if activity == 0:
#         activity = int(val)
#         continue

#     if C.size == 0 and ( assignedParent != 'C' or (assignedParent == 'C' and J.size != 0  )):
#         tempArray = val.split(' ')
#         C = np.array([tempArray])
#         response = response+'C'
#     elif response != 'IMPOSSIBLE':
#         tempArray = val.split(' ')
#         CEligibity = 0
#         for eachC in C:
#             if ((int(eachC[0]) <=  int(tempArray[0]) and int(eachC[1]) >  int(tempArray[0]) ) or (int(eachC[0]) <=  int(tempArray[1]) and int(eachC[1]) >  int(tempArray[1]) ) ):
#                 CEligibity = CEligibity + 1

#         if CEligibity == 0 and C.size != 0:
#             C = np.append(C,[tempArray],axis = 0)
#             response = response + 'C'
#             activityAlloted = True

#         if activityAlloted != True and J.size == 0 and ( assignedParent != 'J' or (assignedParent == 'J' and C.size != 0)  ):
#             tempArray = val.split(' ')
#             J = np.array([tempArray])
#             response = response+'J'
#             activityAlloted = True

#         if activityAlloted != True:
#             JEligibity = 0
#             for eachJ in J:
#                 if ((int(eachJ[0]) <=  int(tempArray[0]) and int(eachJ[1]) >  int(tempArray[0]) ) or (int(eachJ[0]) <=  int(tempArray[1]) and int(eachJ[1]) >  int(tempArray[1]) ) ):
#                      JEligibity =  JEligibity + 1

#             if (JEligibity == 0):
#                 J = np.append(J,[tempArray],axis = 0)
#                 response = response + 'J'
#                 activityAlloted = True

#         if activityAlloted != True:
#             response = 'IMPOSSIBLE'

#     activity = activity - 1
#     activityAlloted = False

#     if activity == 0:
#         currentScenarios = currentScenarios + 1
#         print('Case #'+str(currentScenarios)+': '+response)
        
#         if response != 'IMPOSSIBLE':
#             assignedParent = response[0]
        
#         response = ''
#         C = np.array([])
#         J = np.array([])

#  -------------------------                         original answer                    ------------------------

# import numpy as np
# import sys
# data = sys.stdin.read().split('\n')

# scenarios = 0
# currentScenarios = 0
# C = np.array([])
# J = np.array([])
# activity = 0
# response = ''

# activityAlloted = False

# for val in data:

#     if not val:
#         continue
    
#     if currentScenarios == scenarios and scenarios != 0:
#         continue

#     if scenarios == 0:
#         scenarios = int(val)
#         continue

#     if activity == 0:
#         activity = int(val)
#         continue

#     if val and C.size == 0:
#         tempArray = val.split(' ')
#         C = np.array([tempArray])
#         response = response+'C'
#     elif val and J.size == 0:
#         tempArray = val.split(' ')
#         J = np.array([tempArray])
#         response = response+'J'
#     elif response != 'IMPOSSIBLE':
#         tempArray = val.split(' ')
#         CEligibity = 0
#         for eachC in C:
#             if ((int(eachC[0]) <=  int(tempArray[0]) and int(eachC[1]) >  int(tempArray[0]) ) or (int(eachC[0]) <=  int(tempArray[1]) and int(eachC[1]) >  int(tempArray[1]) ) ):
#                 CEligibity = CEligibity + 1
                
#         if CEligibity == 0 and C.size != 0:
#             C = np.append(C,[tempArray],axis = 0)
#             response = response + 'C'
#             activityAlloted = True

#         if activityAlloted != True:
#             JEligibity = 0
#             for eachJ in J:
#                 if ((int(eachJ[0]) <=  int(tempArray[0]) and int(eachJ[1]) >  int(tempArray[0]) ) or (int(eachJ[0]) <=  int(tempArray[1]) and int(eachJ[1]) >  int(tempArray[1]) ) ):
#                     JEligibity = JEligibity + 1
                    
#             if (JEligibity == 0):        
#                 J = np.append(J,[tempArray],axis = 0)
#                 response = response + 'J'
#                 activityAlloted = True

#         if activityAlloted != True:
#             response = 'IMPOSSIBLE'

#     activity = activity - 1
#     activityAlloted = False

#     if activity == 0:
#         currentScenarios = currentScenarios + 1
#         print('Case #'+str(currentScenarios)+': '+response)
#         response = ''
#         C = np.array([])
#         J = np.array([])