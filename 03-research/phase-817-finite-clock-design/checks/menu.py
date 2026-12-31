from fractions import Fraction as Q
n=10**800
M=10**2500
eps=Q(1,10**5000)
h=Q(1,10**75)
tol=Q(1,10**65)
assert 4*M*eps+Q(2,M)+eps < Q(1,n**3)
assert 10000**2*Q(1,n)<Q(1,10**700)
assert Q(1,10**350)<h**4
assert 100000*h<tol
assert 64*tol<Q(1,10**12)**4
assert Q(1,7)-Q(6,100)>Q(8,100)
main=Q(1,100)*4*Q(4,100)*Q(1,2)*Q(2,100)*2*Q(8,100)**2
assert main>10**3*Q(1,10**12)+1000*tol
B=10**15100
fail=64*2*M*M*10**4/(B*(eps*Q(1,10**6))**2)
assert fail<Q(1,10**70)
assert 2*(64*Q(1,10**5)+Q(1,64))**2+4*fail<Q(1,100)
print('switch inequality floor',main)
print('grid exponent 800, block exponent 2500, blocks per edge exponent 15100')
print('64-edge conditional union bound below 10^-70')
