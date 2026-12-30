from common import *
YEL=(.84,.60,.17); FOG=(.70,.70,.42); STO=(.47,.50,.40); STD=(.19,.24,.21); WET=(.72,.79,.70); WSH=(.27,.36,.34); TRE=(.09,.14,.12)
def nite(c,a=.4): full(c,(.45,.60,.58),MUL,a)
def glow(c,x,y,r,col=(.9,.9,.55),a=.5): ell(c,x,y,r,r,rad(x,y,r,(0,(*col,a)),(1,(*col,0))))
def ring(c,x,y,rx,ry,w,col,a=1):
    c.save(); c.translate(x,y); c.scale(max(rx,1),max(ry,1)); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); c.set_line_width(w); c.set_source_rgba(*col,a); c.stroke()
def fin(c,P,w,nail=1):
    """one long wet finger"""
    limb(c,P,w,w*.6,WET,8); Q=spl(P,False,8); n=len(Q)
    brush(c,[(p[0]+w*.20,p[1]+w*.16) for p in P],w*.34,WSH,.75); brush(c,[(p[0]-w*.18,p[1]-w*.12) for p in P],w*.14,(.95,1,.92),.85)
    for f in(.36,.68):
        i=int(n*f); d=Q[min(i+1,n-1)]-Q[i-1]; d=d/(np.hypot(*d)+1e-6); m=np.array([-d[1],d[0]])
        for k in(-1,0,1): q=Q[i]+d*k*w*.17; r=w*(.34-.08*abs(k)); brush(c,[tuple(q-m*r),tuple(q+d*w*.08),tuple(q+m*r)],w*.09,INK,.75)
    if nail:
        d=Q[-1]-Q[-4]; a=math.atan2(d[1],d[0])+pi/2; s=w/60; c.save(); c.translate(*Q[-1]); c.rotate(a); shape(c,[(-15*s,16*s),(-16*s,-14*s),(0,-46*s),(16*s,-14*s),(15*s,16*s)],(.16,.20,.17),6); c.restore()
def whand(c,x,y,s,rot=0,mir=1,t=0,curl=0.,col=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s)
    for i,(bx,by,a,L) in enumerate([(-44,-30,-.40,200),(-16,-46,-.13,250),(16,-46,.13,240),(44,-30,.38,195)]):
        a2=a+curl+.10*math.sin(t*4+i); p=(bx+math.sin(a)*L*.5,by-math.cos(a)*L*.5); P=[(bx*.8,by+30),p,(p[0]+math.sin(a2)*L*.5,p[1]-math.cos(a2)*L*.5)]
        if col: limb(c,P,38,20,col,0)
        else: fin(c,P,38)
    if col: limb(c,[(-34,36),(-96,-8),(-112,-88)],38,20,col,0); poly(c,[(-58,-44),(0,-60),(58,-42),(56,20),(34,80),(-34,80),(-60,22)],col); c.restore(); return
    fin(c,[(-34,36),(-96,-8),(-112,-88)],40)
    Q=shape(c,[(-58,-44),(0,-60),(58,-42),(56,20),(34,90),(-34,90),(-60,22)],WET,8)
    with clip(c,Q): poly(c,[(14,-70),(80,-70),(80,100),(4,100)],WSH,.6)
    for k in(-26,0,26): brush(c,[(k,-34),(k*.7,10),(k*.5,56)],5,INK,.5)
    c.restore()
# ---------- places
def grass(c,x0,x1,y,n,h,seed=0,col=INK,t=0):
    r=np.random.RandomState(seed)
    for i in range(n): x=r.uniform(x0,x1); b=r.uniform(-.5,.5)*h+math.sin(t*1.5+x*.01)*h*.12; brush(c,[(x,y+20),(x+b*.3,y-h*.5),(x+b,y-h*r.uniform(.6,1.1))],r.uniform(10,18),col,t0=1,t1=.05)
def tree(c,x,y,s,col,seed=0):
    r=np.random.RandomState(seed); c.save(); c.translate(x,y); c.scale(s,s); limb(c,[(0,60),(12,-400),(-20,-900),(20,-1500)],110,40,col,0)
    for i in range(9):
        m=1 if i%2 else -1; yy=-420-i*115; L=r.uniform(260,460); a=(m*L*.5,yy-L*.18); b=(m*L,yy-L*r.uniform(.3,.8)); brush(c,[(-m*10,yy+20),a,b],52,col,t0=1,t1=.05); brush(c,[a,(a[0]+m*60,a[1]-130),(a[0]+m*50,a[1]-230)],24,col,t0=1,t1=.05); brush(c,[(m*L*.75,yy-L*.35),(m*L*.95,yy-L*.15),(m*L*1.2,yy-L*.12)],18,col,t0=1,t1=.05)
    c.restore()
