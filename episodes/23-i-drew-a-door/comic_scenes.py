from common import *
import json,os
LOOP=1
_TL=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tl.json'))); IDS=[s[0] for s in _TL['T']]
def at(i,w,n=0):
    """start time of the n-th word beginning with w in line i"""
    return [q[0] for q in _TL['caps'] if q[3]==IDS.index(i) and q[2].lower().startswith(w)][n]
WALL=(.42,.60,.58); WDK=(.20,.34,.37); STR=(.50,.67,.63); FLOOR=(.38,.24,.18); RED=(.82,.16,.12); YEL=(.95,.74,.20); HAIR=(.78,.36,.14); HDK=(.42,.16,.09); PJ=(.24,.40,.66); PJL=(.90,.88,.74); PAPER=(.93,.88,.74)
CB=(.16,.33,.66); CO=(.87,.42,.10); CS=(.93,.66,.48); BLK=(.06,.05,.09); VIO=(.27,.17,.36)
def glow(c,x,y,r,col=(1,.80,.42),a=.5): ell(c,x,y,r,r,rad(x,y,r,(0,(*col,a)),(1,(*col,0))))
# ---------- crayon
def cray(c,P,w,col,pr=1.,a=.9,seed=0,closed=False,n=8):
    """waxy crayon line; pr 0..1 = how much of it is drawn"""
    if pr<=0: return
    Q=spl(P,closed,n); 
    if closed: Q=np.vstack([Q,Q[:1]])
    m=max(3,int(len(Q)*cl(pr))); Q=Q[:m]; r=np.random.RandomState(seed+7); b=S['boil']
    for k in range(4):
        o=(k-1.5)*w*.24; f=np.stack([np.sin(np.arange(m)*.9+k*2+b)*w*.07+o*.8,np.cos(np.arange(m)*.7+k*3+b)*w*.07+o*.8],1)
        brush(c,(Q+f),w*.42,mix(col,(1,1,1),.10) if k==1 else col,a*(.95 if k!=3 else .7),t0=.8,t1=.8,n=2,wb=.6,pw=.1)
    for _ in range(int(m*.9)): # wax specks
        i=r.randint(0,m); ell(c,Q[i,0]+r.uniform(-w,w)*.62,Q[i,1]+r.uniform(-w,w)*.62,w*.07,w*.06,col,.8)
def zig(x0,y0,x1,y1,n,sl=.25):
    "zigzag fill of a box, for colouring in"
    P=[]
    for i in range(n+1): f=i/n; y=lerp(y0,y1,f); P.append((x0 if i%2 else x1,y+(sl*(y1-y0)/n)*(1 if i%2 else -1)))
    return P
def reddoor(c,x,y,s,pr=1.,hit=0.,t=0,knob=1,ajar=0.,a=.92):
    """crayon door, y = floor. hit 0..1 makes the lines jump off the wall"""
    c.save(); c.translate(x,y); c.scale(s,s); j=lambda k:hit*16*math.sin(k*5+t*60)
    if hit>.02: cray(c,[(-215+9,8),(-220+9,-420),(-208+9,-820),(0,-838),(212+9,-822),(216+9,-400),(208+9,8)],20,INK,1,.55*hit,1,n=12)
    if ajar>0:
        g=ajar; Q=shape(c,[(205,-4),(212,-812),(205-190*g,-800-34*g),(205-190*g,40*g)],BLK,0,sp=False); 
    cray(c,[(-210+j(1),8),(-216+j(2),-420),(-205+j(3),-815+j(1)),(0,-830-hit*22),(206+j(2),-815+j(4)),(214+j(5),-400),(206+j(3),8)],26,RED,pr,a,1,n=12)
    if pr>=1 or pr>.9:
        for yy in(-760,-370):
            cray(c,[(-145+j(1),yy),(0,yy-8+j(3)),(140+j(2),yy+4),(146,yy+150),(138+j(4),yy+300),(0,yy+306),(-142+j(5),yy+298),(-150,yy+150),(-145+j(1),yy)],15,RED,1,a*.85,3)
        if knob: cray(c,[(158,-400),(184,-384),(168,-356),(142,-374)],16,YEL,1,.95,4,True)
    c.restore()
# ---------- the room
def wallp(c,x0=-900,x1=2000,y0=-900,y1=2300,lit=1.):
    rect(c,x0,y0,x1-x0,y1-y0,mix(WDK,WALL,lit)); r=np.random.RandomState(4)
    for i in range(int((x1-x0)/130)):
        x=x0+i*130; brush(c,[(x,y0),(x+4,(y0+y1)/2),(x,y1)],34,mix(WDK,STR,lit),.55,t0=1,t1=1)
        for k in range(int((y1-y0)/230)):
            yy=y0+k*230+(115 if i%2 else 0); poly(c,[(x+65,yy-18),(x+77,yy),(x+65,yy+18),(x+53,yy)],mix(WDK,INK,.2),.6,sp=False)
