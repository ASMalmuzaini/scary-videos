"""Vertical clip from a finished long video.
python3 clip.py EP OUT.mp4 "TOP LINE 1|TOP LINE 2" "LONG TITLE" id1 id2 ...   (ids = line ids in tl.json, kept in the given order;
id:w fits the whole width, for shots with big text; id:XxW fits a part W wide that starts at X; id:NNN crops from x=NNN instead of the middle, 420)
Neighbouring ids are joined without a cut. Needs videos/EP.mp4 (or SRC=/path)."""
import sys,json,os,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from setl import *
EP,OUT,TOP,TITLE=sys.argv[1:5]; ids=sys.argv[5:]; D=f'{HERE}/../episodes/{EP}'; SRC=os.environ.get('SRC',f'{HERE}/../videos/{EP}.mp4')
T=json.load(open(D+'/tl.json'))['T']; ix={q[0]:i for i,q in enumerate(T)}; T[0][1]=0; seg=[]
for q in ids:
    q,_,m=q.partition(':'); i=ix[q]
    if seg and seg[-1][2]==i-1 and seg[-1][3]==m: seg[-1][1]=T[i][2]; seg[-1][2]=i
    else: seg.append([T[i][1],T[i][2],i,m])
PW,PH=1080,1920; Y0=330
sf=C.ImageSurface(C.FORMAT_ARGB32,PW,PH); c=C.Context(sf); S['boil']=1
c.rectangle(0,0,PW,PH); fill(c,(.05,.11,.13))
for i in range(40): a=i/40*2*pi; brush(c,[(540+math.cos(a)*r,960+math.sin(a)*r) for r in(560,900,1300)],14,INK,.6,t0=.5,t1=1)
def t(s,y,z,col,edge=26,mx=1000):
    c.select_font_face('Archivo Black'); c.set_font_size(z); w=c.text_extents(s)[4]
    if w>mx: z*=mx/w; c.set_font_size(z); w=mx
    c.move_to(540-w/2,y); c.text_path(s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(edge); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
L=TOP.split('|'); t(L[0],170 if len(L)>1 else 240,100,(1,1,.95)); 
if len(L)>1: t(L[1],290,108,(1,.36,.26))
t('FULL STORY ON OUR CHANNEL',1500,58,(1,.80,.30),22); t(TITLE.upper(),1572,50,(1,1,.95),20)
for y in(Y0-7,Y0+1080-7+7): c.rectangle(0,y,PW,12); fill(c,INK)
c.set_operator(C.OPERATOR_CLEAR); c.rectangle(0,Y0,PW,1080); c.fill(); sf.write_to_png('/tmp/clip_frame.png')
f=[];n=len(seg); inp=[]
seg=[[a,b-.05,i,m] for a,b,i,m in seg] # never show a frame of the next shot
for i,(a,b,_,m) in enumerate(seg):
    inp+=['-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',SRC]; d=b-a
    g='scale=1080:-2,pad=1080:1080:0:(oh-ih)/2:0x05090c' if m=='w' else f"crop={m.split('x')[1]}:1080:{m.split('x')[0]}:0,scale=1080:-2,pad=1080:1080:0:(oh-ih)/2:0x05090c" if 'x' in m else f'crop=1080:1080:{m or 420}:0'; f.append(f'[{i}:v]{g},setsar=1,setpts=PTS-STARTPTS,fps=30[v{i}]'); f.append(f'[{i}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={d-.05:.3f}:d=0.05[a{i}]')
f.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]'); f.append(f'[v]pad={PW}:{PH}:0:{Y0}:black[p];[p][{n}:v]overlay=0:0,format=yuv420p[o]'); f.append('[a]loudnorm=I=-14:TP=-1.2[ao]')
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*inp,'-i','/tmp/clip_frame.png','-filter_complex',';'.join(f),'-map','[o]','-map','[ao]','-c:v','libx264','-crf','22','-preset','veryfast','-ar','48000','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],check=True)
print(round(sum(b-a for a,b,*_ in seg),1),'s',os.path.getsize(OUT)//10**6,'MB')