def wood(c,t,hy=1250):
    rect(c,-700,-700,2500,3500,lin(0,-200,0,hy,(0,(.13,.20,.17)),(.55,(.42,.47,.30)),(1,FOG))); glow(c,560,520,560,(.98,.96,.68),.55); ell(c,560,520,120,120,(.97,.95,.74))
    hatch(c,-600,-600,1700,300,30,-.5,8,INK,.28,ln=700)
    for i,(x,s) in enumerate([(-90,.62),(210,.50),(420,.44),(735,.46),(930,.56),(1180,.64)]): tree(c,x,hy+10,s,(.36,.42,.29),i+3)
    for k in range(3): brush(c,[(-700,hy-170+k*70+14*math.sin(t+k)),(540,hy-200+k*80),(1800,hy-160+k*70)],110,(.80,.80,.55),.30)
    for x,s,q in[(-60,1.0,21),(1140,1.06,22)]: tree(c,x,hy+130,s,TRE,q)
    rect(c,-700,hy,2500,2000,lin(0,hy,0,hy+650,(0,(.30,.34,.20)),(1,(.07,.11,.09)))); grass(c,-300,1400,hy+14,80,70,5,(.20,.25,.16),t)
def stones(c,Q,x0,y0,x1,y1,h=92,w=150,seed=0):
    with clip(c,Q):
        rect(c,x0-50,y0-90,x1-x0+100,y1-y0+200,STD); r=np.random.RandomState(seed); j=0; y=y0-60
        while y<y1+40:
            x=x0-60-(j%2)*w*.5; 
            while x<x1+60:
                ww=w*r.uniform(.8,1.15); k=r.uniform(-.06,.08); cx=(x+ww/2-(x0+x1)/2)/((x1-x0)/2); sag=70*math.sqrt(max(0,1-cx*cx))
                shape(c,[(x+8,y+sag+10),(x+ww*.5,y+sag+4),(x+ww-8,y+sag+10),(x+ww-6,y+sag+h-12),(x+ww*.5,y+sag+h-6),(x+8,y+sag+h-12)],tuple(cl(q+k-.12*max(0,cx)) for q in STO),6,n=4); brush(c,[(x+22,y+sag+24),(x+ww*.4,y+sag+18),(x+ww*.7,y+sag+22)],8,(.70,.74,.58),.6); x+=ww
            y+=h; j+=1
        poly(c,[(lerp(x0,x1,.62),y0-120),(lerp(x0,x1,.72),(y0+y1)/2),(lerp(x0,x1,.66),y1+200),(x1+200,y1+200),(x1+200,y0-120)],(.05,.10,.10),.55); hatch(c,lerp(x0,x1,.55),y0,x1,y1+60,20,-.8,7,INK,.5,ln=110)
def wback(c,x,y,R):
    ell(c,x,y,R+44,(R+44)*.27,INK); ell(c,x,y,R+32,(R+32)*.26,STO); ell(c,x,y,R-18,(R-18)*.25,INK); ell(c,x,y+8,R-34,(R-34)*.23,(.01,.02,.02))
def wfront(c,x,y,R,h=430,seed=2):
    a=np.linspace(pi,0,12); P=[(x+(R+32)*math.cos(q),y+(R+32)*.26*math.sin(q)) for q in a]+[(x+R+10,y+h*.6),(x+R+20,y+h)]+[(x+R*.6,y+h+R*.2),(x,y+h+R*.25),(x-R*.6,y+h+R*.2)]+[(x-R-20,y+h),(x-R-10,y+h*.6)]
    Q=shape(c,P,STO,12,sp=False); stones(c,Q,x-R-20,y+30,x+R+20,y+h,seed=seed)
    # lip: front half of the rim
    b=np.linspace(pi,0,14); P=[(x+(R+44)*math.cos(q),y+(R+44)*.27*math.sin(q)) for q in b]; I=[(x+(R-20)*math.cos(q),y+(R-20)*.25*math.sin(q)) for q in b[::-1]]
    shape(c,P+[(p[0],p[1]) for p in I],(.60,.63,.48),9,sp=False)
    for i in range(1,8): q=pi*i/8; brush(c,[(x+(R-18)*math.cos(q),y+(R-18)*.25*math.sin(q)),(x+(R+42)*math.cos(q),y+(R+42)*.27*math.sin(q))],8,t0=1,t1=1)