def room(c,t,fl=1380,lit=1.):
    wallp(c,y1=fl,lit=lit); hatch(c,560,-300,1700,fl,30,-.9,6,INK,.28,ln=170,seed=2)
    glow(c,60,760,900,a=.55)
    quad(c,[(-900,fl-70),(2000,fl-70),(2000,fl),(-900,fl)],(.72,.68,.54),8)
    rect(c,-900,fl,2900,1400,lin(0,fl,0,fl+600,(0,FLOOR),(1,mix(FLOOR,INK,.7))))
    for i in range(7): brush(c,[(-900,fl+34+i*i*16),(500,fl+38+i*i*16),(2000,fl+34+i*i*16)],7,INK,.7,t0=1,t1=1)
    for i in range(-6,12): brush(c,[(540+i*120,fl),(540+i*230,fl+600)],6,INK,.5,t0=1,t1=1)
def bed(c,x,y,s,pillow=1):
    """side of a bed, y floor, head at the left"""
    c.save(); c.translate(x,y); c.scale(s,s)
    quad(c,[(-360,-470),(-310,-490),(-300,0),(-360,0)],(.46,.28,.18),10); quad(c,[(330,-320),(380,-310),(380,0),(330,0)],(.46,.28,.18),10)
    quad(c,[(-320,-190),(350,-190),(350,-60),(-320,-60)],(.36,.21,.15),10)
    shape(c,[(-310,-270),(340,-262),(356,-190),(330,-150),(-310,-150)],PJL,9,n=5)
    if pillow: shape(c,[(-300,-380),(-170,-390),(-130,-320),(-150,-262),(-300,-260),(-318,-320)],(.95,.93,.84),9)
    c.restore()
# ---------- the boy
def bowl(c):
    Q=shape(c,[(-252,40),(-266,-130),(-222,-290),(-100,-384),(40,-394),(190,-320),(262,-170),(254,40),(222,26),(214,-80),(150,-92),(90,-78),(20,-96),(-50,-78),(-120,-94),(-206,-76),(-224,30)],HAIR,10)
    with clip(c,Q):
        for k in range(-7,8): brush(c,[(k*12,-390),(k*34,-270),(k*40,-70)],10,HDK if k%2 else (.95,.58,.26),.8)
        poly(c,[(90,-400),(170,-200),(160,60),(300,60),(300,-400)],INK,.32)
    shape(c,[(-10,-388),(-46,-462),(6,-440),(26,-490),(48,-384)],HAIR,8)
def boy(c,x,y,s,rot=0,t=0,bd=1,**k):
    c.save(); c.translate(x,y); c.rotate(rot)
    if bd:
        body(c,0,330*s,s*.98,PJ,'plain',250)
        for j,(a,b) in enumerate([(-150,480),(-60,600),(110,520),(170,660),(-180,720),(30,760)]): star(c,a*s,b*s,24*s)
        for m in(-1,1): shape(c,[(m*86*s,302*s),(0,372*s),(m*40*s,424*s),(m*140*s,352*s)],mix(PJ,(1,1,1),.3),7)
    face(c,'lass',0,0,s,t=t,**k); c.scale(s,s); bowl(c); c.restore()
def star(c,x,y,r,col=PJL): poly(c,[(x+r*(1 if i%2 else .45)*math.sin(i*pi/5+pi/5),y-r*(1 if i%2 else .45)*math.cos(i*pi/5+pi/5)) for i in range(10)],col,1,sp=False,w=.5)
def arm(c,P,w0=92,w1=70,col=PJ,cuff=1):
    limb(c,P,w0,w1,col,9)
    if cuff: a,b=np.array(P[-2],float),np.array(P[-1],float); d=(b-a)/np.hypot(*(b-a)); limb(c,[tuple(b-d*14),tuple(b+d*6)],w1+10,w1+10,PJL,7)
