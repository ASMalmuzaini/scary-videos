"""python3 audio.py EP : music by mood + sfx from episode.json -> mix.wav"""
import sys,json,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
D=f'../episodes/{sys.argv[1]}'; ep=json.load(open(D+'/episode.json')); TL=json.load(open(D+'/tl.json')); T=TL['T']; T[0][1]=0
sr=48000;N=int(TL['end']*sr);R=np.random.RandomState(len(ep['title']))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
tt=lambda d:np.arange(int(d*sr))/sr; no=lambda d:R.normal(0,1,int(d*sr))
def add(b,t,x,g=1.):
    i=max(0,int(t*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5): q=tt(d);f=hz(m);return (np.sin(2*np.pi*f*q)+.45*np.sin(4*np.pi*f*q)*np.exp(-q*8)+.2*np.sin(6*np.pi*f*q)*np.exp(-q*14))*np.exp(-q*7)*np.minimum(1,q*400)
def bass(m,d=.4): q=tt(d);f=hz(m);return np.tanh(1.6*np.sin(2*np.pi*f*q))*np.exp(-q*6)*np.minimum(1,q*300)
def bell(m,d=1.4): q=tt(d);f=hz(m);return (np.sin(2*np.pi*f*q)+.3*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*5))*np.exp(-q*3)
kick=lambda:(lambda q:np.sin(2*np.pi*(48*q+5*(1-np.exp(-q*30))))*np.exp(-q*13))(tt(.3)); hat=lambda:hp(no(.05),7000)*np.exp(-tt(.05)*90); snap=lambda:bp(no(.12),1200,4500)*np.exp(-tt(.12)*45)
# mood: bpm, root, chords (semitones), scale
MO=dict(bouncy=(124,60,[(0,4,7),(5,9,12),(7,11,14),(0,4,7)],[0,2,4,7,9,12]),sneaky=(104,57,[(0,3,7),(5,8,12),(7,11,14),(0,3,7)],[0,3,5,7,8,12]),sweet=(88,62,[(0,4,7),(9,12,16),(5,9,12),(7,11,14)],[0,2,4,7,9,12]),spooky=(84,52,[(0,3,7),(1,5,8),(0,3,7),(-1,3,6)],[0,1,3,7,8,12]),epic=(112,55,[(0,3,7),(8,12,15),(3,7,10),(10,14,17)],[0,3,5,7,10,12]))
bpm,root,ch,sc=MO[ep.get('mood','bouncy')]; b=60/bpm; mus=np.zeros(N); fx=np.zeros(N); t=0;k=0;soft=ep.get('mood') in('sweet','spooky')
while t<TL['end']-.8:
    c=ch[(k//4)%4]; beat=k%4
    if soft:
        for j in range(2): add(mus,t+j*b/2,pluck(root+12+c[(k+j*2)%3],.9),.16)
        if beat==0: add(mus,t,bass(root-12+c[0],1.2),.22)
        if R.rand()<.45: add(mus,t,bell(root+24+R.choice(sc)),.05)
    else:
        add(mus,t,bass(root-12+(c[0] if beat%2==0 else c[2]-12)),.26)
        for n in c: add(mus,t+b/2,pluck(root+n+12,.3),.09)
        if R.rand()<.7: add(mus,t+(b/2 if R.rand()<.4 else 0),pluck(root+24+R.choice(sc),.35),.09)
        add(mus,t,kick(),.26 if beat%2==0 else 0); add(mus,t,snap(),.10 if beat%2 else 0); add(mus,t+b/2,hat(),.05)
    t+=b;k+=1
sw=lambda f0,f1,d,v=0:(lambda q:np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(q/d)*(1+v*np.sin(2*np.pi*7*q)))/sr)*np.sin(np.pi*np.minimum(1,q/d))**.5)(tt(d))
def SFX(n):
    if n=='up': return sw(300,1500,.8,.03)*.28
    if n=='boing': q=tt(.5);return np.sin(2*np.pi*np.cumsum(180+160*np.exp(-q*5)*np.sin(2*np.pi*13*q))/sr)*np.exp(-q*6)*.5
    if n=='bonk': q=tt(.35);return (np.sin(2*np.pi*210*q)+.6*np.sin(2*np.pi*520*q))*np.exp(-q*17)*.8+np.pad(lp(no(.1),1500)*.5,(0,len(q)-int(.1*sr)))
    if n=='clang': q=tt(1.2);return sum(np.sin(2*np.pi*f*q)*np.exp(-q*a) for f,a in((310,5),(823,6),(1377,8),(2210,11)))*.22
    if n=='ding': return bell(88,1.2)*.3
    if n=='pop': q=tt(.09);return np.sin(2*np.pi*np.cumsum(420+5200*q)/sr)*np.exp(-q*30)*.55
    if n=='coin': return np.concatenate([bell(83,.08),bell(88,.7)])*.3
    if n=='heart': return sum(np.pad(bell(m,1.2),(int(i*.09*sr),int((3-i)*.09*sr))) for i,m in enumerate((72,76,79,84)))*.17
    if n=='sad': return np.concatenate([(lambda q,f:lp(np.sign(np.sin(2*np.pi*f*q*(1+.004*np.sin(35*q)))),1100)*np.minimum(1,q*30)*np.minimum(1,(q[-1]-q)*18))(tt(d),f) for f,d in((233,.24),(220,.24),(208,.24),(196,.7))])*.17
    if n=='sneak': return np.concatenate([np.pad(pluck(m,.2),(0,int(.03*sr))) for m in(57,60,56,59)])*.32
    if n=='knock': k_=lambda:(lambda q:(np.sin(2*np.pi*170*q)+.5*np.sin(2*np.pi*390*q))*np.exp(-q*38))(tt(.17));return np.concatenate([k_(),k_(),k_()])*.7
    if n=='sneeze': return np.concatenate([bp(no(.28),600,2500)*np.linspace(0,.35,int(.28*sr)),bp(no(.45),900,6000)*np.exp(-tt(.45)*8)])*.75
    if n in('cheer','gasp'): d=1.6 if n=='cheer' else .7;q=tt(d);return bp(no(d),500,2600)*np.sin(np.pi*q/d)**.7*(1+.4*np.sin(2*np.pi*9*q))*.16
    if n=='plane': q=tt(2.4);return lp(no(2.4),700)*np.sin(np.pi*q/2.4)*.5
    if n=='car': q=tt(1.1);return lp(np.sign(np.sin(2*np.pi*np.cumsum(70+60*q)/sr)),500)*np.sin(np.pi*q/1.1)*.22
    if n=='thunder': return lp(no(2),260)*np.exp(-tt(2)*2)*1.4
    if n=='boom': q=tt(1.6);return np.sin(2*np.pi*(40*q+2*(1-np.exp(-q*12))))*np.exp(-q*2.4)*.9
    if n=='zap': q=tt(.28);return (np.sign(np.sin(2*np.pi*120*q))*.5+no(.28)*.5)*(R.rand(len(q))>.4)*np.exp(-q*11)*.28
    if n=='clunk': q=tt(.4);return (np.sin(2*np.pi*95*q)+.5*np.sin(2*np.pi*240*q))*np.exp(-q*16)*.8+np.pad(bp(no(.05),1500,5000)*.35,(0,len(q)-int(.05*sr)))
    if n=='whisper': q=tt(1.8);return bp(no(1.8),1800,5200)*np.sin(np.pi*q/1.8)*(.4+.6*np.abs(np.sin(2*np.pi*3.1*q))**2)*.16
    if n=='steps':
        z=np.zeros(int(3.9*sr))
        for i in range(16): p=lp(no(.09),900)*np.exp(-tt(.09)*45);k=int(i*.235*sr);z[k:k+len(p)]+=p*1.3
        return z
    if n=='lamps':
        z=np.zeros(int(2.6*sr))
        for i in range(22): p=np.sin(2*np.pi*(1500+R.rand()*1500)*tt(.12))*np.exp(-tt(.12)*45);k=int((i/22)**.8*2.3*sr);z[k:k+len(p)]+=p*.16
        return z
    if n=='riser': q=tt(1.6);return bp(no(1.6),300,4000)*(q/1.6)**3*.4
    if n=='sting': q=tt(2.2);return sum(np.sin(2*np.pi*f*q+2*np.sin(2*np.pi*7*q)) for f in(622,659,880,932))*np.exp(-q*2)*.12+np.pad(np.sin(2*np.pi*42*tt(1.2))*np.exp(-tt(1.2)*3)*.8,(0,len(q)-int(1.2*sr)))
    if n=='beat': q=tt(.9);z=np.sin(2*np.pi*46*q)*np.exp(-q*14);z[int(.22*sr):]+=np.sin(2*np.pi*42*q[:len(z)-int(.22*sr)])*np.exp(-q[:len(z)-int(.22*sr)]*15)*.7;return z*.9
    if n=='lock': return np.concatenate([bp(no(.06),1200,5000)*.6,np.zeros(int(.09*sr)),(np.sin(2*np.pi*140*tt(.3))*np.exp(-tt(.3)*18)+np.pad(bp(no(.05),900,4000),(0,int(.25*sr))))*.8])
    if n=='swoosh': q=tt(1.);return bp(no(1.),150,1400)*np.sin(np.pi*q)**2*.6
    if n=='phone': return np.concatenate([np.sin(2*np.pi*425*tt(.5))*.18,np.zeros(int(.2*sr)),np.sin(2*np.pi*425*tt(.35))*.18])
    if n=='brush': q=tt(1.5);return bp(no(1.5),2500,7000)*(.5+.5*np.sin(2*np.pi*5.5*q))*.2
    if n=='tick': return np.concatenate([np.pad(bp(no(.02),2500,7000)*1.2,(0,int(.48*sr))) for _ in range(5)])*.5
    if n=='waves': q=tt(4.);return (lp(no(4.),900)*.5+bp(no(4.),900,4000)*.12)*np.sin(np.pi*q/4)*(.55+.45*np.sin(2*np.pi*.55*q-1))*.7
    if n=='gull':
        z=np.zeros(int(1.3*sr))
        for i in range(3): d=.3;q=tt(d);p=np.cumsum(1500-1500*np.abs(q/d-.3)+60*np.sin(2*np.pi*28*q));w=(np.sin(2*np.pi*p/sr)+.4*np.sin(4*np.pi*p/sr))*np.sin(np.pi*q/d);k=int(i*.38*sr);z[k:k+len(w)]+=w*.14
        return z
    if n=='horn': q=tt(1.9);return lp(sum(np.sign(np.sin(2*np.pi*f*q)) for f in(87,110)),620)*np.minimum(1,q*6)*np.minimum(1,(1.9-q)*3)*.16
    if n in('ring','ringfar'):
        q=tt(1.);o_=(np.sin(2*np.pi*1180*q)+.7*np.sin(2*np.pi*1490*q)+.3*np.sin(2*np.pi*2950*q))*(np.sin(2*np.pi*22*q)>-.2)*np.minimum(1,q*60)*np.minimum(1,(1-q)*6)
        return lp(o_,520)*1.5 if n=='ringfar' else o_*.17
    if n=='coo': 
        a_=[];
        for f,d in((330,.16),(420,.34),(340,.22)): q=tt(d);a_+=[np.sin(2*np.pi*f*q+1.4*np.sin(2*np.pi*24*q))*np.sin(np.pi*q/d)*.3,np.zeros(int(.03*sr))]
        return np.concatenate(a_)
    if n=='meow': d=.65;q=tt(d);f=520+420*np.sin(np.pi*(q/d)**.7);p=2*np.pi*np.cumsum(f)/sr;return bp(sum(np.sin(p*h)/h for h in range(1,7)),600,3200)*np.sin(np.pi*q/d)**.6*.42
    if n=='gavel': k_=lambda:(np.sin(2*np.pi*260*tt(.2))+.6*np.sin(2*np.pi*610*tt(.2)))*np.exp(-tt(.2)*32)*.8;return np.concatenate([k_(),k_()])
    if n=='flutter': q=tt(1.3);return bp(no(1.3),500,3000)*np.abs(np.sin(2*np.pi*13*q))**2*np.sin(np.pi*q/1.3)**.6*.45
    if n=='waah':
        z=[]
        for i in range(2): d=.6;q=tt(d);f=430+130*np.sin(np.pi*q/d)+14*np.sin(2*np.pi*9*q);p=2*np.pi*np.cumsum(f)/sr;z+=[bp(sum(np.sin(p*h)/h for h in range(1,9)),700,3400)*np.sin(np.pi*q/d)**.5*.36,np.zeros(int(.12*sr))]
        return np.concatenate(z)
    if n=='patter':
        z=np.zeros(int(2.2*sr))
        for i in range(17): p=(np.sin(2*np.pi*(300+90*(i%3))*tt(.06)))*np.exp(-tt(.06)*70);k=int((i*.122+.02*R.rand())*sr);z[k:k+len(p)]+=p*.45
        return z
    if n=='splat': q=tt(.5);return lp(no(.5),900)*np.exp(-q*11)*1.2+np.sin(2*np.pi*np.cumsum(300*np.exp(-q*8)+60)/sr)*np.exp(-q*10)*.4
    if n=='fall': return sw(1300,240,1.3,.02)*.26
    if n=='cork': q=tt(.12);return np.concatenate([np.sin(2*np.pi*np.cumsum(500+6000*q)/sr)*np.exp(-q*26)*.5,np.pad(bell(84,1.2),(0,0))*.16])
    if n=='vac': q=tt(1.4);return lp(np.sign(np.sin(2*np.pi*np.cumsum(130+60*np.minimum(1,q*3))/sr)),900)*np.sin(np.pi*q/1.4)**.5*.10+bp(no(1.4),900,3000)*np.sin(np.pi*q/1.4)*.12
    if n=='bubbles':
        z=np.zeros(int(2.2*sr))
        for i in range(14): q=tt(.1);p=np.sin(2*np.pi*np.cumsum(350+R.rand()*400+2600*q)/sr)*np.exp(-q*32);k=int(R.rand()*2.*sr);z[k:k+len(p)]+=p*.2
        return z
    if n=='bikebell': return np.concatenate([bell(93,.16),bell(93,.7)])*.3
    if n=='breath': q=tt(1.5);return (bp(no(1.5),500,1800)*np.sin(np.pi*np.clip(q/.6,0,1))*.12+lp(no(1.5),900)*np.sin(np.pi*np.clip((q-.6)/.9,0,1))**.8*.55)
    if n=='crunch': return np.concatenate([bp(no(.16),900,4200)*np.exp(-tt(.16)*14)*(R.rand(int(.16*sr))>.35),np.zeros(int(.22*sr)),bp(no(.2),700,3600)*np.exp(-tt(.2)*13)*(R.rand(int(.2*sr))>.35)])*.8
    if n=='crack': q=tt(.5);return bp(no(.5),1500,7000)*(np.exp(-q*40)+.7*np.exp(-np.abs(q-.13)*60)+.5*np.exp(-np.abs(q-.24)*50))*.7
    if n=='pat': q=tt(.3);return lp(no(.3),420)*np.exp(-q*22)*3+bp(no(.3),800,3000)*np.exp(-q*30)*.35
    if n=='water': q=tt(1.6);return hp(no(1.6),2600)*(.6+.4*np.abs(np.sin(2*np.pi*9*q)))*np.sin(np.pi*q/1.6)**.4*.13+lp(no(1.6),700)*np.sin(np.pi*q/1.6)*.12
    if n=='drop': q=tt(.16);return np.sin(2*np.pi*np.cumsum(700+3200*q)/sr)*np.exp(-q*30)*.45
    if n=='scratch': q=tt(1.7);return bp(no(1.7),700,3600)*np.abs(np.sin(2*np.pi*2.6*q))**1.5*np.sin(np.pi*q/1.7)**.4*.30
    if n=='creak': q=tt(1.3);return bp(np.sign(np.sin(2*np.pi*np.cumsum(38+26*np.sin(np.pi*q/1.3))/sr)),300,1800)*np.sin(np.pi*q/1.3)*.35
    if n=='end': return np.concatenate([np.pad(pluck(m,.16),(0,0)) for m in(72,67)]+[pluck(60,.7)+bass(48,.7)])*.35
    return np.zeros(10)