def posts(c,x,y,R,front=0):
    for m in(-1,1): limb(c,[(x+m*(R+5),y+30),(x+m*(R+2),y-400),(x+m*(R-4),y-830)],52,46,(.33,.24,.16),9); brush(c,[(x+m*(R+5)-10,y),(x+m*R-10,y-400),(x+m*R-14,y-800)],8,(.62,.46,.28),.7)
    quad(c,[(x-R-160,y-760),(x,y-1010),(x+R+160,y-760),(x+R+110,y-720),(x,y-930),(x-R-110,y-720)],(.24,.17,.13),11)
    limb(c,[(x-R,y-640),(x,y-636),(x+R,y-640)],40,40,(.40,.29,.18),9)
    for q in range(5): brush(c,[(x-40+q*16,y-668),(x-34+q*16,y-640),(x-40+q*16,y-610)],15,(.75,.64,.40),t0=.7,t1=.7)
def rope(c,x,y0,y1,t,a=6): brush(c,[(x,y0),(x+a*math.sin(t*2),(y0+y1)/2),(x,y1)],20,INK,t0=1,t1=1); brush(c,[(x,y0),(x+a*math.sin(t*2),(y0+y1)/2),(x,y1)],10,(.75,.64,.40),t0=1,t1=1)
def echo(c,x,y,t,n=4,col=(.95,.95,.70),amp=1.):
    """sound rings that rise out of the well"""
    for i in range(n): q=(t*.9+i/n)%1; r=150+q*560; ring(c,x,y-q*620,r,r*.27,18*(1-q)+4,INK,.5*(1-q)*amp); ring(c,x,y-q*620-6,r,r*.27,10*(1-q)+2,col,.95*(1-q)*amp)
def boy(c,x,y,s,rot=0,**k):
    c.save(); c.translate(x,y); c.rotate(rot); body(c,0,440*s,s*.95,YEL,'jacket',300); face(c,'teen',0,0,s,**k); c.restore()
def arm(c,P,hx,hy,hs,hr,mir=1,w0=120,w1=92,spread=.22,fl=1.):
    d=np.array([hx-P[-1][0],hy-P[-1][1]],float); limb(c,[P[-1],((P[-1][0]+hx)/2,(P[-1][1]+hy)/2),(hx,hy)],w1*.62,w1*.56,(.84,.62,.47),8); hand(c,hx,hy,hs,hr,skin=(.84,.62,.47),mir=mir,spread=spread,fl=fl)
    limb(c,P,w0,w1,YEL,9); brush(c,[(p[0]+w0*.2,p[1]+w0*.12) for p in P],w0*.4,(.40,.25,.10),.7); brush(c,[(p[0]-w0*.24,p[1]-w0*.1) for p in P],w0*.11,(1,.85,.45),.8)
# ---------- the well from above / from inside
def shaft(c,x,y,R,r1,rows=5,up=0,seed=1):
    """stone tube between radius R (near) and r1 (far)"""
    ell(c,x,y,R*1.02,R*1.02,INK); r=np.random.RandomState(seed)
    for j in range(rows):
        a0=R*(r1/R)**(j/rows); a1=R*(r1/R)**((j+1)/rows); n=16; k=(j/rows) if not up else 1-(j/rows); base=mix(STO,(.03,.06,.06),(.30+.62*k) if not up else .95-.6*(1-k))
        for i in range(n):
            q0=(i+(j%2)*.5)/n*2*pi+.02; q1=(i+1+(j%2)*.5)/n*2*pi-.02; g=a0*.985; h=a1*1.03; v=r.uniform(-.04,.05)
            shape(c,[(x+g*math.cos(q0),y+g*math.sin(q0)),(x+g*math.cos((q0+q1)/2),y+g*math.sin((q0+q1)/2)),(x+g*math.cos(q1),y+g*math.sin(q1)),(x+h*math.cos(q1),y+h*math.sin(q1)),(x+h*math.cos((q0+q1)/2),y+h*math.sin((q0+q1)/2)),(x+h*math.cos(q0),y+h*math.sin(q0))],tuple(cl(z+v) for z in base),5,sp=False,wb=1)
