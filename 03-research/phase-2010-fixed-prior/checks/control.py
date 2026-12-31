from fractions import Fraction as Q
for n in (10,100,1000,10000):
    k=0
    while 2*n*n>4**k:
        k+=1
    assert 4**(k-1)<2*n*n<=4**k
    if n==100:
        assert k==8
    print('relative denominator',n,'support',k,'sufficient qubits',(k+1)//2)
for k in (2,4,16):
    z=[Q(i+1,k*k) for i in range(k)]
    rows=[[int(i==j)-z[j] for j in range(k)] for i in range(k)]
    mu=[sum(col)/k for col in zip(*rows)]
    for i,row in enumerate(rows):
        assert sum((x-y-int(i==j))**2 for j,(x,y) in enumerate(zip(row,mu)))==Q(1,k)
assert 4*(4*Q(1,64))**2==Q(1,64)
print('offset and limiting threshold OK')
