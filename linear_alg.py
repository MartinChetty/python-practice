import numpy as np

n=int(input())
A=[]
for _ in range(n):
    row=list(map(float,input().split()))
    A.append(row)
mat=np.array(A)
res=float(np.linalg.det(mat))  
res=round(res,2)
if res==0.0:
    print("0.0")
else:
    print(res)