def crayon(c,x,y,s,rot,col=RED):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); shape(c,[(-20,-70),(-7,-118),(7,-118),(20,-70)],col,7,sp=False); quad(c,[(-26,-72),(26,-72),(26,110),(-26,110)],col,8); rect(c,-25,-50,50,20,INK); rect(c,-25,70,50,18,INK); brush(c,[(-14,-30),(-14,60)],8,(1,1,1),.35); c.restore()
def boyback(c,x,y,s,t,reach=(190,-700),lean=0):
    c.save(); c.translate(x,y); c.rotate(lean); c.scale(s,s)
    for m in(-1,1): limb(c,[(m*56,-280),(m*60,-150),(m*58,-26)],96,76,mix(PJ,INK,.15),9); ell(c,m*62,-10,48,24,INK); ell(c,m*62,-12,39,16,SKIN)
    limb(c,[(-124,-560),(-190,-440),(-176,-330)],78,60,PJ,9); ell(c,-174,-306,34,36,INK); ell(c,-174,-306,26,28,SKIN)
    hx,hy=reach; arm(c,[(116,-566),((116+hx)/2+40,(-566+hy)/2+46),(hx,hy)],80,60); ell(c,hx+4,hy-36,38,38,INK); ell(c,hx+4,hy-36,30,30,SKIN); crayon(c,hx-6,hy-70,.62,-.5)
    Q=shape(c,[(-120,-620),(0,-640),(120,-620),(156,-420),(146,-220),(0,-200),(-146,-220),(-156,-420)],PJ,10)
    with clip(c,Q):
        for a,b in((-80,-540),(50,-480),(-60,-380),(80,-330),(-100,-270)): star(c,a,b,22)
        poly(c,[(60,-650),(90,-400),(50,-180),(200,-180),(200,-650)],INK,.35)
    shape(c,[(-34,-690),(34,-690),(44,-610),(-44,-610)],mix(SKIN,SKD,.5),7)
    Q=shape(c,[(-176,-760),(-160,-900),(-80,-985),(30,-990),(140,-920),(176,-780),(160,-690),(90,-668),(0,-676),(-90,-668),(-160,-690)],HAIR,11)
    with clip(c,Q):
        for k in range(-7,8): brush(c,[(k*4,-950),(k*22,-850),(k*25,-660)],9,HDK if k%2 else (.95,.58,.26),.8)
        poly(c,[(70,-1000),(110,-820),(70,-650),(220,-650),(220,-1000)],INK,.35)
    shape(c,[(-16,-980),(-44,-1040),(4,-1016),(24,-1056),(36,-978)],HAIR,7); c.restore()
# ---------- the scribble
def tangle(c,cx,cy,rx,ry,n,t,seed=0,w=11,cols=(BLK,VIO,BLK,(.13,.12,.24)),base=1,a=.95):
    r=np.random.RandomState(seed); b=S['boil']
    if base: poly(c,[(cx+rx*.93*math.cos(q)*(1+.05*math.sin(q*5+b)),cy+ry*.93*math.sin(q)*(1+.05*math.sin(q*7+b))) for q in np.linspace(0,2*pi,17)[:-1]],BLK,.97)
    for k in range(n):
        q0=r.uniform(0,2*pi); P=[]
        for i in range(9):
            q=q0+i*r.uniform(1.6,2.9); R=r.uniform(.62,1.10) if i%3 else r.uniform(.1,.9); P.append((cx+rx*R*math.cos(q)+5*math.sin(t*9+k+i),cy+ry*R*math.sin(q)+5*math.cos(t*8+k*2+i)))
        brush(c,P,w,cols[k%len(cols)],a,t0=.6,t1=.6,n=7,pw=.2)
def sarm(c,P,w0,w1,t,seed=0):
    """scribbled limb"""
    Q=spl(P,False,10); d=np.gradient(Q,axis=0); L=np.hypot(d[:,0],d[:,1])+1e-6; nm=np.stack([d[:,1],-d[:,0]],1)/L[:,None]; w=np.linspace(w0,w1,len(Q))
    limb(c,P,w0*.8,w1*.8,BLK,2); ln=np.cumsum(L)
    for k in range(4):
        ph=ln/(w0*.55+16)*2*pi*(.55+.15*k)+k*1.7+t*3; Z=Q+nm*(w*(.56+.08*k)*np.sin(ph))[:,None]; brush(c,Z,max(6,w1*.14),(VIO,BLK,(.36,.26,.46),BLK)[k],.95,t0=.7,t1=.5,n=3,pw=.2)
