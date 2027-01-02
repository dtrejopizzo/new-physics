from fractions import Fraction as F
B,N=100000,2800
assert F(1,10)*(F(10,9)**4)<F('.154')
loss=F(N,9*B)+F(B-N,B)*F('9.154')/N
assert loss<F('.00630')
print('pilots pairs loss',N,(B-N)//2,loss)
for k in range(N+1):
 for q in [0,1]:
  assert k*(9-q)+q<=9*(k+1)
print('conditional bounds',2*(N+1))