def topwell(c,x,y,R,t,water=.60):
    rect(c,-700,-700,2500,3400,(.13,.18,.12)); r=np.random.RandomState(8)
    for i in range(150):
        a=r.uniform(0,2*pi); d=r.uniform(R*1.35,R*2.4); X,Y=x+d*math.cos(a),y+d*math.sin(a); brush(c,[(X,Y),(X+30*math.cos(a+.4),Y+30*math.sin(a+.4)),(X+75*math.cos(a+.2),Y+75*math.sin(a+.2))],16,(.34,.40,.22) if i%3 else INK,t0=1)
    ell(c,x,y,R*1.36,R*1.36,INK)
    for i in range(15):
        a=(i+.03)/15*2*pi; b=(i+.97)/15*2*pi; m=(a+b)/2; k=.06*math.sin(i*5.1)-.10*math.cos(m-.8)
        P=[(x+q*R*math.cos(z),y+q*R*math.sin(z)) for q,z in((1.02,a),(1.02,m),(1.02,b),(1.32,b),(1.34,m),(1.32,a))]; shape(c,P,tuple(cl(q+k) for q in(.62,.65,.48)),9,n=5); brush(c,[(x+1.24*R*math.cos(a+.08),y+1.24*R*math.sin(a+.08)),(x+1.27*R*math.cos(m),y+1.27*R*math.sin(m)),(x+1.24*R*math.cos(b-.1),y+1.24*R*math.sin(b-.1))],14,(.86,.88,.66),.6)
    shaft(c,x,y,R,R*water,3)
def pool(c,x,y,r,t,fc,amp=1.,under=None):
    Q=[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*pi,33)[:-1]]; path(c,np.array(Q)); c.set_line_width(20); c.set_source_rgb(*INK); c.stroke(); path(c,np.array(Q)); fill(c,rad(x,y,r,(0,(.62,.68,.42)),(.7,(.30,.40,.30)),(1,(.08,.14,.13))))
    with clip(c,np.array(Q)):
        if under: under()
        fc()
        full_=(.55,.80,.72); c.set_operator(MUL); ell(c,x,y,r,r,full_,.75); c.set_operator(C.OPERATOR_OVER)
        for i in range(4): q=(t*.8+i/4)%1; ring(c,x,y,r*q*1.1,r*q*1.1,16*(1-q)+4,INK,.35*amp); ring(c,x-4,y-5,r*q*1.1,r*q*1.1,8*(1-q)+3,(.93,1,.80),.7*amp*(1-q*.6))
def upwell(c,x,y,r,t,fc):
    """looking up out of the water at the round sky"""
    rect(c,-700,-700,2500,3400,(.02,.04,.04)); shaft(c,x,y,1500,r,8,up=1); Q=np.array([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*pi,41)[:-1]]); path(c,Q); c.set_line_width(26); c.set_source_rgb(*INK); c.stroke(); path(c,Q); fill(c,rad(x,y,r,(0,(.97,.95,.70)),(1,(.62,.64,.38))))
    with clip(c,Q): fc()
    glow(c,x,y,r*2.1,(.95,.95,.62),.28)
