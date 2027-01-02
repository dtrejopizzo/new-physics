from fractions import Fraction as F

def rank(constant):
    rows=[]
    for i in range(-2,3):
        for j in range(-2,3):
            t,s=F(i,10),F(j,100)
            q=(1+s)**2+t*t
            p=q/2 if constant else (1+s)**2
            v=[1,t,s,t*t,t*s,s*s]
            rows.append([q*x for x in v]+[-p*x for x in v[1:]])
    k=0
    for col in range(11):
        pivot=next((i for i in range(k,25) if rows[i][col]),None)
        if pivot is None: continue
        rows[k],rows[pivot]=rows[pivot],rows[k]
        a=rows[k]
        for i in range(k+1,25):
            ratio=rows[i][col]/a[col]
            rows[i]=[x-ratio*y for x,y in zip(rows[i],a)]
        k+=1
    return k
assert (rank(False),rank(True))==(11,6)
assert F(1,12)-F(2,56)>F(1,64)
print("u=z: rank 11/11; constant response 6/11; plug-in exponent passes")
