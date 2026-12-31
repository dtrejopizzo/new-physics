from fractions import Fraction as F
pi=F(22,7)
B=2**21
N=2**58
w=F(1,2**23)
g=w/800
d=F(1,10**7)
assert N*((1-d)*g-d/4096)/B>16
assert (1+d)*(B-1)+F(1,4096)+16*F(B,N)<B
tail=2*F(4,16)**16*(1+F(16,15))
assert tail<F(32,10**6)**2
L=2*pi*N/B
time=(1+d)*L+58*(10**9+F(5,10**10))
assert time<10**12
assert time/F(10**19)<F(1,10**7)
rms=(1+d)*L+pi/w+4+10**12
assert rms<2*10**12
base=F(17,10**5)**2+tail+(rms/10**16)**2
assert base<F(27,10**5)**2
def error(u):
    return 58*(pi/2**22+F(1,10**6)+u*F(5,10**10))
clean=(F(27,10**5)+error(F(1,4096)))**2+F(3,10**7)
assert clean<F(5,10**7)
assert (F(32,10**6)+error(B))**2<F(12,1000)
assert (1-F(12,1000))*F(204,10**6)-F(3,10**7)>F(8,40000)
print('clean ceiling ppb',int(clean*10**9)+1)
print('maximum interaction plus overhead',int(time)+1)
print('mid-band amplitude error ppm',int(error(B)*10**6)+1)
assert pi*2**20<10**12
assert F(4096,2**20)==F(1,256)
assert F(1,256)/F(71,1000)<F(56,1000)