# ---------- the monster: a head with no eyes, only his mouths
def mouth(c,x,y,s,o,rot=0,t=0):
    """a human mouth, o 0..1 open"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); h=10+88*o
    shape(c,[(-92,0),(-44,-26-h*.30),(0,-16-h*.34),(44,-26-h*.30),(92,0),(56,24+h*.62),(0,36+h*.74),(-56,24+h*.62)],(.66,.36,.33),8)
    Q=shape(c,[(-76,0),(-38,-8-h*.28),(0,-4-h*.30),(38,-8-h*.28),(76,0),(44,6+h*.55),(0,10+h*.62),(-44,6+h*.55)],(.06,.01,.02),5)
    with clip(c,Q):
        for i in range(-4,5): shape(c,[(i*17-8,-60),(i*17+8,-60),(i*17+7,-h*.26+16-abs(i)*1.5),(i*17-7,-h*.26+16-abs(i)*1.5)],(.93,.89,.74),3,sp=False,wb=.5)
        if o>.35: ell(c,0,h*.66,42,24,(.55,.18,.19))
    brush(c,[(-34,-26-h*.26),(-8,-22-h*.28),(20,-27-h*.27)],7,(.95,.68,.60),.7); c.restore()
def thing(c,x,y,s,t,o,rot=0,sil=None,near=1):
    """head centre at x,y ; o = function(i) -> how open mouth i is"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    neck=[(0,150),(26+16*math.sin(t*1.7),520),(-34,900),(10,1400)]
    if sil: limb(c,neck,190,330,sil,0); poly(c,[(-200,-150),(-140,-370),(0,-430),(140,-370),(200,-150),(196,90),(120,300),(0,372),(-120,300),(-196,90)],sil); c.restore(); return
    limb(c,neck,200,340,WET,12); brush(c,[(p[0]+62,p[1]) for p in neck],110,WSH,.75,t0=1,t1=1); brush(c,[(p[0]-74,p[1]) for p in neck],22,(.95,1,.90),.7,t0=1,t1=1)
    for i in range(7): yy=390+i*130; brush(c,[(-96-i*6,yy),(0,yy+34),(100+i*6,yy-4)],9,INK,.55)
    Q=shape(c,[(-200,-150),(-140,-370),(0,-430),(140,-370),(200,-150),(196,90),(120,300),(0,372),(-120,300),(-196,90)],WET,13)
    with clip(c,Q):
        poly(c,[(70,-460),(110,-150),(150,60),(90,240),(50,420),(400,420),(400,-460)],WSH,.75); hatch(c,70,-300,230,360,17,-.9,6,INK,.55,ln=90); brush(c,[(-172,-180),(-120,-345),(-20,-405)],24,(.97,1,.92),.8)
        for k in(-1,1): ell(c,k*88,-150,62,46,WSH,.75); brush(c,[(k*30,-150),(k*88,-120),(k*146,-152)],9,INK,.55); brush(c,[(k*40,-196),(k*88,-214),(k*140,-190)],8,INK,.4)   # skin grown over the eyes
        for a in[(-60,-400,-30,-300),(40,-410,60,-310),(-150,-40,-120,40)]: brush(c,[(a[0],a[1]),((a[0]+a[2])/2+10,(a[1]+a[3])/2),(a[2],a[3])],6,(.25,.42,.40),.7)
    for i,(mx,my,ms,mr) in enumerate([(0,168,1.12,0),(-96,-42,.62,-.22),(92,-36,.60,.24),(-60,-262,.56,.12),(76,-280,.50,-.16),(-4,-128,.44,.05),(-136,96,.42,-.5),(138,90,.42,.5),(6,520,.74,.10),(-20,740,.66,-.12),(18,940,.8,.08)]): mouth(c,mx,my,ms,cl(o(i)),mr,t)
    # water running down
    for i in range(6): X=-150+i*62; q=(t*.7+i*.37)%1; brush(c,[(X,300-abs(X)*.6),(X+4,360+q*120),(X,400+q*200)],13,(.88,.97,.90),.7*(1-q))
    for i in range(9): u=(i-4)/4; brush(c,[(u*120,-405),(u*215,-250),(u*236+10*math.sin(t*1.6+i),60),(u*214+14*math.sin(t*1.6+i),300+40*(i%3))],22,(.08,.14,.13)) if abs(u)>.7 else None
    c.restore()
# ---------- shots
def reflect(c,t,**k): 
    boy(c,540,850,.92,t=t,**k)
def s_scream(c,t,u,d):
    k=ease(u/.8); cam(c,1.0+.26*k,540,860,t,5+10*(1-ease(u/.5))); topwell(c,540,860,600,t,.70); a=1-.10*abs(math.sin(t*17))
    pool(c,540,860,420,t,lambda:boy(c,540,820,1.02,t=t,mouth='open',mo=1.15*a,eyes=1.25,pr=12,brow=1.3,look=(0,-.1)),1.); nite(c,.22); speed(c,540,860,720,40,int(t*10))
def s_yet(c,t,u,d):
    cam(c,1.02+.14*ease(u),540,760,t,4)
    def f(): tree(c,300,1000,.42,(.50,.52,.30),4); boy(c,540,770,.86,t=t,mouth='flat',look=(0,.75),pr=20,blink=blink(t,2.4,.4),brow=.5); 
    upwell(c,540,740,400,t,f)
    for i in range(3): q=(t*.9+i*.31)%1; X=250+i*280; brush(c,[(X,900+q*900),(X,940+q*900),(X,990+q*980)],14,(.85,.95,.80),.8)
    nite(c,.25)
def side(c,t,wy=1090,R=330,rp=1): wood(c,t); posts(c,540,wy,R); wback(c,540,wy,R)
def s_first(c,t,u,d):
    cam(c,1.22-.22*ease(u),540,900,t,4); wood(c,t); boy(c,540,690,.40,t=t,mouth='worry',look=(0,.8),pr=22,brow=.7); posts(c,540,1090,330); wback(c,540,1090,330); rope(c,540,470,1110,t); wfront(c,540,1090,330); echo(c,540,1080,t); grass(c,-200,1300,1660,46,150,9,INK,t); nite(c,.28)
