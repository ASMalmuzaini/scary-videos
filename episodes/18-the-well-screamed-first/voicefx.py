"""python3 voicefx.py : after vo.py. Adds a well echo to the well's lines and the two screams to vo0.wav"""
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
T={q[0]:q for q in json.load(open('tl.json'))['T']}; v,sr=sf.read('vo0.wav'); R=np.random.RandomState(4)
f=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
ir=R.normal(0,1,int(1.3*sr))*np.exp(-np.arange(int(1.3*sr))/sr*4.5); ir=f(ir,250,2400); ir/=np.sqrt((ir**2).sum())
def well(x): return .75*x+fftconvolve(x,ir)[:len(x)]*.8
def scream(d,f0=520):
    q=np.arange(int(d*sr))/sr; p=f0*(1+.55*np.minimum(1,q/.12)-.28*(q/d)**2)*(1+.018*np.sin(2*np.pi*7.5*q)+.012*np.cumsum(R.normal(0,1,len(q)))/np.sqrt(len(q))); ph=2*np.pi*np.cumsum(p)/sr
    s=sum(np.sin(h*ph+.3*h)/h**.7 for h in range(1,12) if h*f0*1.6<sr/2); s=f(s,900,1700)*1.2+f(s,2400,3900)*.7+f(s,450,800)*.5+f(R.normal(0,1,len(q)),1500,5000)*.35
    s=np.tanh(1.6*s/np.abs(s).max()*2); return s/np.abs(s).max()*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.18)
def add(t,x,g):
    i=int(t*sr); x=x[:len(v)-i]; v[i:i+len(x)]+=x*g
a,b=T['letgo'][1],T['letgo'][2]; i,j=int((a+.75)*sr),int(b*sr); v[i:j]=well(v[i:j])
a,b=T['hello'][1],T['hello'][2]; i,j=int((a+.35)*sr),int((a+(b-a)*.45)*sr); v[i:j]=well(v[i:j])
m=np.abs(v).max()
s=np.concatenate([scream(1.3),np.zeros(int(1.*sr))]); s=f(fftconvolve(s,ir)[:len(s)],250,1500); s/=np.abs(s).max()
q=np.arange(len(s))/sr; s*=np.where(q<.25,1,.45+.55*np.exp(-(q-.25)*12))   # step back when the narrator starts
print('voice',np.sqrt((v[int(.3*sr):int(1.8*sr)]**2).mean()),'scream under it',np.sqrt(((s*m*.42)[int(.35*sr):int(1.6*sr)]**2).mean()))
add(0,s,m*.42)
add(T['end'][3]-.02,scream(.95)*np.linspace(1,.75,int(.95*sr)),m*.5)
sf.write('vo0.wav',v,sr)
