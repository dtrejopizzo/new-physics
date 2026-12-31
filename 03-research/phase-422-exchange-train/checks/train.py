from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
c,a,S=F(2,5),F(4,5),114
pi=F(22,7)
K=pi*F(5,2)
def price(p):
    assert p>=2 and p%2==0
    filt=24*(pi**2/32)**9
    leak=(up(F(4*6*108,9*100*(p-1)**2))+up(F(3))*filt)**2
    eps=filt+K/27000+F(1,10**8)+(K/1000)**2+F(3,16*40000)+leak/2
    assert c+2*eps<F(41,100)
    gain=(2*eps+up((c+2*eps)/100000))/c/a
    t=F(8,21)
    lam=(3+t+up((3+t)**2-8))/2
    scale=up(lam*45/29)
    err=scale*up(S*(c+2*eps)/(a*2222)+(2*eps*up(F(S))+up(F(2))*pi/4096)**2)+gain+up(t*F(2,10**8))/a
    return leak,((1+(2*eps/c+F(16,1000))/a)*err+F(25,10000))**2+2/F(27,10)**8+F(1,10**8)
def pack(windows):
    if len(windows)!=100000: raise ValueError
    if sum(map(len,windows))>100000 or any(type(k)!=int or not 1<=k<=9 for w in windows for k in w): raise ValueError
    out=[]
    for j in range(45):
        n=2222
        clicks=[k for w in windows[j*2222:j*2222+n] for k in w]
        if len(clicks)>n: return None
        out.extend(clicks+[0]*max(0,n-len(clicks)))
    return out, sum(map(len,windows))
if __name__=='__main__':
    for p in (100,120,160,200,300,1000):
        leak,bound=price(p)
        print('period',p,'leak ppb',-(-leak*10**9//1),'risk ppm',-(-bound*10**6//1))
    assert price(120)[1]<F(1,8)
    assert 45*2*F(1,2)**(2222//4)<F(1,10**8)
    data=[()]*100000
    data[0]=(1,3)
    data[-1]=(4,)*12
    out,n=pack(data)
    assert len(out)==99990 and out[:3]==[1,3,0] and n==14
    data[0]=(1,)*2223
    assert pack(data) is None
    print('multi-hit packing, remainder gain and overflow passed')

def train_state(windows,decoder,pick=None):
    from secrets import randbelow
    item=pack(windows)
    if item is None: return (F(1,3),)*3+(F(0),)*6
    out,n=item
    rows=[decoder['block'](out[i:i+2222]) for i in range(0,99990,2222)]
    live=decoder['survivors'](rows,8)
    j=live[(pick or randbelow)(len(live))]
    gain=max(a,min(F(1),F(n,100000)/c))
    return decoder['physical'](rows[j],gain)[0]