def s_hello(c,t,u,d):
    g=ease((u-.42)/.08); cam(c,1.0+.10*g,540,820,t,4); wood(c,t); mo=abs(math.sin(t*11))*.4 if .50<u<.80 else 0
    if u<.62:
        q=ease((u-.02)/.24); y=lerp(1000,190,q); a=ease((u-.02)/.08)*(1-ease((u-.5)/.12)); s=lerp(.5,1.35,q)
        for j in range(3): txt(c,'HELLO',540+9*math.sin(t*6+j),y+j*84*s,150*s*(1-.22*j),(.96,.95,.66),edge=26*s,rot=.05*math.sin(t*5+j),a=a*(1-.36*j)) if a>.05 else None
    boy(c,540,640,.80,rot=.02*math.sin(t*2),t=t,mouth='open' if .50<u<.80 else 'worry',mo=mo,look=(0,.85),pr=20-4*g,brow=.6+.4*g,eyes=1.05)
    wback(c,540,1190,430); 
    for m in(-1,1): arm(c,[(540+m*285,1010),(540+m*400,1080),(540+m*390,1160)],540+m*365,1205,.72,m*.25,-m,120,96)
    wfront(c,540,1190,430,500)
    if u<.6: echo(c,540,1190,t,3,amp=1-ease((u-.5)/.1))
    nite(c,.2)
def s_letgo(c,t,u,d):
    k=ease((u-.40)/.5); hit=(.40<u<.60); cam(c,1.12+.26*k,540,860,t,4+9*hit); topwell(c,540,860,600,t,.70)
    def under():
        z=lerp(.55,1.55,k); y=lerp(1330,1010,k); limb(c,[(540,1500),(560,1300),(550,y+60*z)],150*z*.6,92*z*.6,(.72,.84,.70),6); whand(c,550,y,z,.06*math.sin(t*3),1,t,.15*math.sin(t*3))
    pool(c,540,860,420,t,lambda:None,1.,under); 
    if hit: speed(c,540,860,640,34,int(t*9))
    nite(c,.32)
def s_nobody(c,t,u,d):
    k=ease((u-.50)/.35); cam(c,1.0+.07*ease(u),540,985,t,4); wood(c,t); boy(c,540,600,.78,t=t,mouth='worry',look=(-.85,.6) if u<.25 else (.85,.6) if u<.50 else (0,-.2),pr=17,brow=.9,eyes=1.1)
    for m in(-1,1): arm(c,[(540+m*250,960),(540+m*430,1080),(540+m*390,900)],540+m*372,800,1.0,m*.12+.03*math.sin(t*4),-m,130,100,.26)
    wback(c,540,1240,430); wfront(c,540,1240,430,500)
    for i in range(4):   # wet fingers come over the rim
        q=ease((k*1.7-i*.22)); X=360+i*92
        if q>.01: y0=1345+(0 if i in(1,2) else -10); P=[(X,lerp(y0,y0-100,q)),(X-8,lerp(y0,y0-60,q)),(X-12,lerp(y0,y0+10,q)),(X-14+6*math.sin(t*5+i),lerp(y0,y0+85,q))]; fin(c,P,64*min(1,q*2))
    nite(c,.25)
def s_wrist(c,t,u,d):
    k=ease((u-.12)/.42); hit=(.50<u<.66); pull=26*ease((u-.5)/.08)*(1+.5*math.sin(t*13)); cam(c,1.0+.14*k,560,860,t,4+10*hit)
    rect(c,-700,-700,2500,3400,(.02,.04,.04)); wood(c,t,700); Q=shape(c,[(-500,860),(200,800),(540,790),(880,800),(1600,860),(1600,1120),(900,1040),(540,1030),(180,1040),(-500,1120)],(.60,.63,.48),12,sp=False)
    for i in range(6): brush(c,[(-60+i*245,800),(-64+i*250,930),(-80+i*256,1090)],14,t0=1,t1=1); brush(c,[(-20+i*245,850),(60+i*245,836),(130+i*245,846)],14,(.86,.88,.66),.6)
    Q=np.array([(-500,1120),(180,1040),(540,1030),(900,1040),(1600,1120),(1600,2600),(-500,2600)],float); path(c,Q); fill(c,lin(0,1030,0,1500,(0,(.10,.16,.14)),(1,(.01,.02,.02))))
    for j in range(3): 
        for i in range(7): brush(c,[(-100+i*220+j%2*110,1090+j*130),(-20+i*220+j%2*110,1084+j*130),(70+i*220+j%2*110,1092+j*130)],10,(.32,.40,.33),.6-.18*j)
    y=pull
    for i in range(4):  # back part of the fingers
        q=ease(k*1.8-i*.22); X=420+i*74
        if q>.02: limb(c,[(520+i*26,1800),(X+20,1250),(X+6,lerp(1500,800+y,q))],64,58,WSH,9)
    # his arm lies over the rim, hand hanging into the dark
    limb(c,[(330,830+y),(480,850+y),(640,900+y)],150,128,(.84,.62,.47),12); hand(c,740,985+y,1.65,2.35+.05*math.sin(t*7),skin=(.84,.62,.47),spread=.26 if u<.5 else .34,mir=-1)
    limb(c,[(560,868+y),(640,900+y),(690,940+y)],128,120,(.84,.62,.47),0); brush(c,[(330,890+y),(480,908+y),(630,960+y)],44,SKD,.6)
    limb(c,[(-260,640),(60,740+y*.4),(330,832+y)],250,196,YEL,13); brush(c,[(-260,720),(60,810+y*.4),(320,890+y)],80,(.40,.25,.10),.7); brush(c,[(-260,560),(60,660+y*.4),(320,760+y)],24,(1,.85,.45),.8); limb(c,[(330,740+y),(338,830+y),(322,920+y)],50,50,(.66,.44,.12),9)
    for i in range(4):  # front part closes over the wrist
        q=ease(k*1.8-.45-i*.22); X=430+i*70
        if q>.02: top=(X,782+i*20+y); fin(c,[top,(X-26,lerp(800,840,q)+i*20+y),(X-34,lerp(810,930,q)+i*20+y),(X-8,lerp(820,1010,q)+i*20+y+8*math.sin(t*6+i))],62)
    if hit: speed(c,540,900,700,34,int(t*9))
    nite(c,.22)
