from math import comb,isqrt
def bits(n):return (n-1).bit_length()
for n in (100,1000,100000):
    d=3
    size=comb(n+d*d-1,d*d-1)
    q=isqrt(size)
    floor=comb(n+d-1,d-1)
    assert floor<=q
    print('copies',n,'qutrit universal lower bits',bits(floor),'carry upper qubits',bits(q),'flag upper bits',bits(size))
    k=(n+1).bit_length()
    denom=(n+1)**2*k
    print('per map tolerance 1 /',denom,'sufficient binary exponent',bits(denom))
for n in range(1,33):
    # qubit sectors of dimension n-2j+1
    assert sum((n-2*j+1)**2 for j in range(n//2+1))==comb(n+3,3)
print('32 qubit dimension identities')