for l,f,n in ep.get('sfx',[]): add(fx,T[l][1]+f*(T[l][2]-T[l][1]),SFX(n))
cuts={round(T[s['line']][1]+s.get('from',0)*(T[s['line']][2]-T[s['line']][1]),2) for s in ep['shots']}
for c in ([] if ep.get('quietcuts') else cuts):
    if c>.1: q=tt(.22);add(fx,c-.11,bp(no(.22),700,4500)*np.sin(np.pi*q/.22)**2,.07)
if not ep.get('music'): mus[:]=0  # the user wants no music: voice and sound effects only
if ep.get('ambience')=='rain':
    g=np.ones(N)
    for s_ in ep['shots']:
        if s_['set'] in('den','room','classroom','silent'):
            t0=T[s_['line']][1]+s_.get('from',0)*(T[s_['line']][2]-T[s_['line']][1]);t1=T[s_['line']][1]+min(1,s_.get('to',1))*(T[s_['line']][2]-T[s_['line']][1]);g[int(t0*sr):int(t1*sr)]=.02 if s_['set']=='silent' else .35
    n_=R.normal(0,1,N);fx+=(hp(n_,2200)*.035+bp(n_,300,1400)*.03)*uf(g,4000)+bp(R.normal(0,1,N),90,320)*.05*(.6+.4*np.sin(2*np.pi*.11*np.arange(N)/sr))