def s_yell(c,t,u,d):
    cam(c,1.05+.22*ease(u/.5),540,860,t,14); rect(c,-700,-700,2500,3400,(.62,.60,.30)); speed(c,540,800,560,56,int(t*10)); m=abs(math.sin(t*9)); boy(c,540,800,1.32,rot=-.06+.02*math.sin(t*12),t=t,mouth='open',mo=.55+.45*m,look=(.2,.6),pr=13,brow=-.7,eyes=1.2); nite(c,.12)
def s_quiet(c,t,u,d):
    k=ease(u); pl=ease((u-.40)/.1); cam(c,1.0+.10*k,540,840,t,3)
    def f(): boy(c,540,690+50*pl,.80,t=t,mouth='worry',look=(0,.9),pr=14,brow=1.1,eyes=1.15)
    upwell(c,540,680,390,t,f)
    # his arm, stretched down to us, and the long arm that holds it
    limb(c,[(790,985),(765,1060),(660,1130)],120,88,YEL,11); brush(c,[(815,990),(790,1080),(680,1155)],36,(.40,.25,.10),.7); limb(c,[(650,1135),(625,1170),(606,1215)],74,70,(.84,.62,.47),9); hand(c,592,1262,1.0,pi+.25+.06*math.sin(t*5),skin=(.84,.62,.47),spread=.30)
    limb(c,[(200,2300),(300,1700),(440,1330),(520,1230)],360,120,WET,13); brush(c,[(290,2300),(385,1700),(490,1350),(545,1250)],110,WSH,.75); brush(c,[(110,2200),(215,1650),(395,1290)],26,(.95,1,.9),.7)
    for i in range(4): fin(c,[(520+i*8,1240-i*30),(590+i*8,1235-i*34),(668-i*2,1185-i*30),(650,1130-i*24)],46)
    for i in range(3): q=(t*.8+i*.31)%1; X=220+i*300; brush(c,[(X,900+q*900),(X,940+q*900),(X,990+q*980)],14,(.85,.95,.80),.8)
    nite(c,.30)
def s_left(c,t,u,d):
    k=ease((u-.35)/.5); cam(c,1.0+.25*ease(u),540,820,t,4); rect(c,-700,-700,2500,3400,(.80,.58,.43)); poly(c,[(700,-700),(860,300),(820,900),(960,2600),(2000,2600),(2000,-700)],SKD,.7); hatch(c,800,-300,1200,2300,28,-.9,9,INK,.5,ln=200)
    brush(c,[(-60,430-70*k),(420,230-90*k),(1130,400-60*k)],120,INK,t0=.4); 
    eye(c,540,820,440,330,(0,.10),lerp(150,105,k),ring=(.36,.34,.14))
    X,Y,r=540,820+19,lerp(150,105,k)   # in the pupil: something pale comes up
    c.save(); c.new_path(); c.arc(X,Y,r*1.5,0,2*pi); c.clip(); glow(c,X,Y+40,r*1.6,(.8,.9,.6),.35*k); thing(c,X,lerp(Y+330,Y+20,k),.30,t,lambda i:0,sil=(.62,.72,.62)); c.restore(); ell(c,X-r*.6,Y-r*.7,r*.38,r*.38,(1,1,.95))
    for q in range(5): brush(c,[(180+q*170,1230+20*abs(q-2)*-1),(210+q*170,1290),(200+q*180,1350)],9,INK,.35)
    nite(c,.12)
