from common import *
BARK=(.44,.31,.22); BDK=(.17,.12,.13); BHI=(.74,.56,.36); LEAF=(.30,.46,.27); LHI=(.58,.68,.34); LDK=(.10,.20,.19); GRASS=(.17,.31,.27); DIRT=(.25,.16,.13)
WALLC=(.80,.74,.58); ROOF=(.45,.20,.18); TRIM=(.34,.24,.20); WARM=(1,.82,.42); CHI=(.78,.34,.22); CDK=(.30,.09,.12); CHH=(1,.70,.46); FLESH=(.86,.62,.54); PJ=(.84,.62,.24); HAT=(.24,.50,.47)
def glow(c,x,y,r,col=WARM,a=.5): ell(c,x,y,r,r,rad(x,y,r,(0,(*col,a)),(1,(*col,0))))
def dim(c,col=(.55,.62,.80),a=.5): full(c,col,MUL,a)
def yard(c,t,hor=900,dawn=0.):
    rect(c,-1200,-1500,3500,hor+1600,lin(0,-500,0,hor,(0,mix((.03,.08,.14),(.16,.24,.32),dawn)),(1,mix((.16,.33,.36),(.72,.58,.42),dawn))))
    r=np.random.RandomState(5)
    for i in range(6): y=r.uniform(-300,hor-420); x=r.uniform(-300,1100); brush(c,[(x,y),(x+190,y-16),(x+430,y+6)],26,mix((.22,.38,.42),(.85,.70,.52),dawn),.35)
    for i in range(16): x=-700+i*160; h=r.uniform(70,170); poly(c,[(x-90,hor+20),(x-60,hor-h*.6),(x,hor-h),(x+60,hor-h*.6),(x+90,hor+20)],mix((.07,.17,.20),(.34,.34,.30),dawn))
    shape(c,[(-1200,hor),(-300,hor-24),(540,hor+6),(1300,hor-20),(2300,hor),(2300,hor+2600),(-1200,hor+2600)],mix(GRASS,(.34,.42,.26),dawn*.7),9)
    for i in range(70): f=r.uniform(0,1)**1.4; x=r.uniform(-900,1900); y=hor+40+f*1100; s=.4+f*1.3; [brush(c,[(x+k*9*s,y),(x+k*13*s,y-20*s),(x+k*22*s+4*math.sin(t*2+i),y-40*s)],7*s,mix(GRASS,INK,.45) if i%3 else mix(GRASS,(.7,.85,.5),.4),.8,t0=.8) for k in(-1,0,1)]
def rootfoot(c,x,y,s=1.):
    for dx,l in((-62,26),(-20,40),(26,40),(74,24)): limb(c,[(x,y-46*s),(x+dx*.7*s,y-26*s),(x+dx*1.5*s,y-2*s)],34*s,13*s,BARK,6)
def eyeholes(c,y,sx,look=(0,0),blink=0,pr=17,rx=42,ry=52,mouth=0.):
    for k in(-1,1):
        x=k*sx; ell(c,x,y,rx*1.45,ry*1.4,BDK); brush(c,[(x-rx*1.5,y-ry*.9),(x,y-ry*1.65),(x+rx*1.5,y-ry*.9)],13,BHI,.7); eye(c,x,y,rx,ry,look,pr,blink,ring=(.42,.30,.10),glow=(.94,.90,.66))
        brush(c,[(x-k*rx*1.3,y-ry*2.0),(x,y-ry*1.72),(x+k*rx*1.4,y-ry*1.1)],20,INK)
    if mouth: shape(c,[(-26,y+118),(0,y+104),(26,y+118),(32,y+118+52*mouth),(0,y+118+92*mouth),(-32,y+118+52*mouth)],BDK,8)
CAN=[(-250,-1010,110),(250,-1000,110),(-310,-1130,120),(310,-1120,120),(-180,-960,100),(180,-960,100),(0,-980,110),(-230,-1260,130),(230,-1260,130),(0,-1340,150),(-90,-1160,140),(100,-1150,140),(-330,-1230,80),(330,-1230,80)]
def canopy(c,t,a=8):
    L=[(x+a*math.sin(t*6+i),y+a*math.cos(t*5+i*2),r) for i,(x,y,r) in enumerate(CAN)]
    for x,y,r in L: ell(c,x,y+3,r+11,r+11,INK)
    for x,y,r in L: ell(c,x,y,r,r,LEAF)
    for i,(x,y,r) in enumerate(L):
        if y>-1100: ell(c,x+20,y+14,r*.86,r*.8,LDK,.35)
        for k in range(3): q=i*1.7+k*2.1; u,v=x+math.cos(q)*r*.5,y+math.sin(q)*r*.5; brush(c,[(u-34,v+12),(u,v-16),(u+36,v+10)],13,LHI if v<y else INK,.75 if v<y else .6)
