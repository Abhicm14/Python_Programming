#Find an Euclidian distance between (2, 3) and (10, 8)
#   Formula = In 2D points (x1,y1) and (x2,y2) d=sqrt((x2-x1)**2+(y2-y1)**2)

import math

x1, y1 = 2, 3
x2, y2 = 10, 8

diff1 = x2 - x1             
diff2 = y2 - y1              

square_sum = diff1**2 + diff2**2
distance = math.sqrt(square_sum)

print("Euclidean Distance b/w (2,3) and (10,8) is:", distance)