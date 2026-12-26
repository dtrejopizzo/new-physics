"""Rational checks for the two conditional thermal settings in GCP9-10."""
from fractions import Fraction as F
def check(b):
    if not b:
        raise ArithmeticError("thermal ceiling")

def exponential_floor(x):
    y=z=F(1)
    for n in range(1,101):
        z*=x/n
        y+=z
    return y

h=F("6.62607015e-34")
kb=F("1.380649e-23")
E0=h/F("1e-10")
for detune,cut,temp,kelvin in [(0,F(".005"),F(".0003"),F(".000143")),
                               (1,F("-.5"),F(".03"),F(".0143"))]:
    check(kb*kelvin<E0*temp)
    check((detune+F(".01"))/temp>=F(100,3))
    check((detune+cut)/temp>=F(50,3))
    check(F(".01")-cut>=F(".005"))
    print("detuning",detune,"microkelvin example",int(kelvin*10**6))
alpha=F("4e-15")
beta=F("5.8e-8")
check(alpha*exponential_floor(F(100,3))>1)
check(beta*exponential_floor(F(50,3))>1)
sea=F(201600*7**7,4*8**8*25**7)/F("3.14159")
check(sea<F("1.30e-7"))
b=sea+5*beta+3*alpha
check(b<F("4.21e-7"))
startup=F("2.1e-9")
warm=F("8.5e-7")
check(2*b+b**2+startup<warm)
active=F("2e-7")
check(active**2>=10*alpha)
check(F("2.587589069")-56*warm>F("2.587"))
check(F("2.518020392")+56*(active+startup)<F("2.519"))
check(F("2.546376048")+56*(active+startup)<F("2.547"))
check(F(".998")*F("2.557088981")-56*warm>F("2.551"))
check(F("2.515")-F("2.481308917")-56*(warm+F(".0001"))>F(".028"))
print("low-tail upper x 1e12",1+int(sea*10**12))
print("loaded TV upper x 1e12",1+int((2*b+b**2+startup)*10**12))
print("comparator TV upper x 1e12",int((active+startup)*10**12))
print("PASS")
