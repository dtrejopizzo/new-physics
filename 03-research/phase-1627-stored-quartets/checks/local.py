from fractions import Fraction as F
from itertools import product
from collections import Counter
n=25000
m=(1,2,1)
words=Counter()
balanced=[]
for a in product((-1,0,1),repeat=4):
    if any(a) and not sum(a) and not sum(i*x for i,x in enumerate(a)):
        balanced.append(a)
assert len(balanced)==2
for i,j,k,l in product(range(2),repeat=4):
    words[i+l,j+k]+=1
assert all(words[i,j]==m[i]*m[j] for i,j in product(range(3),repeat=2))
print(balanced,sorted(words.items()))
# Diagonal cells and unordered off-diagonal pools, Frobenius second moment
c=0
for i in range(3):
    for j in range(i,3):
        d=m[i]*m[j]
        c+=F(128,d)*d*(1 if i==j else 4)
assert c==1920
prior=F(14*13,1)*F(2,5)*(F(2,8)+F(2,2))
assert prior==91
print("Dirichlet",prior)
r=F(2,5)
s=1-2*r*r
prior=24/(8*r*r)+24/(2*s*s)
print("disk",prior)
def down(x):
    return int(x*10**6)
def up(x):
    return -(-x*10**6//1)
for a in (11,80,85,90,95,98):
    t=F(a,100)
    h=n*t**8
    noise=F(64,10**13)
    lo=16/(prior+F(8,7)*9*F(25,32)*h/2048)-noise
    hi=c/h+noise
    print(t,down(lo),up(hi),down(lo/hi))