def tree(c,x,y,s,t,run=1.,lean=.10,look=(-.7,.2),mouth=.7,swing=1,sp=9.,arms=1.,blink=0):
    c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(t*sp)*run; c.translate(0,-28*abs(math.cos(t*sp))*run)
    for m in(-1,1):
        b=a*m; hx,hy=m*48,-360; th=.20*run+.62*b+(0 if run else m*.10); kx,ky=hx+180*math.sin(th),hy+180*math.cos(th); ph=th-(.25+.75*max(0,-b))*run; fx,fy=kx+175*math.sin(ph),ky+175*math.cos(ph)
        limb(c,[(hx,hy-60),(kx,ky),(fx,fy-30)],118,70,BARK if m>0 else mix(BARK,INK,.25),11); brush(c,[(hx+18,hy),(kx+14,ky),(fx+10,fy-50)],18,BDK,.7); rootfoot(c,fx,fy,1.)
        if run and b<-.2: [ell(c,fx-40-i*38,fy+10-i*16*abs(b),11,9,DIRT) for i in range(4)]
    c.rotate(lean)
    for m in(-1,1):
        w=.35*math.sin(t*sp+m)*arms; e=(m*330,-760-130*w); h=(m*(400),-930-190*w); limb(c,[(m*70,-700),(m*210,-690),e,h],66,30,BARK,10)
        for q in(-.7,-.2,.3,.8): an=q+m*.15; limb(c,[h,(h[0]+46*math.sin(an),h[1]-46*math.cos(an)),(h[0]+96*math.sin(an*1.25),h[1]-96*math.cos(an*1.25))],20,8,BARK,6)
    if swing:
        z=.45*math.sin(t*sp*.5)-.5*run; px,py=230,-690; qx,qy=px+300*math.sin(z),py+300*math.cos(z)
        for k in(-34,34): brush(c,[(px+k,py),(px+k*.9+(qx-px)*.5,py+(qy-py)*.5),(qx+k,qy)],11,(.86,.78,.58),t0=1,t1=1); 
        quad(c,[(qx-58,qy-6),(qx+58,qy-6),(qx+58,qy+20),(qx-58,qy+20)],(.70,.26,.20),7)
    Q=shape(c,[(-118,-310),(-98,-500),(-104,-700),(-150,-940),(150,-940),(104,-700),(98,-500),(118,-310),(50,-270),(-50,-270)],BARK,13)
    with clip(c,Q):
        poly(c,[(40,-960),(50,-600),(40,-250),(200,-250),(200,-960)],BDK,.55); hatch(c,40,-900,120,-280,18,-1.2,5,INK,.5,ln=70)
        for i,k in enumerate((-80,-46,-8,30,72)): brush(c,[(k*1.1,-900),(k+9*math.sin(i),-720),(k*.92,-480),(k*1.05,-290)],8,INK if i%2 else BHI,.6)
    eyeholes(c,-720,56,look,blink,15,34,42,mouth); canopy(c,t,6+7*run)
    c.restore()
def leaves(c,t,n=14,x0=0,x1=1080,y0=100,y1=1400,vx=-260,seed=1,s=1.):
    r=np.random.RandomState(seed)
    for i in range(n):
        x=x0+(r.uniform(0,1)*(x1-x0)+t*vx*r.uniform(.6,1.3))%(x1-x0); y=y0+(r.uniform(0,1)*(y1-y0)+t*190*r.uniform(.5,1.2))%(y1-y0); c.save(); c.translate(x,y); c.rotate(t*3+i); shape(c,[(-26*s,0),(0,-13*s),(28*s,0),(0,13*s)],LHI if i%2 else LEAF,5,n=5); c.restore()
# ---------- the boy
def boy(c,x,y,s,rot=0,t=0,bd=1,**k):
    c.save(); c.translate(x,y); c.rotate(rot)
    if bd: body(c,0,352*s,s*.98,PJ,'plain',250); [brush(c,[(-235*s,(560+j*120)*s),(0,(586+j*120)*s),(235*s,(560+j*120)*s)],30*s,(.45,.24,.18),.75,t0=1,t1=1) for j in range(5)]
    face(c,'kid',0,0,s,t=t,**k); c.scale(s,s)
    Q=shape(c,[(-262,-140),(-262,-270),(-170,-400),(0,-440),(170,-400),(262,-270),(262,-140),(0,-178)],HAT,11)
    with clip(c,Q):
        for j in range(-5,6): brush(c,[(j*26,-440),(j*46,-300),(j*50,-130)],10,INK if j%2 else mix(HAT,(1,1,1),.35),.55)
        poly(c,[(70,-460),(130,-300),(110,-120),(300,-120),(300,-460)],INK,.35)
    shape(c,[(-280,-120),(-276,-196),(0,-236),(276,-196),(280,-120),(0,-160)],mix(HAT,(1,1,1),.2),10)
    for a in range(9): pass
    shape(c,[(58*math.cos(a)*(1 if i%2 else .78),-462+54*math.sin(a)*(1 if i%2 else .78)) for i,a in enumerate(np.linspace(0,2*pi,17)[:-1])],(.90,.84,.66),9); c.restore()
def boyback(c,x,y,s,t,run=1):
    c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(t*14)*run; c.translate(0,-14*abs(math.cos(t*14))*run)
    for m in(-1,1): l=max(0,m*a); limb(c,[(m*56,-270),(m*62,-140-50*l),(m*58,-20-100*l)],84,64,mix(PJ,INK,.15),9); ell(c,m*58,-4-102*l,46,26,INK); ell(c,m*58,-6-102*l,37,18,SKIN)
    for m in(-1,1): P=[(m*120,-560),(m*200,-480-40*m*a),(m*216,-390-130*m*a)]; limb(c,P,76,60,PJ,9); ell(c,P[-1][0],P[-1][1],34,34,INK); ell(c,P[-1][0],P[-1][1],26,26,SKIN)
    Q=shape(c,[(-118,-610),(0,-636),(118,-610),(150,-420),(140,-220),(0,-200),(-140,-220),(-150,-420)],PJ,10)
    with clip(c,Q): [brush(c,[(-170,-560+j*90),(0,-545+j*90),(170,-560+j*90)],24,(.45,.24,.18),.75,t0=1,t1=1) for j in range(5)]; poly(c,[(60,-650),(80,-400),(50,-180),(200,-180),(200,-650)],INK,.3)
    for bx,by,r in((-120,-650,44),(-60,-625,46),(0,-618,46),(60,-625,46),(120,-650,44)): ell(c,bx,by,r+7,r+7,INK)
    for bx,by,r in((-120,-650,44),(-60,-625,46),(0,-618,46),(60,-625,46),(120,-650,44)): ell(c,bx,by,r,r,(.20,.12,.11)); brush(c,[(bx-20,by),(bx,by-20),(bx+20,by-4)],8,(.40,.25,.19))
    shape(c,[(-164,-680),(-160,-800),(-100,-880),(0,-905),(100,-880),(160,-800),(164,-680),(0,-650)],HAT,10); [brush(c,[(j*16,-900),(j*30,-790),(j*31,-670)],8,INK,.5) for j in range(-4,5)]; ell(c,0,-915,42,40,INK); ell(c,0,-915,33,31,(.90,.84,.66)); c.restore()
