"""python3 vo.py EP : narration + word timing from episodes/EP/ep.py (L, VOICE)"""
import sys,json,re,importlib.util,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
D=f'../episodes/{sys.argv[1]}'; sys.path.insert(0,D); sys.path.insert(0,'.')
if os.path.exists(D+'/episode.json'):
    class story: pass
    e=json.load(open(D+'/episode.json')); story.L=e['lines']; story.VOICE=e['voice']; story.SPEED=e['speed']
else: import story
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); sr=24000
out=[np.zeros(int(.25*sr))];t=.25;T=[];caps=[]
for i,q in enumerate(story.L):
    s,x,p=q[:3]; sp=q[3] if len(q)>3 and q[3] else story.SPEED; vc=q[4] if len(q)>4 else story.VOICE
    a,_=k.create(x,voice=vc,speed=sp,lang='en-us'); j=np.where(np.abs(a)>.012)[0]; a=a[max(0,j[0]-400):j[-1]+1600]; d=len(a)/sr
    w=x.split(); W=np.array([len(re.sub(r'\W','',z))+1.6 for z in w]); cum=np.concatenate([[0],np.cumsum(W)])/W.sum()
    env=np.convolve(np.abs(a),np.ones(480)/480,'same'); m=env<.010; gaps=[];st=None
    for n in range(0,len(m),60):
        if m[n] and st is None: st=n
        if not m[n] and st is not None:
            if (n-st)/sr>.05 and st/sr>.12: gaps.append((st/sr,n/sr))
            st=None
    pi=[n for n,z in enumerate(w[:-1]) if z[-1] in ',.:?']
    # monotone assignment of punctuation to pauses
    best={(-1,-1):(0,[])}
    tot=sum(g[1]-g[0] for g in gaps); sd=max(.2,d-tot)
    def exp(n,g): return cum[n+1]*sd+sum(h[1]-h[0] for h in gaps if h[1]<=g[0]+1e-6)
    res={-1:(0,[])}
    for n in pi:
        new={}
        for last,(c,L_) in res.items():
            for gi in range(last+1,len(gaps)):
                g=gaps[gi]; cc=c+abs(exp(n,g)-g[0])-1.2*min(.5,g[1]-g[0])
                if gi not in new or cc<new[gi][0]: new[gi]=(cc,L_+[(n,g)])
        for last,(c,L_) in res.items():
            if last not in new or c+.12<new[last][0]: new[last]=(c+.12,L_)
        res=new
    asg=min(res.values(),key=lambda z:z[0])[1]
    segs=[];a0=0;b0=0
    for n,g in asg: segs.append((a0,n+1,b0,g[0]));a0=n+1;b0=g[1]
    segs.append((a0,len(w),b0,d-.05))
    for i0,i1,t0,t1 in segs:
        c=np.concatenate([[0],np.cumsum(W[i0:i1])]);c/=c[-1]
        for n in range(i0,i1): caps.append((round(t+t0+(t1-t0)*c[n-i0],3),round(t+t0+(t1-t0)*c[n-i0+1],3),w[n],i))
    rate=[(b-a_)/W[x0:x1].sum() for x0,x1,a_,b in segs]
    print(s,'%.2fs'%d,'segs',[(' '.join(w[a_:b]),round(c_,2),round(e,2)) for a_,b,c_,e in segs],'RATE?' if max(rate)>2.6*min(rate) else '')
    T.append((s,t,t+d+p,t+d)); out+=[a,np.zeros(int(p*sr))]; t+=len(a)/sr+int(p*sr)/sr
sf.write(D+'/vo0.wav',np.concatenate(out),sr); json.dump(dict(T=T,caps=caps,end=t),open(D+'/tl.json','w')); print('TOTAL',round(t,1))
