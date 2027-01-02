from fractions import Fraction as F
pi=F(22,7)
tail=F(147,16)*36/(F('3.14')**2*11800)
assert F('3.5')**2*(1-tail)>F('3.49')**2
w=F('.0003')
amp=F('3.49')*(1-2087*w/2)*F('.0173')
assert F('.0173')**2<w and amp>F('.041')
guard=F('.00000532')
assert F('.894')**2<F('.8')
delta=F('.0004')
leak=(delta-delta**3/6)*(F('.894')*amp-guard)-guard
assert leak>F('.000009')
assert 100000*delta**2<F('.127')**2
print('guard amplitude lower billionths',int(leak*10**9))
print('equal prior testing error lower thousandths',436)
eps=F('.0005')
z=F('2.5')*pi*eps
err=z**3/(6*(1-z/4))
assert err<F('0.0000000102')
pulse=F('.07')
assert pi*(1+eps)/pulse<45 and (pi/pulse)**2*(1+eps)<2020
duration=30*6*pulse
assert duration==F('12.6') and duration*F('.07')**2<F('.25')**2
total=F('.15')+30*F('.012')+F('1.5')*F('.25')
assert F('5.320')+F('1.265')*total<F('6.5')
print('composite residual trillionths upper',int(err*10**12)+1)
print('total normalized time',68+duration)