# ---------- the thing that lives in the shell
def chit(c,P,w0,w1,col=CHI):
    limb(c,P,w0,w1,col,11); Q=spl(P,False,8); d=np.gradient(Q,axis=0); L=np.hypot(d[:,0],d[:,1])+1e-6; n=np.stack([-d[:,1],d[:,0]],1)/L[:,None]; w=np.linspace(w0,w1,len(Q))
    brush(c,(Q+n*(w*.24)[:,None])[::4],w0*.36,CDK,.55,n=4); brush(c,(Q-n*(w*.30)[:,None])[::4],w0*.13,CHH,.85,n=4)
    for i in range(3,len(Q)-2,4): a,b=Q[i]-n[i]*w[i]*.48,Q[i]+n[i]*w[i]*.48; brush(c,[tuple(a),tuple(Q[i]+d[i]/L[i]*w[i]*.14),tuple(b)],7,CDK,.55,t0=.5,t1=.5)
    for i in range(2,len(Q)-2,3): p=Q[i]-n[i]*w[i]*.5; brush(c,[tuple(p),tuple(p-n[i]*16+d[i]/L[i]*8),tuple(p-n[i]*30+d[i]/L[i]*20)],8,INK,1,t0=1)
def crableg(c,x,y,kx,ky,fx,fy,w=90):
    chit(c,[(x,y),((x+kx)/2,(y+ky)/2-20),(kx,ky)],w,w*.8); mx,my=lerp(kx,fx,.55),lerp(ky,fy,.5); chit(c,[(kx,ky),(lerp(kx,mx,.5)+(mx-kx)*.15,lerp(ky,my,.5)),(mx,my)],w*.84,w*.55); ell(c,kx,ky,w*.50,w*.50,INK); ell(c,kx,ky,w*.40,w*.40,CHI); ell(c,kx-w*.12,ky-w*.14,w*.13,w*.10,CHH)
    sg=1 if fx>x else -1; shape(c,[(mx-w*.30,my-8),(mx+w*.30,my-8),(lerp(mx,fx,.6)+w*.16,lerp(my,fy,.6)),(fx,fy),(lerp(mx,fx,.6)-w*.16,lerp(my,fy,.6))],mix(CHI,INK,.45),9,n=6)
def claw(c,x,y,s,rot,op=.5,mir=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s)
    c.save(); c.translate(70,-120); c.rotate(.12+.55*op); shape(c,[(-44,30),(46,20),(84,-90),(60,-230),(-6,-330),(14,-210),(-4,-110),(-30,-50)],mix(CHI,INK,.12),11); [shape(c,[(8-j*3,-90-j*50),(-22-j*2,-104-j*50),(6,-122-j*50)],(.95,.88,.70),5,sp=False) for j in range(4)]; c.restore()
    Q=shape(c,[(-60,90),(-130,-20),(-150,-150),(-110,-290),(-20,-400),(-40,-270),(-20,-160),(60,-110),(120,-40),(90,60),(30,110)],CHI,13)
    with clip(c,Q):
        poly(c,[(20,-120),(0,-20),(-40,140),(200,140),(200,-120)],CDK,.5); brush(c,[(-116,-30),(-122,-160),(-80,-300)],22,CHH,.8); r=np.random.RandomState(2); [ell(c,r.uniform(-110,60),r.uniform(-120,70),9,8,CDK,.7) for _ in range(16)]
    for j in range(4): shape(c,[(-26-j*3,-180-j*46),(8-j*3,-196-j*46),(-28-j*3,-216-j*46)],(.95,.88,.70),5,sp=False)
    c.restore()
def stalk(c,P,r,t,look=(0,.4),blink=0,w=64):
    limb(c,P,w*1.15,w,FLESH,10); Q=spl(P,False,7); [brush(c,[(q[0]-w*.45,q[1]),(q[0],q[1]+12),(q[0]+w*.45,q[1])],8,mix(FLESH,CDK,.6),.7) for q in Q[2:-2:2]]
    x,y=P[-1]; ell(c,x,y,r*1.28,r*1.26,INK); ell(c,x,y,r*1.16,r*1.14,FLESH); brush(c,[(x-r*.9,y-r*.55),(x,y-r*1.08),(x+r*.9,y-r*.55)],r*.16,CHH,.8); eye(c,x,y,r*.88,r*.88,look,r*.34,blink,ring=(.80,.44,.10),glow=(.98,.92,.62))
def window(c,x,y,w,h,lit=1.,broke=0):
    quad(c,[(x-w/2-14,y-h/2-14),(x+w/2+14,y-h/2-14),(x+w/2+14,y+h/2+18),(x-w/2-14,y+h/2+18)],TRIM,8); quad(c,[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)],mix((.06,.08,.12),WARM,lit),5)
    if not broke: brush(c,[(x,y-h/2),(x,y),(x,y+h/2)],10,TRIM,t0=1,t1=1); brush(c,[(x-w/2,y),(x,y),(x+w/2,y)],10,TRIM,t0=1,t1=1)
