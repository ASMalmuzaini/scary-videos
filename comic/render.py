import sys,json,subprocess,os,re,cv2
EP=sys.argv.pop(1); D=f'../episodes/{EP}'; sys.path.insert(0,D); os.makedirs(D,exist_ok=True)
from comic_scenes import *
TL=json.load(open(D+'/tl.json')); T=TL['T']; T[0][1]=0
caps=[];cur=[]
for w in TL['caps']:
    if cur and (w[3]!=cur[0][3] or len(cur)>=3 or cur[-1][2][-1] in '.,?:' or sum(len(q[2]) for q in cur)+len(w[2])>15): caps.append(cur);cur=[]
    cur.append(w)
caps.append(cur)
yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-540)/760)**2+((yy-860)/1180)**2)
VIG=cv2.merge([(255*np.clip(1.08-.62*np.clip(d-.35,0,None)**1.4,.18,1)).astype(np.uint8)]*3)
r=np.random.RandomState(0); GR=[]
for i in range(5):
    n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.9); n2=cv2.resize(r.normal(0,1,(H//6,W//6)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    GR.append(cv2.merge([np.clip(236+n*22+n2*5,0,255).astype(np.uint8)]*3))
def caption(c,t):
    for i,g in enumerate(caps):
        end=g[-1][1]+.25
        if i+1<len(caps): end=caps[i+1][0][0]-.04 if caps[i+1][0][3]==g[0][3] else min(end,caps[i+1][0][0]-.04)
        if g[0][0]-.04<=t<end:
            c.select_font_face('Archivo Black'); c.set_font_size(92); ws=[re.sub(r'[,.:]','',w[2]).upper() for w in g]
            lines=[];L=[]
            for w,x in zip(g,ws):
                wd=c.text_extents(x)[4]
                if L and sum(q[2]+30 for q in L)+wd>900: lines.append(L);L=[]
                L.append((w,x,wd))
            lines.append(L); y=1510-(len(lines)-1)*50
            for L in lines:
                X=540-(sum(q[2] for q in L)+30*(len(L)-1))/2
                for w,x,wd in L:
                    a=(t-w[0]+.04)/.13
                    if a>0:
                        s=1+.13*(1-ease(a)); on=t<w[1]+.02; c.save(); c.translate(X+wd/2,y); c.transform(C.Matrix(1,0,-.08,1,0,0)); c.scale(s,s); c.move_to(-wd/2,0); c.text_path(x); c.set_line_join(C.LINE_JOIN_ROUND)
                        c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*((1,.80,.30) if on else (1,1,.96))); c.fill(); c.restore()
                    X+=wd+30
                y+=104
def frame(i,n0,n1):
    t=i/30; 
    for s in T:
        if s[1]<=t<s[2]: break
    st,en=s[1],s[2]; u=(t-st)/(en-st); S['boil']=int(t*8)%4+int(t*8)%3*.4; S['k']=1
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(sf); c.set_antialias(C.ANTIALIAS_GOOD); c.save(); F[s[0]](c,t,u,en-st); c.restore()
    del c; a=np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4); a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)
    a=cv2.multiply(a,VIG,scale=1/255); a=cv2.multiply(a,GR[int(t*12)%5],scale=1/225)
    # quick ink-black dip on cuts
    k=min(1,.35+(t-st)/.10) if st>0 else 1
    rem=TL['end']-t
    if s is T[-1] and rem<.45 and not globals().get('LOOP'): k=0  # LOOP=1 in comic_scenes.py: no black at the end
    if k<1: a=cv2.convertScaleAbs(a,alpha=k)
    b=cv2.cvtColor(a,cv2.COLOR_RGB2BGRA); sf=C.ImageSurface.create_for_data(memoryview(b).cast('B') if 0 else bytearray(b.tobytes()),C.FORMAT_RGB24,W,H); c=C.Context(sf); caption(c,t); sf.flush()
    return cv2.cvtColor(np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
if sys.argv[1]=='still':
    ims=[]
    for t in sys.argv[3:]: ims.append(frame(int(float(t)*30),0,0))
    ims=[cv2.resize(a,(540,960),interpolation=cv2.INTER_AREA) for a in ims]; n=4
    while len(ims)%n: ims.append(ims[0]*0)
    cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]),cv2.COLOR_RGB2BGR),[1,90])
else:
    name=sys.argv[2]
    s=[q for q in T if q[0]==name][0]; a=math.ceil(s[1]*30-1e-6); b=math.ceil(s[2]*30-1e-6)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 {D}/tmp_{name}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i,a,b).tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(f'{D}/tmp_{name}.mp4',f'{D}/sc_{name}.mp4')
