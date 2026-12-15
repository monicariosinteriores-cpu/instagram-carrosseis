import numpy as np, wave, sys
sr=44100; D=40.5; N=int(sr*D); out=np.zeros(N)
def f(n): return 440*2**((n-69)/12)
def tone(freq,start,dur,amp,att=1.0,rel=1.5,harm=(1,.35,.15,.06)):
    n0=int(start*sr); L=int((dur+rel)*sr); t=np.arange(L)/sr
    w=sum(a*np.sin(2*np.pi*freq*k*t+0.3*k) for k,a in enumerate(harm,1))
    w+=0.5*np.sin(2*np.pi*freq*1.003*t)  # leve chorus
    env=np.minimum(1,t/att)*np.where(t<dur,1,np.exp(-(t-dur)/ (rel/3)))
    seg=w*env*amp; e=min(N,n0+L); out[n0:e]+=seg[:e-n0]
def bell(freq,start,amp):
    n0=int(start*sr); L=int(3*sr); t=np.arange(L)/sr
    w=(np.sin(2*np.pi*freq*t)+.3*np.sin(2*np.pi*freq*2*t)+.1*np.sin(2*np.pi*freq*3.01*t))*np.exp(-t*1.6)*np.minimum(1,t/0.008)
    e=min(N,n0+L); out[n0:e]+=(w*amp)[:e-n0]
# 1) tensão suave: Am F C G Am, 4 s cada, com arpejo
A=[(57,60,64),(53,57,60,64),(48,55,64),(43,50,59),(57,60,64)]
for i,ch in enumerate(A):
    s=0.2+i*4.0
    for n in ch: tone(f(n),s,4.0,0.05)
    for j,n in enumerate([ch[0]+12,ch[-1]+12,ch[1]+12,ch[-1]+12]):
        bell(f(n),s+j*1.0,0.045 if i>0 else 0.03)
# 2) respiração (20.6 a 35.6): F C G, 5 s cada, pad acompanha o ar
R=[(53,57,60,65),(48,55,60,64),(43,50,55,59)]
st=int(20.2*sr)
for i,ch in enumerate(R):
    s=20.6+i*5
    for n in ch: tone(f(n),s-0.4,5.0,0.06,att=1.6,rel=2.0)
    bell(f(ch[-1]+12),s,0.035)
tb=np.arange(N)/sr; x=(tb-20.6)%5
breath=np.where(x<2.5,np.sin(x/2.5*np.pi/2),np.cos((x-2.5)/2.5*np.pi/2))
mask=(tb>=20.6)&(tb<35.6)
gain=np.ones(N); gain[mask]=0.55+0.45*breath[mask]
# 3) resolução em Dó, fade
for n in (48,55,60,64,67): tone(f(n),35.6,4.0,0.05,att=1.2,rel=1.2)
bell(f(72),36.2,0.04); bell(f(79),37.4,0.03)
out*=gain
# reverb simples
L=int(2.2*sr); ir=np.random.default_rng(7).standard_normal(L)*np.exp(-np.arange(L)/sr*2.6); ir[0]=0
M=1<<int(np.ceil(np.log2(N+L))); wet=np.fft.irfft(np.fft.rfft(out,M)*np.fft.rfft(ir,M),M)[:N]
mix=out+0.06*wet
fade=np.ones(N); fade[:int(.5*sr)]=np.linspace(0,1,int(.5*sr)); fade[-int(2*sr):]=np.linspace(1,0,int(2*sr))
mix*=fade; mix=mix/np.max(np.abs(mix))*0.6
st=np.stack([mix,np.roll(mix,int(0.012*sr))],1)
with wave.open(sys.argv[1],'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype('<i2').tobytes())