def house(c,x,y,s,t,g=0.,kid=0,birds=0,look=(0,.4),tilt=0.,peek=0.,lit=1.,snap=.5):
    """y = ground. g 0 asleep .. 1 standing up"""
    c.save(); c.translate(x,y); c.scale(s,s); up=430*g; b=10*math.sin(t*3)*g
    if g>.02:
        for m in(-1,1):
            for j,(kx,fx,ky) in enumerate([(430,520,-360),(560,760,-250),(600,930,-60)]): a=14*math.sin(t*5+j*2+m)*g; crableg(c,m*(160+j*70),-up*.95,m*lerp(200,kx,g)+a,lerp(-60,ky-up*.55,g),m*lerp(220,fx,g),lerp(0,60-j*52,g),104-j*8)
        glow(c,0,-up*.4,520,(0,0,0),.7)
    if peek: crableg(c,250,-30,lerp(260,430,peek),lerp(-20,-150,peek),lerp(280,520,peek),20,70)
    c.translate(0,-up+b); c.rotate(tilt+.02*math.sin(t*4)*g)
    if g>.02: # soft belly and mouth parts under the porch
        Q=shape(c,[(-370,-30),(370,-30),(330,80*g),(180,170*g),(0,200*g),(-180,170*g),(-330,80*g)],mix(FLESH,CDK,.25),12)
        with clip(c,Q): [brush(c,[(-360,j*44),(0,26+j*52),(360,j*44)],9,CDK,.6) for j in range(4)]
        for i in range(-4,5): z=math.sin(t*9+i*1.3); chit(c,[(i*46,60*g),(i*60+14*z,150*g),(i*44+30*z,(236-abs(i)*14)*g)],38,14,mix(CHI,CHH,.25))
    quad(c,[(150,-1150),(250,-1150),(250,-860),(150,-860)],mix(ROOF,INK,.25),10); quad(c,[(136,-1180),(264,-1180),(264,-1140),(136,-1140)],ROOF,9)
    Q=quad(c,[(-360,-760),(360,-760),(360,0),(-360,0)],WALLC,13)
    with clip(c,Q):
        for j in range(15): brush(c,[(-380,-735+j*52),(0,-738+j*52),(380,-735+j*52)],6,mix(WALLC,INK,.5),.55,t0=1,t1=1)
        poly(c,[(150,-800),(190,-400),(150,40),(420,40),(420,-800)],(.14,.14,.24),.5); hatch(c,150,-740,350,-20,24,-.9,5,INK,.4,ln=90); poly(c,[(-400,-800),(400,-800),(400,-690),(-400,-690)],INK,.45)
    Q=shape(c,[(-430,-730),(-20,-1120),(0,-1132),(20,-1120),(430,-730),(400,-690),(0,-1040),(-400,-690)],mix(ROOF,(1,.8,.6),.1),11,sp=False)
    Q=quad(c,[(-372,-742),(0,-1070),(372,-742)],WALLC,9)
    with clip(c,Q): [brush(c,[(-380,-1020+j*52),(0,-1022+j*52),(380,-1020+j*52)],6,mix(WALLC,INK,.5),.5,t0=1,t1=1) for j in range(6)]; poly(c,[(60,-1100),(120,-700),(420,-700),(420,-1100)],(.14,.14,.24),.45)
    ell(c,0,-850,86,86,INK); ell(c,0,-850,74,74,TRIM); ell(c,0,-850,60,60,mix((.06,.08,.12),WARM,lit))
    if kid: boy(c,0,-838,.20,t=t,bd=0,mouth='open',mo=.6,look=(.0,.5),pr=14,brow=1.2,eyes=1.15)
    else: brush(c,[(0,-910),(0,-850),(0,-790)],8,TRIM,t0=1,t1=1); brush(c,[(-60,-850),(0,-850),(60,-850)],8,TRIM,t0=1,t1=1)
    for m in(-1,1): window(c,m*205,-560,150,190,lit*(1-g*.8),g>.1); window(c,m*225,-240,130,170,lit*(1-.6*g))
    quad(c,[(-96,-330),(96,-330),(96,0),(-96,0)],TRIM,10); quad(c,[(-74,-308),(74,-308),(74,0),(-74,0)],(.50,.18,.16),7); ell(c,50,-150,12,12,INK); ell(c,50,-150,8,8,(.9,.7,.3))
    if not g: quad(c,[(-170,-26),(170,-26),(190,24),(-190,24)],mix(TRIM,(1,1,1),.2),9)
    if g>.05:
        q=ease(g*1.5-.3)
        if q>.02:
            for m in(-1,1): w=18*math.sin(t*2.6+m); stalk(c,[(m*205,-560),(m*lerp(210,330,q)+w,lerp(-560,-700,q)),(m*lerp(210,300,q)+w,lerp(-565,-960,q))],lerp(50,122,q),t,(look[0],look[1]),blink(t,3.1,.4+m*.03),62)
        for m in(-1,1): # big claws
            ex,ey=m*lerp(300,690,g),lerp(-60,-200,g); hx,hy=m*lerp(260,660,g),lerp(-60,-440,g)+20*math.sin(t*3+m); chit(c,[(m*330,-20),(m*lerp(330,520,g),-40),(ex,ey),(hx,hy+60)],110,90); claw(c,hx,hy,.92*g+.02,m*.06,snap+.35*math.sin(t*6+m),-m)
    c.restore()
# ---------- shots
def bush(c,x,y,s,t,k):
    h=abs(math.sin(t*9+k)); c.save(); c.translate(x,y-46*h*s); c.scale(s,s); a=math.sin(t*9+k)
    for m in(-1,1): limb(c,[(m*50,-60),(m*56+22*a*m,-20),(m*64+40*a*m,26)],34,20,BARK,8); [limb(c,[(m*64+40*a*m,22),(m*64+40*a*m+q*26,42)],15,8,BARK,5) for q in(-1,0,1)]
    L=[(-110,-110,76),(110,-110,76),(-60,-190,84),(66,-186,84),(0,-120,96),(0,-236,64)]
    for u,v,r in L: ell(c,u,v,r+10,r+10,INK)
    for u,v,r in L: ell(c,u,v,r,r,LEAF); 
    for u,v,r in L: brush(c,[(u-r*.5,v),(u-r*.1,v-r*.5),(u+r*.5,v-r*.2)],12,LHI,.8); brush(c,[(u-r*.3,v+r*.5),(u+r*.1,v+r*.2),(u+r*.6,v+r*.4)],9,INK,.6)
    c.restore()
def picket(c,x,y,s,t,k):
    a=math.sin(t*10+k*1.6); c.save(); c.translate(x,y-26*abs(a)*s); c.rotate(.07*a+.06); c.scale(s,s)
    for m in(-1,1): limb(c,[(m*24,-30),(m*26+20*a*m,10),(m*30+36*a*m,52)],20,16,(.72,.70,.60),7)
    Q=quad(c,[(-52,-360),(0,-430),(52,-360),(52,0),(-52,0)],(.88,.86,.74),10)
    with clip(c,Q): poly(c,[(14,-440),(18,0),(80,0),(80,-440)],(.34,.36,.46),.5); brush(c,[(-30,-340),(-32,-180),(-28,-20)],7,INK,.5)
    for v in(-290,-90): ell(c,4,v,9,9,INK)
    c.restore()
