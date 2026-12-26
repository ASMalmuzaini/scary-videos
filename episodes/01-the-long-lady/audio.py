import json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
TL=json.load(open('tl.json')); T={s[0]:s for s in TL['T']}; sr=48000; N=int(TL['end']*sr); tt=np.arange(N)/sr; R=np.random.RandomState(1)
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
ir=R.normal(0,1,int(2.6*sr))*np.exp(-np.arange(int(2.6*sr))/sr*2.6); ir=lp(hp(ir,180),4200); ir/=np.sqrt((ir**2).sum())
rev=lambda x:fftconvolve(x,ir)[:N]
def env(p): return np.interp(tt,[a for a,_ in p],[b for _,b in p])
v,_=sf.read('vo0.wav'); v=resample_poly(v,2,1); v=np.pad(v,(0,max(0,N-len(v))))[:N]; v=hp(v,65); v=v+.35*lp(v,170); v=v/np.abs(v).max()
v=np.tanh(2.2*v)/np.tanh(2.2); vo=v*.80+rev(v)*.05
st=lambda k:T[k][1]
z=np.zeros(N); fx=z.copy(); wet=z.copy()
def add(b,t,x,g=1.):
    i=int(t*sr); 
    if i<0:x=x[-i:];i=0
    x=x[:N-i]; b[i:i+len(x)]+=x*g
E=lambda d,k:np.exp(-np.arange(int(d*sr))/sr*k); TT=lambda d:np.arange(int(d*sr))/sr
def thud(f=52,d=.7): q=TT(d); return np.sin(2*np.pi*(f*q+18*(1-np.exp(-q*25))/25*2))*E(d,7)+lp(R.normal(0,1,len(q)),500)*E(d,35)*.6
def box(f,d=2.2): q=TT(d); return (np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*5)+.15*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*11))*E(d,2.6)
lady0=st('lady')
# drone + strings
dr=sum(np.sin(2*np.pi*f*tt+i+.6*np.sin(2*np.pi*.07*(i+1)*tt))*a for i,(f,a) in enumerate([(36.7,.6),(55,.45),(73.4,.5),(73.9,.4),(110.4,.22),(116.5,.14)]))
ss=lp(sum(((tt*f*(1+.0015*np.sin(2*np.pi*4.7*tt+f)))%1-.5) for f in(146.8,155.6,220.5,233.1)),900)
bed=dr*.10*env([(0,0),(1.5,1),(st('bwave')-.1,1),(st('bwave')+.4,.12),(lady0,.0),(lady0+.55,1.6),(TL['end']-.45,1.8),(TL['end']-.42,.0)])
bed+=ss*env([(0,.0),(st('climb'),.012),(st('shock'),.05),(st('shock')+1.2,.07),(st('bed')+.3,.018),(st('relief'),.0),(st('lookup')+1.8,.01),(st('bwave'),.055),(st('bwave')+.5,.0),(lady0+.3,0),(lady0+.55,.16),(TL['end']-.45,.2),(TL['end']-.42,0)])
wind=bp(R.normal(0,1,N),180,700)*(.5+.5*np.sin(2*np.pi*.13*tt)**2); bed+=wind*.05
rn=hp(R.normal(0,1,N),1800); bed+=rn*env([(st('tower')-.02,0),(st('tower'),.028),(st('boy')-.02,.028),(st('boy'),.005),(st('climb'),.005),(st('climb')+.02,.03),(st('prints'),.03),(st('prints')+.03,.0)])
# music box (original motif)
for k,f in enumerate([587.3,698.5,554.4,440,466.2,587.3,415.3]): add(wet,.35+k*.62,box(f),.10)
for k,f in enumerate([698.5,554.4,466.2,440]): add(wet,st('boy')+.2+k*.85,box(f),.07)
for k,f in enumerate([587.3,698.5,880]): add(wet,st('relief')+.1+k*.6,box(f),.08)
for k,f in enumerate([587.3,554.4]): add(wet,st('bwave')+.5+k*.55,box(f*.995,2.5),.10)
# cuts
for s in TL['T'][1:]:
    if s[0]!='lady': q=TT(.45); add(fx,s[1]-.22,bp(R.normal(0,1,len(q)),300,2500)*np.sin(np.pi*q/.45)**3,.10)
s=T['climb']; d=s[2]-s[1]
for k in range(5): add(wet,s[1]+(k+.38)/5.1*d,thud(58),.42); add(fx,s[1]+(k+.12)/5.1*d,bp(R.normal(0,1,int(.3*sr)),1500,3800)*np.hanning(int(.3*sr)),.06)
s=T['prints']; d=s[2]-s[1]
for a in(0,.12,.24,.36,.46,.56,.64): add(wet,s[1]+(.52+a/1.75)*d+.02,thud(80,.35),.33)
s=T['wipe']; d=s[2]-s[1]
for k in range(5):
    q=TT(.26); f=900+260*(k%2)+300*q/.26; add(fx,s[1]+(k+.25)/5*d,np.sin(2*np.pi*np.cumsum(f)/sr)*np.hanning(len(q))*(.6+.4*np.sin(2*np.pi*70*q)),.045)
h=st('prints')+2.5
while h<st('shock')+2.0: add(fx,h,thud(46,.3),.40); add(fx,h+.2,thud(42,.3),.26); h+=.78 if h<st('shock') else .55
s=T['shock']; hit=s[1]+.33*(s[2]-s[1])
def boom(d=3.): q=TT(d); return np.sin(2*np.pi*(38*q+30*(1-np.exp(-q*12))/12))*E(d,1.8)+lp(R.normal(0,1,len(q)),900)*E(d,3.5)*.5
add(wet,hit,boom(),.55)
s=T['bed']; k=s[1]+.2
while k<st('relief')-.3: add(fx,k,bp(R.normal(0,1,int(.03*sr)),1800,5000)*E(.03,150),.30 if int(k*2)%2 else .2); k+=.42
# last reveal
q=TT(.9); add(wet,lady0-.62,bp(R.normal(0,1,len(q)),400,5000)*(q/.9)**3,.22)
add(wet,lady0+.28,boom(1.),.35); add(wet,lady0+.52,boom(3.),.8)
q=TT(TL['end']-.45-lady0-.52); scr=sum(np.sin(2*np.pi*f*q*(1+.05*q/3)+3*np.sin(2*np.pi*(6+i)*q)) for i,f in enumerate((932,988,1319,1397,1865)))
add(wet,lady0+.52,scr*(.35+.65*np.exp(-q*2.2)),.045)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(e/.09,0,1); duck[int(lady0*sr):]=np.maximum(duck[int(lady0*sr):],.62)
m=(bed+fx+wet*.75+rev(wet)*.35+rev(fx)*.10)*duck
rm=rev(wet+fx)*.3
o=vo+m; o=np.tanh(o*1.15); L=o+.10*np.roll(rm,240); Rr=o+.10*np.roll(rm,-0)*-1
o=np.stack([L,Rr],1); o*=env([(0,1),(TL['end']-.12,1),(TL['end'],0)])[:,None]; o/=np.abs(o).max()*1.06
sf.write('mix.wav',o,sr); rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for s in TL['T']: a,b=int(s[1]*sr),int(s[3]*sr); print(s[0],'vo %.0f bed %.0f'%(rms(vo[a:b]),rms(m[a:b])))
