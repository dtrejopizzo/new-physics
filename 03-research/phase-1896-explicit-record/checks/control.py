from fractions import Fraction as Q
n=2
B=Q(7,5)
assert Q(3,5)**2+Q(4,5)**2==1
assert (5-Q(5,2))**2>Q(9,2)
g=(Q(3,5)*Q(4,5)*Q(3,5))**2/(2*B)
c=4*(4+5+4)*4
for _ in range(2*n):
    c=2*(4*c+4)
F=2*n*c
penalty=B*(F+(1+6*n)*(F+2))
radius=(g/(2*penalty))**2
k=0
while Q(1,10**k)>radius:
    k+=1
assert (g/2)**2>=penalty**2*Q(1,10**k)
print("F upper",F)
print("sufficient deficit <= 10^(-%d)"%k)
print("normalized support gap >=",g/2)