def runshot(c,t,g,z,x,y):
    cam(c,z,x,y,t,7); yard(c,t,960); glow(c,210,900,420,WARM,.30*(1-g)); house(c,205,1030,.50,t,g,look=(.8,.3),lit=1.)
    sh=[(300+i*55,1330) for i in range(4)]
    ell(c,700,1336,330,34,(.03,.06,.08),.6); tree(c,690,1330,.84,t,1,.11,(-.95,.1),.9); leaves(c,t,12,-100,1180,200,1380,-420)
    for i in range(7): yy=560+i*120; brush(c,[(60-((t*900+i*210)%700),yy),(220-((t*900+i*210)%700),yy-4),(400-((t*900+i*210)%700),yy)],9,(.8,.9,.85),.4)
def s_run(c,t,u,d): runshot(c,t,0,1.05+.10*ease(u),lerp(560,600,ease(u)),900); dim(c,a=.15)
def s_loop(c,t,u,d):
    k=ease(u/.62); runshot(c,t,lerp(.85,0,ease((u-.30)/.45)) if u<.76 else 0,lerp(1.30,1.05,k),lerp(470,560,k),lerp(880,900,k)); dim(c,a=.15)
def s_hole(c,t,u,d):
    n=u<.50; f=0 if n else 1; cam(c,1.04+.07*ease(u if n else u-.5)+.05*f,540,820,t,4); rect(c,-700,-700,2500,3500,(.20,.27,.33))
    for i in range(-5,16): rect(c,i*120-14,-700,46,3500,(.16,.22,.29))
    c.save(); c.rectangle(130,170,820,980); c.clip(); c.new_path(); yard(c,t,700 if n else 560,.0 if n else .75)
    if n: tree(c,560,1560,1.12,t*.5,0,0,(0,.75),.45,0,arms=.5,blink=blink(t,2.0,.2))
    else:
        r=np.random.RandomState(3); Q=shape(c,[(300,860),(420,800),(600,790),(780,830),(850,900),(770,985),(580,1020),(390,990),(290,930)],DIRT,12); poly(c,[(350,880),(470,826),(620,822),(770,870),(770,930),(580,960),(400,940)],(.05,.04,.05)); [brush(c,[(x,y),(x+20,y+50),(x+6,y+96)],13,BARK,t1=.1,t0=.9) for x,y in((390,850),(500,822),(690,836))]
        for i in range(12): a=i/12*2*pi; ell(c,570+330*math.cos(a)+r.uniform(-20,20),900+150*math.sin(a),r.uniform(14,34),r.uniform(12,24),INK); ell(c,570+330*math.cos(a),900+150*math.sin(a)-3,20,14,mix(DIRT,(1,.8,.5),.15))
        for i in range(7): x=760+i*22-(i%2)*34-i*i*2; y=770-i*30; s=1-i*.11; ell(c,x,y,34*s,11*s,(.07,.07,.08)); [ell(c,x+(j-1)*22*s,y-10*s,8*s,10*s,(.07,.07,.08)) for j in range(3)]
        tree(c,690,596,.13,t,1,.1,swing=0)
    c.restore()
    for P in([(90,120),(990,120),(990,180),(90,180)],[(90,120),(150,120),(150,1200),(90,1200)],[(930,120),(990,120),(990,1200),(930,1200)],[(60,1140),(1020,1140),(1040,1220),(40,1220)]): quad(c,P,(.62,.46,.32),11)
    limb(c,[(540,180),(540,1140)],26,26,(.62,.46,.32),8); limb(c,[(150,600),(930,600)],24,24,(.62,.46,.32),8)
    for m in(-1,1): Q=shape(c,[(540+m*560,60),(540+m*350,60),(540+m*372,500),(540+m*450,1000),(540+m*440,1420),(540+m*640,1420)],(.62,.24,.20),11); [brush(c,[(540+m*(400+j*50),80),(540+m*(420+j*44),600),(540+m*(470+j*34),1400)],12,CDK,.6) for j in range(3)]
    c.save(); c.translate(540,1480); c.scale(1.25,1.25); 
    boyback(c,0,560,.95,t,0); c.restore(); dim(c,(.5,.6,.9) if n else (1,.9,.75),.45 if n else .25)
def s_bush(c,t,u,d):
    a=u<.50; cam(c,1.04+.06*u,540,860,t,6); yard(c,t,620,.2); k=u/.5 if a else (u-.5)/.5
    if a:
        for i in range(4): bush(c,lerp(-60,470,k)+i*300-240,770+(i%2)*60,.95,t,i*1.9)
    else:
        for i in range(9): picket(c,lerp(-330,240,k)+i*132,850,1.0,t,i)
    leaves(c,t,8,-50,1130,200,1000,-300,3)
    boy(c,540,1120,.48,t=t,mouth='worry',look=(lerp(-.8,.8,k),-.45),pr=18,brow=.8,eyes=1.1); dim(c,a=.15)
