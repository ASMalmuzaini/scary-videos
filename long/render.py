"""render.py EP still out.jpg T... | EP mid out.jpg [ids] | EP scene ID  (1920x1080, 30 fps)"""
import sys,json,subprocess,os,re,cv2
HERE=os.path.dirname(os.path.abspath(__file__)); EP=sys.argv.pop(1); D=f'{HERE}/../episodes/{EP}'; sys.path[:0]=[D,HERE]
from long_scenes import *
TL=json.load(open(D+'/tl.json')); T=TL['T']; T[0][1]=0
caps=[];cur=[]
for w in TL['caps']:
    if cur and (w[3]!=cur[0][3] or len(cur)>=6 or cur[-1][2][-1] in '.,?:' or sum(len(q[2])+1 for q in cur)+len(w[2])>30): caps.append(cur);cur=[]
    cur.append(w)
caps.append(cur); NOCAP={'dont','dont2'}
yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-960)/1180)**2+((yy-520)/760)**2)
VIG=cv2.merge([(255*np.clip(1.06-.55*np.clip(d-.45,0,None)**1.4,.18,1)).astype(np.uint8)]*3)
r=np.random.RandomState(0); GR=[]
for i in range(4):
    n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.9); n2=cv2.resize(r.normal(0,1,(H//6,W//6)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); GR.append(cv2.merge([np.clip(236+n*18+n2*4,0,255).astype(np.uint8)]*3))
def caption(c,t):
    for i,g in enumerate(caps):
        if T[g[0][3]][0] in NOCAP: continue
        end=g[-1][1]+.35
        if i+1<len(caps): end=min(end,caps[i+1][0][0]-.045) if caps[i+1][0][3]!=g[0][3] else caps[i+1][0][0]-.045
        if g[0][0]-.04<=t<end:
            c.select_font_face('Archivo Black'); c.set_font_size(56); ws=[re.sub(r'[,.:]','',w[2]).upper() for w in g]; wd=[c.text_extents(x)[4] for x in ws]; X=960-(sum(wd)+20*(len(ws)-1))/2
            c.set_line_join(C.LINE_JOIN_ROUND)
            for w,x,l in zip(g,ws,wd):
                if t>=w[0]-.04: c.move_to(X,1010); c.text_path(x); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(*((1,.80,.30) if t<w[1]+.02 else (1,1,.96))); c.fill()
                X+=l+20
def frame(i):
    t=i/30
    for s in T:
        if s[1]<=t<s[2]: break
    st,en=s[1],s[2]; u=(t-st)/(en-st); S['boil']=int(t*8)%4+int(t*8)%3*.4; S['k']=1
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(sf); c.set_antialias(C.ANTIALIAS_GOOD); c.save(); F[s[0]](c,t,u,en-st); c.restore()
    del c; a=cv2.cvtColor(np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2BGR); a=cv2.multiply(a,VIG,scale=1/255); a=cv2.multiply(a,GR[int(t*10)%4],scale=1/225)
    k=min(1,.35+(t-st)/.10) if st>0 else min(1,t/.5); rem=TL['end']-t
    if rem<.35: k=0
    if k<1: a=cv2.convertScaleAbs(a,alpha=k)
    b=bytearray(cv2.cvtColor(a,cv2.COLOR_BGR2BGRA).tobytes()); sf=C.ImageSurface.create_for_data(b,C.FORMAT_RGB24,W,H); c=C.Context(sf); caption(c,t); sf.flush()
    return cv2.cvtColor(np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2BGR)
def sheet(ts,out,n=4,lab=None):
    ims=[]
    for i,t in enumerate(ts):
        a=cv2.resize(frame(int(t*30)),(480,270),interpolation=cv2.INTER_AREA)
        if lab: cv2.putText(a,lab[i],(6,20),0,.55,(255,255,255),1,cv2.LINE_AA)
        ims.append(a)
    while len(ims)%n: ims.append(ims[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]),[1,88])
if sys.argv[1]=='still': sheet([float(x) for x in sys.argv[3:]],sys.argv[2],6)
elif sys.argv[1]=='mid':
    ids=sys.argv[3:] or [q[0] for q in T]; Z=[q for q in T if q[0] in ids]; ts=[];lab=[]
    for q in Z: ts+=[q[1]+(q[2]-q[1])*.25,q[1]+(q[2]-q[1])*.75]; lab+=[q[0]+' .25',q[0]+' .75']
    sheet(ts,sys.argv[2],6,lab)
else:
    s=[q for q in T if q[0]==sys.argv[2]][0]; a=math.ceil(s[1]*30-1e-6); b=math.ceil(s[2]*30-1e-6)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 {D}/tmp_{s[0]}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(f'{D}/tmp_{s[0]}.mp4',f'{D}/sc_{s[0]}.mp4')