def s_climb(c,t,u,d):
    k=ease(u/.62); cam(c,1.0+.08*ease(u),540,840,t,4+7*(u<.2)); wood(c,t); posts(c,540,1180,350); wback(c,540,1180,350); y=lerp(1420,560,k); x=540+30*math.sin(t*1.3)
    c.save(); c.rectangle(-700,-900,2500,2090); c.clip(); sil=mix((.05,.09,.09),(.10,.16,.15),.3); thing(c,x,y,.62,t,lambda i:0,.05*math.sin(t*1.4),sil=sil); c.restore()
    wfront(c,540,1180,350,460)
    for m in(-1,1):
        q=ease((u-.02)/.14); X=540+m*250
        for i in range(4): xx=X+(i-1.5)*50; fin(c,[(xx,lerp(1260,1190,q)),(xx-4,lerp(1260,1225,q)),(xx-6,lerp(1260,1285,q)),(xx-8,lerp(1260,1345,q))],46*min(1,q*2)) if q>.02 else None
    # him, on the ground, from behind
    c.save(); c.translate(250,1480); c.scale(.62,.62); body(c,0,330,.95,mix(YEL,INK,.25),'jacket',300); P=[(-230,60),(-262,-170),(-300,-215),(-240,-262),(-262,-345),(-170,-338),(-140,-425),(-60,-372),(10,-440),(60,-378),(150,-418),(165,-335),(262,-330),(240,-245),(300,-190),(258,-60),(230,80),(150,220),(0,250),(-150,220)]; shape(c,P,(.08,.09,.11),9,sp=False)
    for a in[(-150,-220),(-40,-300),(80,-280),(170,-190)]: brush(c,[a,(a[0]*.9,a[1]+140),(a[0]*.7,a[1]+280)],13,(.32,.40,.36))
    c.restore(); grass(c,-200,1300,1900,50,190,9,INK,t); nite(c,.30)
def s_mouths(c,t,u,d):
    g=ease((u-.56)/.06); hit=.56<u<.72; cam(c,1.0+.10*ease(u/.5)+.34*ease((u-.56)/.10)+.10*ease((u-.7)/.3),540,lerp(840,800,g),t,4+20*hit); wood(c,t); full(c,(.40,.55,.50),MUL,.55); glow(c,540,760,900,(.85,.92,.55),.45)
    n=lerp(1,11,ease((u-.06)/.4))
    def o(i):
        if g>0: return g*(.86+.14*math.sin(t*19+i))
        return (.18+.5*abs(math.sin(t*(7+i%3)+i*1.9))) if i<n else .0
    thing(c,540,820,1.12,t,o,.04*math.sin(t*2)*(1-g))
    for m in(-1,1): whand(c,540+m*lerp(560,430,g),lerp(1500,1330,g),1.35,-m*.25,m,t,-m*.15*g)
    if g>.3: speed(c,540,800,760,48,int(t*11))
    nite(c,.10)
def s_end(c,t,u,d):
    g=ease((u-.42)/.10); z=1.0+.12*ease(u/.4)+.25*g+9.0*max(0,(u-.66)/.34)**3; my=720+215*1.2+60; cam(c,z,540,lerp(860,my,ease((u-.45)/.35)),t,4+12*g*(u<.8)); rect(c,-700,-700,2500,3400,(.30,.34,.20)); glow(c,540,700,900,(.95,.93,.6),.5)
    if g>.2: speed(c,540,820,620,56,int(t*11))
    boy(c,540,720,1.2,t=t,mouth='worry' if u<.42 else 'open',mo=1.25*g*(1-.08*abs(math.sin(t*17))),look=(0,-.55),pr=lerp(18,11,g),brow=1.2,eyes=1.12+.15*g,tears=1); nite(c,.12)
    full(c,(.01,.02,.02),None,ease((u-.90)/.09))
LOOP=1
F=dict(scream=s_scream,yet=s_yet,first=s_first,hello=s_hello,letgo=s_letgo,nobody=s_nobody,wrist=s_wrist,yell=s_yell,quiet=s_quiet,left=s_left,climb=s_climb,mouths=s_mouths,end=s_end)