def s_birds(c,t,u,d):
    k=ease((u-.18)/.7); cam(c,1.0+.10*ease(u),540,780,t,4+5*(u>.5)); yard(c,t,1330,.25); glow(c,540,700,800,WARM,.18)
    tw=.012*math.sin(t*22)*(u>.5); house(c,540,1660,1.18,t,0,lit=lerp(1,.75,ease((u-.5)/.1)),tilt=tw)
    for i in range(15):
        m=-1 if i%2 else 1; f=(i+1)/16; x0=540+m*f*470; y0=1660-1.18*1132+f*455; q=cl((u-.15-.02*(i%5))/.75); x=x0+m*q*420+q*120*math.sin(i); y=y0-20-q*(560+60*(i%4)); w=math.sin(t*26+i) if q>0 else 0; s=.75+.5*q
        c.save(); c.translate(x,y); c.scale(s,s)
        if q>0:
            for n in(-1,1): shape(c,[(0,-8),(n*56,-34-44*w),(n*116,-14-70*w),(n*64,2-20*w),(0,18)],(.09,.10,.13),5,n=5)
            brush(c,[(-50,-26-38*w),(0,-6),(50,-26-38*w)],6,(.35,.46,.50),.8)
        else: brush(c,[(-6,10),(-6,24)],5) if 0 else None
        shape(c,[(-24,16),(-28,-10),(-10,-34),(14,-34),(28,-8),(20,18),(0,26)],(.10,.11,.14),5,n=5); ell(c,m*-6,-20,8,8,(.97,.92,.66)); ell(c,m*-6,-20,3.5,3.5,INK); shape(c,[(m*-22,-22),(m*-46,-14),(m*-22,-10)],(.86,.60,.24),4,sp=False); c.restore()
    dim(c,a=.15)
def twigs(c,hx,hy,k,t):
    """twig fingers that close round the wrist at (hx,hy)"""
    for i,o in enumerate((-120,-42,40,118)):
        A=(hx+210,hy-150+o*.9); q=1-k; B=[(hx+330+200*q,hy-260+o*.5),(hx+150+330*q,hy-190+o),(hx-20+420*q,hy-165+o),(hx-112+440*q,hy-110+o+30*q),(hx-96+430*q,hy-30+o)]
        limb(c,B,46,20,BARK if i%2 else mix(BARK,BHI,.2),9); brush(c,[(p[0]-8,p[1]-9) for p in B[:5]],8,BHI,.8)
def stripes(c,P,w0,w1):
    Q=spl(P,False,10); d=np.gradient(Q,axis=0); L=np.hypot(d[:,0],d[:,1])+1e-6; n=np.stack([-d[:,1],d[:,0]],1)/L[:,None]; w=np.linspace(w0,w1,len(Q))
    for i in range(1,len(Q)-1,3): a,b=Q[i]-n[i]*w[i]*.49,Q[i]+n[i]*w[i]*.49; brush(c,[tuple(a),tuple(Q[i]+d[i]/L[i]*18),tuple(b)],34,(.45,.24,.18),.8,t0=1,t1=1)
def s_grab(c,t,u,d):
    k=ease((u-.44)/.10); hit=.44<u<.66; cam(c,1.03+.12*ease(u),560,830,t,4+14*hit); yard(c,t,980)
    Q=shape(c,[(760,-400),(740,300),(700,800),(640,1300),(560,2100),(1700,2100),(1700,-400)],BARK,16)
    with clip(c,Q):
        for i in range(9): x=740+i*70; brush(c,[(x,-300),(x-18+22*math.sin(i),400),(x-60,1000),(x-150,1900)],22,INK if i%2 else BHI,.65)
        poly(c,[(1000,-400),(980,600),(860,1900),(1800,1900),(1800,-400)],BDK,.55)
    limb(c,[(1000,250),(860,330),(790,520),(820,640)],150,90,BARK,13)
    r=ease(u/.2); hx,hy=lerp(330,570,r),lerp(1060,860,r)+(10*math.sin(t*30) if hit else 0)
    if k>.5: hx+=18*math.sin(t*4)
    P=[(40,1900),(200,1500),(hx-95,hy+300)]; limb(c,[P[-1],(hx-45,hy+150),(hx,hy+20)],130,112,SKIN,11); hand(c,hx+34,hy-70,1.75,.34,skin=SKIN,mir=-1,spread=lerp(.20,.34,k)); limb(c,P,270,220,PJ,13); stripes(c,P,270,220)
    if k>.01: twigs(c,hx-10,hy+110,k,t)
    if hit: speed(c,560,880,700,40,int(t*10))
    leaves(c,t,6,0,1080,100,900,-120,4); dim(c,a=.15)
def s_fear(c,t,u,d):
    j=5*math.sin(t*41); cam(c,1.0+.14*ease(u),540,760,t,4); yard(c,t,1150); c.save(); c.translate(540+j,0)
    for m in(-1,1): limb(c,[(m*240,520),(m*420,440),(m*560,230),(m*600,-40)],170,90,BARK,13)
    Q=shape(c,[(-330,-300),(-270,200),(-262,700),(-300,1200),(-420,2100),(420,2100),(300,1200),(262,700),(270,200),(330,-300)],BARK,16)
    with clip(c,Q):
        for i in range(-5,6): brush(c,[(i*62,-300),(i*54+14*math.sin(i),300),(i*52,800),(i*74,1700)],17,INK if i%2 else BHI,.6)
        poly(c,[(90,-300),(130,600),(90,1900),(500,1900),(500,-300)],BDK,.5); hatch(c,90,0,270,1300,24,-1.,6,INK,.45,ln=110)
    e=ease((u-.05)/.2); eyeholes(c,560,140,(.35*math.sin(t*3)-.6*(u>.5),.15),blink(t,1.9,.3),lerp(34,21,e),96,lerp(96,118,e),0)
    for k in(-1,1):
        for q in range(2): yy=720+(t*170+q*150+k*40)%300; shape(c,[(k*(150+q*30),yy-34),(k*(150+q*30)+17,yy+6),(k*(150+q*30),yy+22),(k*(150+q*30)-17,yy+6)],(.95,.68,.24),6)
        brush(c,[(k*140,690),(k*152,800),(k*146,960)],20,(.95,.68,.24),.8)
    w=8*math.sin(t*38); shape(c,[(-90,905+w),(-40,870),(0,884),(40,870),(90,905-w),(60,960),(0,944),(-60,960)],BDK,10)
    for m in(-1,1): [ell(c,m*(110+i*60)+j,-40-i*26+(i%2)*40,130,120,INK) for i in range(5)]; [ell(c,m*(110+i*60)+j,-44-i*26+(i%2)*40,118,108,LEAF if i%2 else mix(LEAF,LDK,.4)) for i in range(5)]; [brush(c,[(m*(90+i*80)-30,20+(i%2)*30),(m*(90+i*80),-16+(i%2)*30),(m*(90+i*80)+34,16+(i%2)*30)],13,LHI,.8) for i in range(4)]
    c.restore(); leaves(c,t*1.5,20,-40,1120,60,1700,-60,6,1.25); dim(c,a=.1)
