from itertools import product
# Unnormalized amplitudes, two charges 0 and 2, Hadamard readout.
# The common 2**(-n) POVM normalization is omitted on both sides.
c=(1,3,4,3,1)
for n in range(1,5):
    words=list(product(range(2),repeat=n))
    for x,y in product(words,repeat=2):
        v=[0]*(len(c)+n)
        for j,a in enumerate(c):
            v[j+sum(x)]=a*(-1)**sum(i*h for i,h in zip(x,y))
        for z in words:
            lhs=sum(v[j+sum(z)]*a*(-1)**sum(i*h for i,h in zip(z,y)) for j,a in enumerate(c))
            rhs=sum(a*b for i,a in enumerate(c) for j,b in enumerate(c) if i-j==sum(z)-sum(x))
            rhs*=(-1)**sum((i+j)*h for i,j,h in zip(x,z,y))
            assert lhs==rhs
    print(n, len(words)**3, 'matrix entries matched')
