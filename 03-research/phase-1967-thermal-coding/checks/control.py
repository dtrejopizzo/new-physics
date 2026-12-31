from fractions import Fraction as Q
from math import comb
n=400
l=n//4
p=Q(1,4096)
b=1-2*p
c=Q(1,1024)
a2=c*c/(1-b*b)
assert 4*4095*c*c<Q(1,64) and a2<Q(1,144)
assert 3**9>2**14
rank=1+sum(comb(n,j) for j in range(l+1))
assert rank<=2**334
numer=sum(comb(n,j)*4095**(n-j) for j in range(l,n+1))
assert numer*2**800<4096**n
ratio=(13+2/((1-b*b)*(1-a2)))*Q(1,2**92)
assert ratio<Q(1,2**80)
print("rank with flag needs", (rank-1).bit_length(),"qubits; tail < 2^-800; loss ratio < 2^-80")
count=0
for size in range(1,11):
    for x in range(2**size):
        for j in range(size):
            y=x^(1<<j)
            i,k=bin(x).count("1"),bin(y).count("1")
            assert abs(i-k)==1
            for l in range(size+1):
                if max(i,k)>l:
                    assert min(i,k)>=l
                    count+=1
print(count,"deleted-entry support tests passed")