def s_home(c,t,u,d):
    k=u/.62; lk=u>.66
    if not lk:
        cam(c,1.02+.14*ease(k),540,900,t,8); yard(c,t,900); glow(c,540,700,900,WARM,.55); poly(c,[(470,1010),(610,1010),(900,2000),(180,2000)],mix(DIRT,(1,.85,.6),.3),.9); house(c,540,1030,.86,t,0,peek=0)
        for m in(-1,1): ell(c,540+m*176,548,16,22,INK,ease(k-.3)) # shapes behind the upstairs windows
        for m in(-1,1): ell(c,540+m*176,548,5,5,(1,.5,.2),ease(k-.5))
        boyback(c,540,lerp(1640,1130,ease(k)),lerp(.86,.38,ease(k)),t)
    else:
        q=(u-.66)/.34; cam(c,1.10-.06*ease(q/.3),540,820,t,4+14*(q<.25)); inside(c,t,0); quad(c,[(230,120),(850,120),(850,1500),(230,1500)],TRIM,14); quad(c,[(270,160),(810,160),(810,1500),(270,1500)],(.50,.18,.16),10)
        for a,b in((220,560),(640,1000)): quad(c,[(330,a),(750,a),(750,b),(330,b)],(.40,.13,.13),8)
        l=ease((q-.25)/.15); quad(c,[(690,1010),(880,1010),(880,1080),(690,1080)],(.5,.5,.48),8); limb(c,[(lerp(690,750,l),1045),(lerp(810,900,l),1045)],30,30,(.85,.85,.78),8)
        boy(c,540,960,.80,t=t,mouth='open',mo=.1+.1*math.sin(t*8),look=(.5,.3),pr=18,brow=.9,eyes=1.05)
        if q<.25: speed(c,540,820,740,40,int(t*10))
    dim(c,a=.15)
def inside(c,t,b,a=.0):
    rect(c,-700,-700,2500,3500,(.52,.38,.26))
    for i in range(-6,18): rect(c,i*110,-700,40,3500,(.45,.31,.22)); [ell(c,i*110+75,j*130+(i%2)*65,9,13,(.75,.58,.34),.8) for j in range(-3,10)]
def s_floor(c,t,u,d):
    br=ease((u-.30)/.45)-.9*ease((u-.80)/.2); cam(c,1.02+.08*ease(u),540,900,t,3+4*br); inside(c,t,0); glow(c,540,200,900,WARM,.45)
    rect(c,-300,1010,1700,50,TRIM); H0=1060
    def fy(x,y): return y-br*190*math.exp(-((x-540)/380)**2)*(.35+.65*math.sin(pi*cl((y-H0)/900)))
    for i in range(-7,8): # boards toward us
        a0,a1=540+i*96,540+(i+1)*96; b0,b1=540+i*300,540+(i+1)*300; n=7; L=[(lerp(a0,b0,(j/n)**1.3),H0+900*(j/n)**1.3) for j in range(n+1)]; R_=[(lerp(a1,b1,(j/n)**1.3),H0+900*(j/n)**1.3) for j in range(n+1)]; gp=14*br*(i%2)
        P=[(x+gp,fy(x,y)) for x,y in L]+[(x-gp,fy(x,y)) for x,y in R_[::-1]]; quad(c,P,mix((.56,.36,.22),(.42,.26,.17),(i%3)/2),8); brush(c,[(lerp(l[0],r[0],.4),fy(l[0],l[1])) for l,r in zip(L,R_)][::2],8,INK,.45)
        if br>.2 and i%2: brush(c,[(x,fy(x,y)) for x,y in L][::2],26*br,(.95,.45,.30),.9,t0=.3,t1=1)
    y=fy(540,1290); boylegs(c,540,y+30,.9,t); boy(c,540,y-640+6*math.sin(t*3),.66,rot=.05*math.sin(t*6)*br,t=t,bd=0,mouth='worry' if u<.4 else 'open',mo=.3,look=(0,.95),pr=lerp(22,13,br),brow=1.1,eyes=1.15)
    for i in range(6): brush(c,[(150+i*150,fy(150+i*150,1180)-40-90*((t*.8+i*.3)%1)),(165+i*150,fy(150+i*150,1180)-90-90*((t*.8+i*.3)%1))],12,(1,.95,.8),.45*br)
    dim(c,(.6,.55,.75),.35)
