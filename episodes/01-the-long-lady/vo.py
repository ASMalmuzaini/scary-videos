import json,numpy as np,soundfile as sf,re,subprocess
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=[ # scene, text, pause after
('wave',"Every night, my little brother waves at someone outside the window.",.30),
('tower',"We live on the ninth floor.",.65),
('boy',"When I asked who it was, he smiled, and said: the long lady.",.45),
('climb',"She climbs one floor higher, every night.",.60),
('prints',"So the next morning, I checked the glass. It was covered in handprints.",.35),
('wipe',"I wiped one, and it smeared.",.40),
('shock',"They were on the inside.",.75),
('bed',"That night, I held him close, and we watched that window until sunrise. Nothing came.",.40),
('relief',"See? I whispered. She's gone.",.50),
('lookup',"But he wasn't looking at the window. He was looking up.",.45),
('bwave',"And he waved.",.85),
('lady',"Something waved back.",2.0)]
sr=24000;out=[np.zeros(int(.25*sr))];t=.25;T=[];caps=[]
for i,(s,x,p) in enumerate(L):
    a,_=k.create(x,voice='am_michael',speed=.86 if s not in('shock','bwave','lady') else .78,lang='en-us')
    e=np.abs(a)>.012; j=np.where(e)[0]; a=a[max(0,j[0]-400):j[-1]+1600]
    d=len(a)/sr
    # find silences to anchor words after punctuation
    w=x.split(); W=[len(re.sub(r'\W','',q))+1.6 for q in w]
    env=np.convolve(np.abs(a),np.ones(480)/480,'same'); q=env<.012
    gaps=[];st=None
    for n in range(0,len(q),120):
        if q[n] and st is None: st=n
        if not q[n] and st is not None:
            if n-st>.11*sr and st>.1*sr: gaps.append((st/sr,n/sr))
            st=None
    pi=[n for n,q_ in enumerate(w[:-1]) if q_[-1] in ',.:?']
    gs=sorted(sorted(gaps,key=lambda g:g[0]-g[1])[:len(pi)])
    if len(gs)<len(pi): print('!!gaps',s,len(gs),len(pi)); 
    use=gs if len(gs)==len(pi) else []
    segs=[];a0=0;b0=0
    for n,g in zip(pi,use): segs.append((a0,n+1,b0,g[0]));a0=n+1;b0=g[1]
    segs.append((a0,len(w),b0,d-.05))
    for (i0,i1,t0,t1) in segs:
        c=np.cumsum([0]+W[i0:i1]);c=c/c[-1]
        for n in range(i0,i1): caps.append((round(t+t0+(t1-t0)*c[n-i0],3),round(t+t0+(t1-t0)*c[n-i0+1],3),w[n],i))
    T.append((s,t,t+d+p,t+d)); out+= [a,np.zeros(int(p*sr))]; t+=len(a)/sr+int(p*sr)/sr
sf.write('vo0.wav',np.concatenate(out),sr)
json.dump(dict(T=T,caps=caps,end=t),open('tl.json','w'))
for q in T: print(q)
print(t)
