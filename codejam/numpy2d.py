import numpy as np

arr = np.array([
                [1,2,2,2,2],
                [2,2,2,2,2],
                [1,2,1,2,2]
                ])


arr = np.array([
                [JTU_q3_1],
                [JTU_q3_2],
                [JTU_q3_3],
                [JTU_q3_4],
                [JTU_q3_5],
                [JTU_q3_6]
                ])

count = 0
for a in arr:
    x = np.where(a == 1)
    count = count + x[0].size
    print(count)