def boylegs(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for m in(-1,1): limb(c,[(m*56,-250),(m*62,-130),(m*62,-24)],92,72,mix(PJ,INK,.12),10); ell(c,m*68,-4,56,30,INK); ell(c,m*68,-7,46,21,SKIN)
    for m in(-1,1): limb(c,[(m*110,-470),(m*190,-390),(m*236,-330)],74,58,PJ,9); hand(c,m*262,-318,.50,m*1.5,skin=SKIN,mir=-m,spread=.3)
    Q=shape(c,[(-110,-520),(0,-540),(110,-520),(146,-380),(138,-200),(0,-180),(-138,-200),(-146,-380)],PJ,10)
    with clip(c,Q): [brush(c,[(-170,-470+j*84),(0,-455+j*84),(170,-470+j*84)],24,(.45,.24,.18),.75,t0=1,t1=1) for j in range(4)]; poly(c,[(50,-560),(70,-300),(40,-160),(200,-160),(200,-560)],INK,.3)
    c.restore()
def s_leg(c,t,u,d):
    k=ease((u-.34)/.22); k2=ease((u-.58)/.16); cam(c,1.02+.10*ease(u),lerp(540,580,u),900,t,4+10*(.72<u<.86)); yard(c,t,1120); Q=quad(c,[(-400,-400),(1500,-400),(1500,520),(-400,520)],WALLC,12)
    with clip(c,Q): [brush(c,[(-500,-60+j*92),(540,-66+j*92),(1600,-60+j*92)],9,mix(WALLC,INK,.5),.6,t0=1,t1=1) for j in range(7)]
    quad(c,[(330,-300),(690,-300),(690,500),(330,500)],TRIM,12); quad(c,[(370,-300),(650,-300),(650,500),(370,500)],(.50,.18,.16),9); window(c,60,200,250,330,.9); window(c,990,200,250,330,.9)
    rect(c,-400,640,1900,520,(.015,.02,.03))
    for x in(-20,330,760,1100): quad(c,[(x-34,640),(x+34,640),(x+34,1160),(x-34,1160)],mix(TRIM,INK,.2),10) if x!=760 or k<.05 else None
    quad(c,[(-400,520),(1500,520),(1540,650),(-440,650)],mix(TRIM,(1,1,1),.22),12); [brush(c,[(-300+i*170,530),(-310+i*176,585),(-320+i*182,645)],7,INK,.7,t0=1,t1=1) for i in range(11)]
    for m in(-1,1): ell(c,540+m*64,880,12*ease((u-.1)/.15),12*ease((u-.1)/.15),(1,.6,.25),1-k)
    if k>.01:
        kx,ky=lerp(620,980,k),lerp(980,lerp(960,690,k2),k); fx,fy=lerp(660,lerp(900,760,k2),k),lerp(1040,lerp(1180,1390,k2),k)
        c.save(); crableg(c,560,930,kx,ky,fx,fy,150); c.restore(); crableg(c,470,960,lerp(430,110,k2),lerp(960,760,k2),lerp(430,260,k2),lerp(1030,1330,k2),130) if k2>.02 else None
        rect(c,220,640,520,520,rad(480,900,260,(0,(.015,.02,.03,1)),(.6,(.015,.02,.03,.8)),(1,(.015,.02,.03,0))))
        if k2>.8: [ell(c,fx+math.cos(a)*90*(1+u),fy-20-abs(math.sin(a))*60,12,10,DIRT) for a in np.linspace(.2,2.9,7)]
    quad(c,[(-400,520),(1500,520),(1540,650),(-440,650)],mix(TRIM,(1,1,1),.22),12); [brush(c,[(-300+i*170,530),(-310+i*176,585),(-320+i*182,645)],7,INK,.7,t0=1,t1=1) for i in range(11)]
    dim(c,(.5,.6,.85),.35)
def s_lamp(c,t,u,d):
    off=.30<u<.44; g=ease((u-.44)/.10); hit=.44<u<.62; cam(c,1.02+.12*ease(u),540,780,t,4+13*hit); inside(c,t,0); quad(c,[(-500,-600),(1600,-600),(1200,120),(-120,120)],(.66,.52,.38),12)
    if g<.5: [glow(c,540+m*235,520,640,WARM,.5*(0 if off else 1)) for m in(-1,1)]
    for m in(-1,1):
        sw=16*math.sin(t*2.2+m); x=540+m*lerp(235,225,g)+sw; y=lerp(520,lerp(560,600,ease((u-.6)/.4)),g)
        if g<.06:
            limb(c,[(540+m*235,60),(540+m*235+sw*.4,300),(x,y-120)],15,15,INK,0); bl=1 if off else 0
            ell(c,x,y+6,92,92,INK); ell(c,x,y+6,80,80,mix((1,.92,.62),(.28,.20,.18),bl)); ell(c,x-26,y-16,20,26,(1,1,.92),.9*(1-bl))
            shape(c,[(x-50,y-130),(x+50,y-130),(x+150,y-6),(x,y+10),(x-150,y-6)],(.24,.44,.42),11)
        else:
            stalk(c,[(540+m*240,-60),(540+m*300+sw,220),(x,y-70),(x,y)],lerp(95,178,g),t,(-m*.35,.72),1-g if u<.56 else blink(t,1.3,.2),92)
            [brush(c,[(x+j*60,y+196),(x+j*60,y+196+50*((t+j*.3)%1)),(x+j*60,y+196+90*((t+j*.3)%1))],14,(.90,.95,.85),.8,t0=.3,t1=.8) for j in(-1,1)]
    boy(c,540,1085,.50,t=t,mouth='worry' if u<.44 else 'open',mo=.5,look=(0,-.95),pr=lerp(20,11,g),brow=1.15,eyes=1.2)
    if hit: speed(c,540,780,760,44,int(t*11))
    full(c,(.30,.34,.55),MUL,.75 if off else .25)
def s_shell(c,t,u,d):
    g=ease((u-.34)/.20); hit=.50<u<.72; z=lerp(1.10,1.0,g)+.06*ease((u-.7)/.3); cam(c,z,540,lerp(900,880,g),t,3+18*(.34<u<.66)); yard(c,t,1120); ell(c,540,420,330,330,(.90,.86,.66),.9); glow(c,540,420,760,(.95,.9,.65),.45)
    for a,b,r in((430,330,40),(640,470,56),(560,250,26)): ell(c,a,b,r,r*.9,(.74,.72,.56),.6)
    house(c,540,1360,lerp(.86,.66,g),t,g,1,look=(.05,.75),lit=1,tilt=.03*math.sin(t*20)*(.3<u<.45))
    if g>.2: r=np.random.RandomState(8); [ell(c,r.uniform(120,960),1330-(r.uniform(0,420)*(1-((t*1.3+i*.13)%1))),r.uniform(8,22),r.uniform(7,18),DIRT) for i in range(20)]
    if hit: speed(c,540,820,820,48,int(t*11))
    dim(c,(.55,.62,.85),.2)
LOOP=1
F=dict(run=s_run,hole=s_hole,bush=s_bush,birds=s_birds,grab=s_grab,fear=s_fear,home=s_home,floor=s_floor,leg=s_leg,lamp=s_lamp,shell=s_shell,loop=s_loop)