def shand(c,x,y,s,rot,t,curl=0.,mir=1,sp=.30,ln=1.):
    """scribbled hand, fingers to -y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s)
    for i in range(5):
        a=(i-2)*sp*1.05-.04; L=(150,215,240,215,170)[i]*ln; bx=(i-2)*26
        m=(bx+math.sin(a)*L*.55,-30-math.cos(a)*L*.55); e=(m[0]+math.sin(a+curl)*L*.6,m[1]-math.cos(a+curl)*L*.6); sarm(c,[(bx,-10),m,e],30,11,t,i); ell(c,m[0],m[1],17,17,BLK); q=(e[0]+math.sin(a+curl*1.2)*34,e[1]-math.cos(a+curl*1.2)*34); brush(c,[e,q],13,BLK,t0=1)
    tangle(c,0,12,66,62,7,t,3,9); c.restore()
def paperge(c,x,y,r,look,t,k=0,pr=.34):
    "a hole left in the scribble: an eye"
    ell(c,x,y,r*1.16,r*1.12,BLK); poly(c,[(x+r*(1+.08*math.sin(q*3+k))*math.cos(q),y+r*(1+.07*math.cos(q*4+k))*math.sin(q)) for q in np.linspace(0,2*pi,12)[:-1]],(.97,.94,.82))
    px,py=x+look[0]*r*.5,y+look[1]*r*.5; brush(c,[(px+r*pr*(i/14)*1.25*math.cos(i*.9+t*2),py+r*pr*(i/14)*1.25*math.sin(i*.9+t*2)) for i in range(15)],r*.20,BLK,t0=.9,t1=.9,n=4); ell(c,px,py,r*pr*.62,r*pr*.62,BLK)
def zigmouth(c,x,y,w,h,op=1.,n=9):
    U=[(x+w*(i/n*2-1),y-h*.5*(1-(i/n*2-1)**2)*-.25-h*.42*op) for i in range(n+1)]
    top=[(x-w,y-h*.5)]+[(x-w+2*w*(i+.5)/n,y-h*.18+h*.20*math.sin(pi*(i+.5)/n)) for i in range(n)]+[(x+w,y-h*.5)]
    low=[(x+w*.94,y-h*.30)]+[(x+w*.9-1.8*w*i/n,y+h*(.30+.62*math.sin(pi*i/n))*op) for i in range(n+1)]+[(x-w*.94,y-h*.30)]
    shape(c,top+low,(.45,.05,.06),12,wb=2)
    for i in range(n):
        x0=x-w+2*w*(i+.5)/n; yt=y-h*.20+h*.20*math.sin(pi*(i+.5)/n); ww=w/n*.86; shape(c,[(x0-ww,yt-h*.10),(x0+ww,yt-h*.10),(x0+ww*.2,yt+h*.34*op),(x0-ww*.2,yt+h*.34*op)],(.97,.94,.82),5,sp=False,wb=1)
        if 0<i<n-1: yb=y+h*(.28+.60*math.sin(pi*(i+.5)/n))*op; shape(c,[(x0-ww*.9,yb),(x0+ww*.9,yb),(x0,yb-h*.30*op)],(.90,.86,.70),5,sp=False,wb=1)
# ---------- the crayon boy
def crayboy(c,x,y,s,pr=1.,t=0,mouth='flat',eyes=1,arms=(0,0),blink=0,worry=0,fillc=1):
    """y = neck; drawn piece by piece as pr goes 0..1"""
    p=lambda a,b:cl((pr-a)/(b-a)); c.save(); c.translate(x,y); c.scale(s,s); L=19
    if fillc: cray(c,zig(-120,40,120,360,13),22,CB,p(.45,.75),.8,2); cray(c,zig(-130,-250,130,-20,10),20,CS,p(.1,.35),.55,3)
    cray(c,[(-60,0),(-122,40),(-136,370),(0,384),(136,370),(122,40),(60,0)],L,CB,p(.40,.62),.95,5)
    for m in(-1,1):
        ay=arms[0 if m<0 else 1]; P=[(m*118,70),(m*210,150-110*ay),(m*270,250-330*ay)]; cray(c,P,L,CB,p(.62,.8),.95,6); hx,hy=P[-1]; [cray(c,[(hx,hy),(hx+m*(14+q*12),hy+(40-q*6)*(1-2*ay*.9)),(hx+m*(20+q*22)*.9,hy+(72-q*12)*(1-2*ay*.9))],11,CS,p(.78,.86),.95,7+q,n=5) for q in range(-1,3)]
        cray(c,[(m*56,384),(m*62,500),(m*60,610),(m*112,618)],L,CB,p(.8,.95),.95,8)
    cray(c,[(0,8),(-120,-26),(-172,-140),(-130,-262),(0,-302),(130,-262),(172,-140),(120,-26)],L,(.34,.17,.12),p(0,.25),.95,9,True)
    H=[(-178,-130),(-206,-250),(-140,-220),(-150,-340),(-80,-262),(-60,-378),(-10,-276),(40,-384),(64,-268),(140,-346),(128,-226),(204,-256),(178,-130)]
    if fillc: cray(c,[(-170,-200),(-120,-300),(-90,-235),(-40,-325),(-20,-245),(40,-330),(60,-240),(120,-300),(160,-205)],30,CO,p(.25,.42),.85,10)
    cray(c,H,L,CO,p(.25,.42),.95,11)
    if eyes:
        for m in(-1,1):
            if blink>.5: cray(c,[(m*84,-138),(m*62,-130),(m*40,-138)],12,BLK,1,.95,12)
            else: ell(c,m*62,-142,25*p(.34,.42),31*p(.34,.42),BLK); ell(c,m*62-7,-152,7*p(.34,.42),8*p(.34,.42),PAPER)
            if worry: cray(c,[(m*100,-196),(m*66,-214),(m*34,-226)],12,BLK,1,.95,13)
        M={'flat':[(-50,-72),(0,-70),(50,-74)],'sad':[(-56,-54),(0,-86),(56,-52)],'grin':[(-96,-104),(-60,-58),(0,-40),(60,-58),(96,-104)]}
        if mouth in M: cray(c,M[mouth],15,RED if mouth!='sad' else BLK,p(.38,.45),.95,14)
        if mouth=='sad': [cray(c,[(m*64,-106),(m*70,-66+12*math.sin(t*3)),(m*66,-26)],11,(.25,.55,.85),1,.9,15) for m in(-1,1)]
        if mouth=='teeth': zigmouth(c,0,-76,104,74,1,8)
    for q,(a,b) in enumerate(((-64,120),(52,190),(-40,280),(70,320))):
        if pr>.76: star(c,a,b,20,YEL)
    c.restore()
# ---------- shots
def s_knock(c,t,u,d):
    k=at('knock','something'); hit=0
    for q in(.28,.62,k+.05,k+.30,k+.55): 
        if t>=q: hit=max(hit,1-(t-q)/.22)
    hit=cl(hit); z=1.0+.13*ease(u)+.02*hit; cam(c,z,540,880,t,4+12*hit); room(c,t); 
    glow(c,600,930,620,(1,.3,.2),.25+.35*hit); reddoor(c,600,1310,1.32,1,hit,t)
    if hit>.05: [brush(c,[(600+math.cos(a)*(400+60*hit),760+math.sin(a)*(620+50*hit)),(600+math.cos(a)*(480+90*hit),760+math.sin(a)*(740+70*hit))],26,YEL,.9*hit) for a in np.linspace(.35,2*pi+.1,12)[:-1]]
    boyback(c,200-26*hit,1640,.98,t,(214,-760),-.05*hit)
def s_lock(c,t,u,d):
    k=at('lock','opened')-.02; g=ease((t-k)/.5); cam(c,1.05+.12*u,560,800,t,3+(8 if 0<t-k<.15 else 0)); wallp(c); glow(c,100,700,900,a=.45)
    for q,pw in((0,1),): # edge of the door, very close
        if g>0: poly(c,[(640,-400),(640+0*g,1700),(640-250*g,1760),(640-250*g,-430)],BLK,sp=False); 
        cray(c,[(640,-300),(648,400),(640,1000),(646,1700)],46,RED,1,.95,1,n=14)
        if g>0: cray(c,[(640-250*g,-300),(646-250*g,400),(636-250*g,1000),(640-250*g,1700)],40,RED,1,.95,2,n=14)
        else: pass
    if g>.5: [paperge(c,640-110*g,y,26*ease((g-.5)*2),(-.3,.3),t,k2) for k2,y in enumerate((420,505))]
    ox=-250*g; c.save(); c.translate(ox,0)
    pr=cl((t-at('lock','so'))/.75); cray(c,zig(300,690,560,920,9),34,YEL,cl(pr*1.6-.6),.85,3); cray(c,[(290,680),(570,676),(576,930),(284,934),(290,680)],30,(.72,.45,.08),cl(pr*1.4),.95,4)
    a=.55*g; c.save(); c.translate(540,690); c.rotate(a); c.translate(-540,-690); cray(c,[(340,680),(345,540),(430,470),(520,540),(540,680)],30,(.55,.55,.60),cl(pr*2-.3),.95,5); c.restore()
    if pr>.9: ell(c,430,780,26,26,BLK); brush(c,[(430,780),(430,870)],26,BLK,t0=1,t1=1)
    c.restore()
    hx,hy=lerp(300,700,pr)+0,930+40*math.sin(t*22)*(pr<1); hx=lerp(hx,820,g); hy=lerp(hy,1230,g); arm(c,[(1150,1900),(hx+210,hy+420),(hx+90,hy+180)],190,140); hand(c,hx+50,hy+90,1.35,-.45,.75,.10,mir=-1); crayon(c,hx+4,hy-10,1.2,-.5,YEL)
def s_chain(c,t,u,d):
    k=at('chain','pulled')-.02; p=t-k; g=.55+(.35*(1-math.exp(-cl(p,0,9)*9))*1 if p>0 else 0); sh=cl(1-p/.35) if p>0 else 0; cam(c,1.02+.08*u,540,860,t,3+14*sh); wallp(c); glow(c,1000,500,900,a=.45)
    w=330*g; poly(c,[(470,-400),(470+w,-400),(470+w,1800),(470,1800)],BLK,sp=False); tangle(c,470+w*.5,830,w*.40,560,9,t,5,10,base=0)
    cray(c,[(470,-300),(476,500),(468,1100),(474,1800)],46,RED,1,.95,1,n=14); cray(c,[(470+w,-300),(464+w,500),(474+w,1100),(468+w,1800)],46,RED,1,.95,2,n=14)
    for kk in(0,1): paperge(c,470+w*.5+(-62 if kk else 62),560+(0 if kk else 14),44+10*sh,(-.5 if p<0 else .1,.5),t,kk)
    pr=cl((t-at('chain','then'))/.95); n=9; x0,x1=300,470+w+150; sag=120*(1-.95*(p>0)*min(1,max(p,0)*9))
    for i in range(n):
        f=(i+.5)/n
        if f>pr: break
        x=lerp(x0,x1,f); y=900+sag*math.sin(pi*f)+14*sh*math.sin(i*3+t*50); rx,ry=(x1-x0)/n*.72,(40 if i%2 else 20); cray(c,[(x+rx*math.cos(q),y+ry*math.sin(q)) for q in np.linspace(0,2*pi,9)[:-1]],20,(.62,.63,.68) if i%2 else (.45,.46,.54),1,.97,i,True,5)
    for x in(x0,x1): cray(c,[(x-34,860),(x+34,858),(x+36,944),(x-36,946)],24,(.45,.46,.54),pr*3 if x==x0 else cl(pr*8-7),.95,3,True)
    if sh>0: speed(c,640,880,560,26,int(t*12))
def s_rub(c,t,u,d):
    k=at('rub','rubbed'); cam(c,1.04+.1*u,540,820,t,7); rect(c,-400,-400,2000,2700,lin(0,-200,0,1900,(0,(.10,.19,.22)),(1,(.05,.08,.12)))); glow(c,160,560,800,a=.5)
    boy(c,540,860,1.22,.03*math.sin(t*9),t,look=(.35*math.sin(t*9),-.1),pr=20,mouth='worry',brow=1.1,eyes=1.15,lit=-1)
    f=cl((t-k+.15)/1.25); cray(c,[(110,2000),(96,900),(120,-100),(540,-150),(960,-90),(984,900),(966,2000)],46,RED,1,.95*(1-.55*f),1,n=14)
    # smears on our side of the wall, they follow the sleeve
    N=7; path_=[(130+(820 if i%2 else 0),240+i*190) for i in range(N+1)]; Q=spl(path_,False,12); m=max(2,int(len(Q)*f)); 
    if f>0: 
        for kk in range(5): brush(c,Q[:m]+np.array([0,(kk-2)*30]),54,mix(RED,(.5,.2,.2),.3),.30,t0=.9,t1=.9,n=2,pw=.1)
    hx,hy=Q[min(m,len(Q)-1)]; arm(c,[(1120 if hx<540 else 1160,1980),(hx+190,hy+560),(hx+40,hy+120)],230,170,cuff=0); shape(c,[(hx-110,hy-60),(hx+70,hy-90),(hx+130,hy+60),(hx+80,hy+170),(hx-70,hy+170),(hx-130,hy+50)],PJ,12); poly(c,[(hx-100,hy-50),(hx+60,hy-78),(hx+110,hy+30),(hx-110,hy+30)],RED,.55); star(c,hx+30,hy+110,34)
def s_hand(c,t,u,d):
    k=at('hand','hand'); g=ease((t-k+.55)/.9); cam(c,1.0+.10*ease(u),560,900,t,4); room(c,t,1330,.8)
    for i in range(6): brush(c,[(300,500+i*130),(560,470+i*130),(860,520+i*130)],90,mix(RED,WALL,.35),.5,t0=.6,t1=.6)
    reddoor(c,590,1330,1.15,1,0,t,0,0,.28)
    sx,sy=600,760; tangle(c,sx,sy,120,150,9,t,2,12); kx,ky=lerp(620,930,g),lerp(760,640,g); hx,hy=lerp(600,520,g),lerp(780,1330,g)
    ell(c,hx,hy+230*g,260*g,40*g,INK,.5); sarm(c,[(sx,sy),(kx,ky),(lerp(620,830,g),lerp(780,1030,g)),(hx+40,hy-60)],120,66,t); ell(c,kx-10,ky+14,64,64,BLK); shand(c,hx,hy,1.28*g+.1,pi+.25,t,-.25,1,.34)
    boyback(c,150,1800,.86,t,(150,-420),-.10*g)
def s_want(c,t,u,d):
    k=at('want','wanted'); g=ease((t-k)/.7); tk=at('want','crayon'); pull=ease((t-tk)/.45); cam(c,1.02+.06*u,540,820,t,4); rect(c,-400,-400,2000,2700,lin(0,0,0,1800,(0,(.22,.36,.38)),(1,(.10,.15,.20)))); glow(c,100,500,900,a=.45)
    boy(c,330,620,.92,-.04,t,look=(.8,.35) ,pr=17,mouth='open' if pull>.1 else 'flat',mo=.5,brow=1.2,eyes=1.15,lit=-1)
    arm(c,[(60,1800),(250,1560),(470,1360)],190,140); hand(c,530,1270,1.25,.55,.85,.14)
    cx,cy=lerp(590,760,pull),lerp(1170,760,pull); 
    hx,hy=lerp(lerp(940,760,g),800,pull),lerp(lerp(120,880,g),520,pull); sarm(c,[(1350,-260),(1120,lerp(120,200,g)),(hx+110,hy-250),(hx,hy-60)],150,80,t); crayon(c,cx,cy,1.55,.35+.5*pull); shand(c,hx,hy,1.15,pi+.18,t,lerp(.05,.0,g),1,lerp(.34,.13,g),1.05)
def s_draws(c,t,u,d):
    cam(c,1.05+.05*u,540,800,t,3); wallp(c); glow(c,100,600,1000,a=.5); w=at('draws','window'); b=at('draws','bed'); y=at('draws','boy')
    p1=cl((t-w+.35)/.55); p2=cl((t-b+.25)/.42); p3=cl((t-y+.25)/.85)
    cray(c,[(110,180),(400,176),(404,520),(106,524),(110,180)],26,(.20,.42,.30),p1,.95,1,n=12); cray(c,[(256,180),(258,520)],20,(.20,.42,.30),p1*2-1,.95,2); cray(c,[(110,350),(400,352)],20,(.20,.42,.30),p1*2-1,.95,3); cray(c,[(340,230),(312,262),(340,296),(372,280)],18,YEL,p1*3-2,.95,4)
    cray(c,[(90,760),(96,1290),(100,1070),(480,1066),(486,1290),(482,960)],28,(.50,.27,.13),p2,.95,5,n=10); cray(c,zig(120,950,470,1050,9),24,(.55,.20,.30),p2*2-1,.8,6)
    crayboy(c,760,760,.98,p3,t,'grin')
    tip=(256+150*math.cos(t*13),350+170*math.sin(t*13)) if t<b-.22 else ((280+190*math.cos(t*13),1060+110*math.sin(t*15)) if t<y-.2 else (760+170*math.cos(t*14),lerp(520,1300,p3)+60*math.sin(t*17)))
    hx,hy=tip[0]+110,tip[1]+190; crayon(c,tip[0]+36,tip[1]+104,1.0,-.35,(.20,.42,.30) if t<b-.22 else ((.50,.27,.13) if t<y-.2 else CB)); shand(c,hx+10,hy+40,.92,-.42,t,-.30,1,.12,.9); sarm(c,[(1300,1750),(hx+330,hy+420),(hx+20,hy+70)],130,72,t)
def s_face(c,t,u,d):
    k=at('face','pajamas'); cam(c,1.0+.08*u,540,800,t,3); wallp(c); glow(c,200,500,900,a=.5)
    turn=ease((t-k)/.3); crayboy(c,770,960,1.45,1,t,'teeth' if t>k+.28 else 'grin',blink=1 if 0<t-k-.14<.16 else 0)
    boy(c,250,900,.98,.05,t,look=(.9,-.1),pr=17-5*turn,mouth='soft' if t<k else 'open',mo=.5,brow=.5+turn,eyes=1+.2*turn,lit=-1)
def chand(c,x,y,s,pr=1.,t=0,seed=3):
    """flat crayon hand, fingers up"""
    c.save(); c.translate(x,y); c.scale(s,s); P=[(-60,120),(-64,20),(-120,-50),(-104,-78),(-58,-34),(-64,-150),(-34,-154),(-22,-60),(-16,-178),(14,-178),(16,-60),(36,-164),(64,-158),(52,-46),(84,-120),(108,-106),(74,20),(62,120)]
    poly(c,P,PAPER,1,n=6); cray(c,zig(-56,-40,60,110,9),14,CS,pr,.75,2,n=5); cray(c,P,11,(.34,.17,.12),pr,.97,seed,n=6); c.restore()
def s_numb(c,t,u,d):
    k=at('numb','fingers'); g=cl((t-k)/.75); cam(c,1.02+.07*u,540,800,t,4); rect(c,-400,-400,2000,2700,lin(0,0,0,1800,(0,(.20,.33,.36)),(1,(.08,.12,.17)))); glow(c,130,500,900,a=.5)
    boy(c,330,700,1.02,-.03,t,look=(.85,.15),pr=12,mouth='open',mo=.35+.5*g,brow=1.3,eyes=1.2,lit=-1)
    arm(c,[(980,1900),(900,1560),(800,1250)],200,150); yc=lerp(520,1230,g)
    c.save(); c.rectangle(0,yc,1200,1500); c.clip(); hand(c,770,1110,2.0,-.06,1.,.20,mir=-1); c.restore()
    c.save(); c.rectangle(0,-300,1200,yc+300); c.clip(); chand(c,770,1110,2.05,1,t); c.restore()
    if 0<g<1: brush(c,[(500,yc),(770,yc+14*math.sin(t*30)),(1040,yc)],20,YEL,.9); [star(c,540+i*90+20*math.sin(t*20+i),yc-20-30*abs(math.sin(t*9+i*2)),16,YEL) for i in range(6)]
def s_lines(c,t,u,d):
    k=at('lines','i',1); g=cl((t-k+.15)/.85); cam(c,1.0+.06*u,540,860,t,3); room(c,t,1420,.75); y0=lerp(1700,-40,g); X=540
    def real():
        for m in(-1,1): limb(c,[(X+m*80,1130),(X+m*86,1340),(X+m*82,1540)],130,104,mix(PJ,INK,.15),10); ell(c,X+m*92,1566,72,32,INK); ell(c,X+m*92,1562,62,24,SKIN)
        for m in(-1,1): arm(c,[(X+m*190,800),(X+m*270,950),(X+m*250,1110)],100,80); hand(c,X+m*246,1170,.68,pi-m*.1,1,.2,mir=m)
        Q=shape(c,[(X-170,720),(X,760),(X+170,720),(X+220,820),(X+205,1180),(X,1210),(X-205,1180),(X-220,820)],PJ,11); [star(c,X+a,b,28) for a,b in((-110,860),(70,920),(-60,1040),(120,1100))]
        boy(c,X,500,.86,0,t,bd=0,look=(0,.95),pr=17,mouth='open',mo=.5,brow=1.2,eyes=1.15)
    c.save(); c.rectangle(-900,-900,3000,y0+900); c.clip(); real(); c.restore()
    c.save(); c.rectangle(-900,y0,3000,2400); c.clip(); crayboy(c,X,800,1.28,1,t,'sad',worry=1); c.restore()
    if g<1: brush(c,[(200,y0),(540,y0+16*math.sin(t*30)),(880,y0)],22,YEL,.9); [star(c,250+i*100,y0-24-30*abs(math.sin(t*9+i*2)),17,YEL) for i in range(7)]
def s_bed(c,t,u,d):
    k=at('bed','in',1); g=ease((t-k)/.45); z=lerp(1.0,1.34,g)+.05*u; cam(c,z,540,lerp(860,700,g),t,3+9*cl(1-(t-k)/.5)*(t>k)); room(c,t,1420,.55); glow(c,40,600,800,a=.45)
    bed(c,540,1560,1.40,0); up=lerp(150,0,ease((t-at('bed','now'))/1.4 if g==0 else 1))
    c.save(); c.translate(0,up)
    # body: black scribble, coloured in over the lines
    for m in(-1,1): w=12*math.sin(t*2+m); sarm(c,[(540+m*190,930),(540+m*430,850+w),(540+m*470,1130),(540+m*330,1290)],120,70,t,2); cray(c,[(540+m*210,930),(540+m*400,870+w),(540+m*450,1020)],70,CB,1,.75,3); shand(c,540+m*330,1290,1.0,pi-m*.15,t,0,m,.30)
    tangle(c,540,1110,330,300,16,t,6,15); cray(c,zig(250,900,840,1330,13),40,CB,1,.85,4); cray(c,[(250,920),(215,1100),(270,1350),(540,1380),(820,1345),(870,1100),(830,910)],30,CB,1,.95,5); [star(c,a,b,44,YEL) for a,b in((350,1010),(700,1050),(450,1190),(760,1240),(560,1060))]
    c.save(); c.translate(540,600); c.rotate(.10*math.sin(t*1.5)+.10*g)
    tangle(c,0,0,330,340,20,t,8,16); cray(c,zig(-280,-230,290,280,12),44,CS,1,.80,6); tangle(c,0,0,345,350,7,t,9,13,base=0)
    cray(c,[(-340,-90),(-390,-330),(-250,-260),(-270,-460),(-140,-320),(-90,-520),(-10,-330),(80,-530),(130,-320),(270,-460),(250,-250),(390,-330),(340,-80)],54,CO,1,.95,7); cray(c,[(-320,-170),(-210,-330),(-120,-220),(-20,-350),(70,-220),(190,-340),(310,-180)],50,(.72,.28,.08),1,.9,8)
    e=1+.25*g; paperge(c,-130,-60,84*e,(.05,.1),t,0,.30/e); paperge(c,140,-40,100*e,(-.05,.1),t,2,.22/e)
    if g>0: zigmouth(c,0,170,lerp(150,270,g),lerp(70,190,g),1,11)
    else: cray(c,[(-150,110),(-80,170),(0,190),(80,170),(150,110)],26,RED,1,.95,9)
    c.restore(); c.restore()
    shape(c,[(60,1230),(300,1270),(540,1235),(800,1275),(1030,1235),(1100,1760),(540,1800),(-20,1760)],(.55,.22,.28),12); [brush(c,[(140+i*150,1270),(160+i*145,1390),(130+i*155,1740)],12,INK,.5) for i in range(6)]
def s_loop(c,t,u,d):
    """we look at the wall: he is on it. the last thing drawn is the first picture's door"""
    k=at('loop','draw'); pr=ease((t-k)/(d*(1-0)-(k-(t-u*d))-.05)); cam(c,1.12-.12*ease(u),540,880,t,3); room(c,t); glow(c,600,930,620,(1,.3,.2),.25*pr)
    a=.72+.2*math.sin(t*7)*(t<k); crayboy(c,600,760,1.0,1,t,'sad',worry=1,arms=(a,a),blink=1 if (t%1.3)<.1 else 0)
    reddoor(c,600,1310,1.32,pr*1.001,0,t)
F={i:globals()['s_'+i] for i in IDS}