q_=np.arange(N)/sr
def gate(): # episode.json "gate": 1 = wind is quieter in 'room' shots and almost gone in 'silent' ones
    if not ep.get('gate'): return 1
    g=np.ones(N)
    for s_ in ep['shots']: g[int(T[s_['line']][1]*sr):int(T[s_['line']][2]*sr)]={'silent':.12,'room':.45}.get(s_['set'],1.2)
    return uf(g,9600)
if ep.get('ambience')=='hum': fx+=(np.sin(2*np.pi*100*q_)+.5*np.sin(2*np.pi*200*q_))*.012+lp(R.normal(0,1,N),220)*.10
if ep.get('ambience')=='wind': w_=.55+.3*np.sin(2*np.pi*.13*q_)+.15*np.sin(2*np.pi*.31*q_+1); fx+=(bp(R.normal(0,1,N),180,620)*.09*w_+bp(R.normal(0,1,N),700,1100)*.035*w_**2)*gate()
if ep.get('ambience')=='road': fx+=lp(R.normal(0,1,N),190)*.22*(.8+.2*np.sin(2*np.pi*.3*q_))+bp(R.normal(0,1,N),400,1200)*.02
if ep.get('ambience')=='drip':
    fx+=lp(R.normal(0,1,N),260)*.07
    for t_ in np.arange(.8,TL['end']-1,1.9): p=tt(.12);add(fx,t_+R.rand()*.4,np.sin(2*np.pi*np.cumsum(900+3000*p)/sr)*np.exp(-p*40),.16)
v,_=sf.read(D+'/vo0.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,80);v/=np.abs(v).max();v=np.tanh(2*v)/np.tanh(2)*.8
e=uf(np.abs(v),4800);duck=1-.62*np.clip(e/.08,0,1)
ir=R.normal(0,1,int(.7*sr))*np.exp(-tt(.7)*8);ir/=np.sqrt((ir**2).sum())
m=mus*duck*.62+fx*(.45+.55*duck); o=v+m; w=fftconvolve(mus*.5+fx,ir)[:N]*.12*duck
o=np.stack([o+w,o+np.roll(w,500)],1);o=np.tanh(o*1.1);o[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))[:,None];o/=np.abs(o).max()*1.06;sf.write(D+'/mix.wav',o,sr)
rms=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',rms(v),'music+fx',rms(m))
