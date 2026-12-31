from common import *
FL=(.84,.44,.44); FD=(.40,.12,.20); FH=(1,.80,.74); WOOD=(.52,.35,.20); WDK=(.20,.12,.10); GOWN=(.56,.70,.80); GDK=(.20,.27,.40); BRK=(.33,.42,.41); GSK=(.88,.66,.52); WALL=(.36,.47,.36); TOO=(.92,.88,.74)
def glow(c,x,y,r,col=(1,.82,.45),a=.5): ell(c,x,y,r,r,rad(x,y,r,(0,(*col,a)),(1,(*col,0))))
def dim(c,col=(.55,.55,.72),a=.5): full(c,col,MUL,a)
def bricks(c,x0,y0,x1,y1,w=190,h=92,seed=0,col=None,dy=0):
    r=np.random.RandomState(seed); j=0; y=y0
    while y<y1:
        x=x0-(j%2)*w*.5
        while x<x1:
            v=r.uniform(-.05,.05); b=(col(x,y) if col else BRK); shape(c,[(x+8,y+10),(x+w*.5,y+6),(x+w-8,y+10),(x+w-6,y+h-10),(x+w*.5,y+h-6),(x+8,y+h-9)],tuple(cl(q+v) for q in b),5,n=4); brush(c,[(x+24,y+24),(x+w*.4,y+19),(x+w*.7,y+24)],7,mix(b,(1,1,.9),.35),.6); x+=w
        y+=h; j+=1
def tongue(c,P,w0,w1,t=0,col=FL,groove=1,steps=0):
    limb(c,P,w0,w1,col,12); Q=spl(P,False,10); n=len(Q); d=np.gradient(Q,axis=0); L=np.hypot(d[:,0],d[:,1])+1e-6; m=np.stack([-d[:,1],d[:,0]],1)/L[:,None]; w=np.linspace(w0,w1,n)
    dk=mix(col,FD,.55); hi=mix(col,FH,.8); e=Q+m*(w*.27)[:,None]; f=Q-m*(w*.33)[:,None]
    brush(c,e[::6],w0*.34,dk,.5,t0=.5,t1=.05,n=4); brush(c,f[3:-3:6],w0*.10,hi,.9,n=4)
    if groove: brush(c,Q[4:-4:6],w0*.07,FD,.85,t0=.3,n=4)
    r=np.random.RandomState(4)
    for i in range(8,n-6,5):
        for k in(-1,1): q=Q[i]+m[i]*w[i]*k*r.uniform(.12,.22); ell(c,q[0],q[1],w[i]*.028+2,w[i]*.024+2,hi,.7)
    if steps:
        for i in range(6,n-4,7): a,b=Q[i]-m[i]*w[i]*.46,Q[i]+m[i]*w[i]*.46; brush(c,[tuple(a),tuple(Q[i]+d[i]/L[i]*w[i]*.10),tuple(b)],12,INK,.75,t0=.6,t1=.6)
def drip(c,x,y,t,L=170,k=0,w=15):
    q=(t*.7+k*.37)%1; brush(c,[(x,y),(x+2,y+L*q*.5),(x,y+L*q)],w,(.86,.95,.88),.8,t0=.1,t1=.6); ell(c,x,y+L*q,w*.62,w*.85,(.92,1,.93),.95)
# ---------- people
def girl(c,x,y,s,rot=0,**k):
    c.save(); c.translate(x,y); c.rotate(rot); body(c,0,440*s,s*.95,GOWN,'robe',285); face(c,'girl',0,0,s,**k); c.restore()
def sleeve(c,P,hx,hy,hs,hr,mir=1,w0=120,w1=96,spread=.22,fl=1.):
    limb(c,[P[-1],((P[-1][0]+hx)/2,(P[-1][1]+hy)/2),(hx,hy)],w1*.62,w1*.55,GSK,8); hand(c,hx,hy,hs,hr,skin=GSK,mir=mir,spread=spread,fl=fl)
    limb(c,P,w0,w1,GOWN,9); brush(c,[(p[0]+w0*.2,p[1]+w0*.12) for p in P],w0*.4,GDK,.6); brush(c,[(p[0]-w0*.24,p[1]-w0*.1) for p in P],w0*.10,(.9,.97,1),.8)
def back(c,x,y,s,t,run=1):
    """her from behind, feet at y"""
    c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(t*15)*run
    for m in(-1,1):
        l=max(0,m*a); limb(c,[(m*52,-250),(m*58,-130-60*l),(m*56,-10-110*l)],62,46,GSK,8); ell(c,m*56,-2-112*l,44,24,INK); ell(c,m*56,-4-112*l,36,17,(.76,.46,.40))
    for m in(-1,1): P=[(m*120,-610),(m*205,-520-30*m*a),(m*225,-420-120*m*a)]; limb(c,[P[-1],(m*232,-370-150*m*a)],40,40,GSK,7); limb(c,P,74,60,GOWN,8)
    Q=shape(c,[(-120,-660),(0,-690),(120,-660),(150,-460),(205,-210),(120+20*a,-190),(0,-215),(-120+20*a,-190),(-205,-210),(-150,-460)],GOWN,10)
    with clip(c,Q):
        poly(c,[(50,-700),(80,-400),(60,-150),(300,-150),(300,-700)],GDK,.6)
        for k in(-90,-20,50,110): brush(c,[(k*.6,-520),(k,-360),(k*1.4+12*a,-190)],9,INK,.6)
    Q=shape(c,[(-130,-930),(0,-985),(130,-930),(168,-800),(190+14*a,-560),(90,-520),(0,-540),(-90,-520),(-190+14*a,-560),(-168,-800)],(.17,.09,.08),10)
    with clip(c,Q):
        for k in range(-6,7): brush(c,[(k*12,-980),(k*24,-780),(k*27+8*a,-520)],9,(.36,.20,.16) if k%3==0 else INK,.8)
    c.restore()
def foot(c,x,y,rot=0,s=1.,leg=1,side=0):
    """bare foot in profile, sole at y, toes to the right"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); sk=mix(GSK,SKD,.35) if side else GSK
    for i in range(3,0,-1): ell(c,196+i*4,-34-i*9,36,24,INK); ell(c,196+i*4,-34-i*9,29,17,mix(sk,SKD,.25))
    Q=shape(c,[(-74,-420),(-66,-200),(-78,-95),(-112,-50),(-98,-8),(-30,0),(50,-14),(120,-4),(205,0),(250,-14),(254,-44),(222,-66),(160,-78),(95,-118),(66,-200),(74,-420)],sk,11)
    with clip(c,Q):
        poly(c,[(-140,-26),(-30,-34),(60,-46),(150,-30),(270,-18),(270,40),(-140,40)],SKD,.55); poly(c,[(24,-430),(28,-190),(52,-110),(130,-64),(300,-50),(300,-430)],SKD,.30); hatch(c,-100,-110,-20,0,13,-.8,4,INK,.5,ln=60)
    ell(c,-22,-118,20,16,SKD,.5); brush(c,[(-40,-128),(-22,-138),(-4,-128)],6,INK,.7); shape(c,[(222,-58),(250,-52),(252,-34),(226,-40)],(.97,.84,.74),4); brush(c,[(180,-62),(172,-40),(182,-16)],6,INK,.7)
    if leg:
        limb(c,[(0,-1500),(2,-800),(0,-330)],250,206,mix(GOWN,INK,.25) if side else GOWN,12); brush(c,[(62,-1500),(64,-800),(56,-300)],80,GDK,.6,t0=1,t1=1); brush(c,[(-84,-1300),(-78,-800),(-70,-330)],16,(.9,.97,1),.8)
        for k in(-1,0): brush(c,[(-96,-420+k*170),(0,-392+k*170),(92,-424+k*170)],9,INK,.6)
        limb(c,[(-96,-250),(0,-238),(96,-250)],44,44,mix(GOWN,(1,1,1),.25),9)
    c.restore()
# ---------- places
def cellar(c,seed=1,col=None,a=.62): rect(c,-700,-700,2500,3500,(.07,.08,.10)); bricks(c,-300,-200,1400,2100,seed=seed,col=col); full(c,(.10,.09,.16),None,a)
def sidestairs(c,t):
    cellar(c,3,a=.5); glow(c,160,-60,1050,(1,.80,.42),.55)
    for i,(x,y) in enumerate([(-230,150),(-10,440),(210,730)][::1]):
        quad(c,[(-900,y+40),(x+40,y+40),(x+40,2700),(-900,2700)],mix(WOOD,INK,.45),10); rect(c,-900,y+50,x+930,60,INK,.35)
        for k in range(4): brush(c,[(x-20-k*70,y+90),(x-26-k*70,y+190),(x-18-k*70,y+300)],7,INK,.5)
        quad(c,[(-900,y),(x+80,y),(x+80,y+50),(-900,y+50)],WOOD,10); brush(c,[(x-420,y+14),(x-100,y+11),(x+66,y+14)],9,(.90,.68,.40),.8)
    rect(c,-700,1330,2500,1500,lin(0,1330,0,1750,(0,(.04,.04,.07,0)),(1,(.03,.03,.05,.95))))
def frontstairs(c,t,n13=1.,nums=(9,10,11,12),pop=1.):
    """seen from the cellar floor, door light on top"""
    cellar(c,5,a=.45); glow(c,540,330,800,(1,.80,.42),.6)
    quad(c,[(395,170),(685,170),(685,560),(395,560)],(.14,.10,.10),14); quad(c,[(412,188),(668,188),(668,560),(412,560)],(1,.88,.56),6)
    P=[(lerp(560,1290,(i/12)**1.3),lerp(165,480,(i/12)**1.3)) for i in range(13)]
    for i in range(12):
        (y,h),(y2,h2)=P[i],P[i+1]; ym=lerp(y,y2,.34); k=1-i/16
        quad(c,[(540-h,ym),(540+h,ym),(540+h2*.985,y2),(540-h2*.985,y2)],mix(WDK,WOOD,.45*k),6); quad(c,[(540-h*.99,y),(540+h*.99,y),(540+h*1.03,ym),(540-h*1.03,ym)],mix(WDK,WOOD,k),6); brush(c,[(540-h,ym-3),(540,ym-5),(540+h,ym-3)],6+i*.4,(.95,.75,.45),.7*k)
        if i+1 in nums and pop>.05: txt(c,str(i+1),540-h*.72,(ym+y2)/2+2,(y2-ym)*1.25*pop,(.95,.88,.62),edge=8)
    for m in(-1,1): limb(c,[(540+m*165,430),(540+m*330,730),(540+m*560,1130)],20,44,mix(WOOD,INK,.3),8)
    return P
def slab(c,t,g,lab=1.):
    """number thirteen, the soft stair; g 0 wood .. 1 tongue"""
    col=mix(WOOD,FL,g); b=16*g*math.sin(t*3)
    Q=shape(c,[(70,1290),(300,1262-b),(540,1282),(780,1262-b),(1010,1290),(1060,1350),(1010,1430+b),(800,1470+b),(540,1484+b*1.5),(280,1470+b),(70,1430+b),(20,1350)],col,13)
    with clip(c,Q):
        poly(c,[(-50,1392),(300,1420),(540,1432),(780,1420),(1130,1392),(1130,1600),(-50,1600)],mix(col,FD if g>.5 else INK,.5),.7); brush(c,[(110,1310),(300,1290),(500,1306)],16,mix(col,FH,.8),.9)
        brush(c,[(540,1275),(546,1350),(540,1480)],22,FD,.8*g)
        r=np.random.RandomState(2)
        for i in range(34): ell(c,r.uniform(60,1020),r.uniform(1300,1400),8,5,FH,.6*g)
    if g>.4:
        for i,x in enumerate((180,370,690,900)): drip(c,x,1470,t,130,i)
    if lab>.05: txt(c,'13',185,1345,104*lab,(1,.85,.35),edge=24)
def wallpaper(c,a=.0):
    rect(c,-900,-900,2900,3700,WALL)
    for i in range(-4,14): rect(c,i*130-20,-900,56,3700,mix(WALL,INK,.22),.8)
    for j in range(-3,16):
        for i in range(-4,14): x,y=i*130+72,j*150+(i%2)*75; poly(c,[(x,y-30),(x+18,y),(x,y+30),(x-18,y)],(.62,.62,.36),.75,n=4); brush(c,[(x-26,y+34),(x,y+20),(x+26,y+34)],6,(.62,.62,.36),.6)
    full(c,(.16,.12,.24),None,a)
def door(c,x,y0,y1,hw,t,sh=0):
    quad(c,[(x-hw-50,y0-54),(x+hw+50,y0-54),(x+hw+50,y1),(x-hw-50,y1)],mix(WOOD,INK,.30),12); quad(c,[(x-hw,y0),(x+hw,y0),(x+hw,y1),(x-hw,y1)],WOOD,10)
    h=(y1-y0)
    for m in(-1,1):
        for a,b in((.07,.44),(.54,.93)): quad(c,[(x+m*hw*.12,y0+h*a),(x+m*hw*.82,y0+h*a),(x+m*hw*.82,y0+h*b),(x+m*hw*.12,y0+h*b)],mix(WOOD,INK,.22),7); brush(c,[(x+m*hw*.12+8,y0+h*a+10),(x+m*hw*.45,y0+h*a+8),(x+m*hw*.8-8,y0+h*a+10)],7,(.88,.66,.40),.6)
    ell(c,x+hw*.84,y0+h*.5,30,30,INK); ell(c,x+hw*.84,y0+h*.5,22,22,(.88,.68,.28)); ell(c,x+hw*.84-7,y0+h*.5-8,7,7,(1,.95,.75))
def hall(c,t,a=0.): wallpaper(c,a); rect(c,-900,1560,2900,1500,mix(WOOD,INK,.45)); rect(c,-900,1500,2900,66,INK); rect(c,-900,1510,2900,46,mix(WOOD,INK,.1))
def molar(c,x,y,w,h,q,up=0,sh=0.):
    """q 0 box .. 1 tooth; stands on y"""
    c.save(); c.translate(x,y); c.scale(1,-1 if up else 1); a=w/2; r=.10+.18*q; b=34*q
    P=[(-a,0),(-a*1.02-14*q,-h*.45),(-a,-h*(1-r)),(-a*(1-r),-h-b*.6),(-a*.45,-h-b),(0,-h+b*.7),(a*.45,-h-b),(a*(1-r),-h-b*.6),(a,-h*(1-r)),(a*1.02+14*q,-h*.45),(a,0)]
    Q=shape(c,P,tuple(v*(1-sh) for v in TOO),11,sp=q>.25,n=6)
    with clip(c,Q):
        poly(c,[(a*.25,-h*1.4),(a*.4,-h*.5),(a*.2,60),(a*2,60),(a*2,-h*1.4)],(.46,.42,.40),.5); hatch(c,a*.3,-h*.9,a,0,18,-.8,5,INK,.4,ln=80); brush(c,[(-a*.72,-h*.85),(-a*.78,-h*.5),(-a*.7,-h*.2)],16,(1,1,.95),.9)
        if q>0: poly(c,[(-a*1.3,-h*.16),(0,-h*.05),(a*1.3,-h*.16),(a*1.3,40),(-a*1.3,40)],(.72,.60,.34),.5*q); brush(c,[(-a*.4,-h+20),(0,-h+48),(a*.4,-h+20)],9,INK,.6*q)
    c.restore()
# ---------- shots
def lickshot(c,t,k,fy,g,rot=0.):
    """k: how far the tongue has curled over the foot"""
    sidestairs(c,t); foot(c,120,730,0,.92,1,1)
    A=np.array([(-60,1290),(260,1215),(520,1190),(760,1185),(930,1190),(1040,1205),(1100,1225)],float); B=np.array([(-60,1290),(260,1215),(520,1190),(830,1200),(1010,1110),(965,950),(735,915)],float); P=lerp(A,B,k); P[-1]+=(14*math.sin(t*8)*k,10*math.sin(t*6)*k); P=[tuple(p) for p in P]
    col=mix(WOOD,FL,g); tongue(c,P,250,150,t,col)
    foot(c,555,fy,rot,1.12)
    if k>.3: # the tip lies over the toes
        c.save(); c.rectangle(-700,-700,2500,1755); c.clip(); c.new_path(); c.rectangle(600,-700,1200,1755); c.clip(); tongue(c,P,250,150,t,col); c.restore()
        for i,(x,y) in enumerate([(700,975),(860,1010),(1000,1190),(700,1300),(420,1330)]): drip(c,x,y,t,150,i)
def s_lick(c,t,u,d):
    k=ease(u/.30); cam(c,1.12+.12*ease(u),lerp(600,650,ease(u)),950,t,5+9*(.1<u<.35)); lickshot(c,t,k,1075-14*k,1); dim(c,a=.22)
def s_count(c,t,u,d):
    g=ease((u-.60)/.08); cam(c,1.0+.10*ease(u)+.05*g,540,lerp(985,1010,u),t,4+8*(.6<u<.75)); frontstairs(c,t,pop=ease(u/.12)); c.save(); c.translate(0,42); slab(c,t,ease((u-.45)/.2),g*(1+.12*math.sin(t*6))); c.restore()
    c.save(); c.translate(540,1268); c.scale(.62,.62)
    for m in(-1,1): limb(c,[(m*70,-420),(m*74,-200),(m*70,60)],78,56,GSK,9); ell(c,m*74,74,56,34,INK); ell(c,m*74,70,46,26,GSK); [ell(c,m*74+(j-1.5)*20,92,9,8,(.97,.84,.74)) for j in range(4)]
    c.restore()
    for m in(-1,1): limb(c,[(540+m*150,1000),(540+m*158,1050),(540+m*156,1078)],34,32,GSK,7); limb(c,[(540+m*118,830),(540+m*150,910),(540+m*150,1010)],62,54,GOWN,8)
    c.save(); c.rectangle(-700,-700,2500,1720); c.clip(); girl(c,540,560,.52,t=t,mouth='worry',look=(0,.9),pr=17,brow=.9,eyes=1.1); c.restore()
    dim(c,a=.25)
def s_wall(c,t,u,d):
    k=ease(u/.75); rect(c,-700,-700,2500,3500,(.02,.02,.04)); cam(c,1.05+.06*u,540,860,t,5); X,Y=lerp(420,600,k),820; Q=np.array([(X+500*math.cos(a),Y+500*math.sin(a)) for a in np.linspace(0,2*pi,41)[:-1]])
    path(c,Q); fill(c,(.10,.08,.10)); f=ease((u-.28)/.35)
    with clip(c,Q):
        p=8*math.sin(t*3.2)*f; c.save(); c.translate(540,860); c.scale(1+p*.004,1+p*.006); c.translate(-540,-860); bricks(c,-160,270,1300,1420,215,118,7,lambda x,y:mix(BRK,FL,cl(f*1.6-.0006*abs(x-600)))); c.restore()
        if f>.2:
            for i in range(9): drip(c,130+i*118,360+(i*197)%560,t,240,i,18)
        glow(c,X,Y,520,(1,.9,.6),.35)
    pull=ease((u-.62)/.2); hx,hy=lerp(980,640,ease(u/.2))+250*pull,lerp(1300,900,ease(u/.2))+210*pull
    if pull>0:
        for dx,dy in((-72,-128),(-26,-165),(28,-158),(80,-118),(-104,-40),(0,0),(30,40)):
            vx,vy=2.1*(dx*math.cos(.35)+dy*math.sin(.35)),2.1*(-dx*math.sin(.35)+dy*math.cos(.35)); A=(640+vx,900+vy); B=(hx+vx,hy+vy); brush(c,[A,((A[0]+B[0])/2,(A[1]+B[1])/2+60*pull),B],30,(.88,.97,.88),.9,t0=.9,t1=.6,pw=-.0); ell(c,*A,26,20,(.88,.97,.88),.9)
    sleeve(c,[(1500,1900),(1180,1500),(hx+210,hy+300)],hx,hy,2.1,-.35,1,280,210,.26); 
    ell(c,X,Y,900,900,rad(X,Y,900,(0,(0,0,0,0)),(.54,(0,0,0,0)),(.62,(.01,.01,.03,.55)),(1,(.01,.01,.03,.9))))
def s_cord(c,t,u,d):
    g=ease((u-.44)/.10); hit=.46<u<.72; sq=g*(.5+.5*math.sin((u-.46)*22)) ; cam(c,1.0+.16*ease(u),540,800,t,4+14*hit); rect(c,-700,-700,2500,3500,FD)
    for i in range(7): # arches of the throat
        f=1-i/7.5; w=(900*f+120)*(1-.22*sq); h=(1150*f+160)*(1+.05*sq); y=900+60*i*.3; col=mix(FL,(.10,.02,.06),i/6.3); P=[(540-w,y+h),(540-w*1.02,y),(540-w*.72,y-h*.62),(540-w*.18,y-h*.80),(540,y-h*.70),(540+w*.18,y-h*.80),(540+w*.72,y-h*.62),(540+w*1.02,y),(540+w,y+h)]; shape(c,P,col,13); brush(c,[(540-w*.86,y+h*.4),(540-w*.92,y-h*.1),(540-w*.62,y-h*.55)],20,mix(col,FH,.55),.8)
    pl=70*ease((u-.22)/.12)*(1-g)+60*g*sq; sw=22*math.sin(t*2.2); P=[(540,-260),(540+sw*.3,150),(540+sw,470+pl),(540+sw,640+pl)]
    limb(c,P,150,60,FL,11); brush(c,[(p[0]-22,p[1]) for p in P],14,FH,.8)
    x,y=540+sw,690+pl; Q=shape(c,[(x-34,y-90),(x+34,y-90),(x+84,y+10),(x+62,y+96),(x,y+124),(x-62,y+96),(x-84,y+10)],FL,12)
    with clip(c,Q): poly(c,[(x+14,y-100),(x+34,y),(x+10,y+140),(x+130,y+140),(x+130,y-100)],FD,.55); ell(c,x-34,y+6,16,34,FH,.9)
    r=1-ease((u-.5)/.08); q=ease(u/.18)*r+(0 if r>0 else 0)
    if q>.02: hx,hy=x+lerp(500,34,q),y+lerp(700,150,q); sleeve(c,[(1300,2100),(1000,1500),(hx+120,hy+260)],hx,hy,1.35,-.18,1,230,160,.10,.72); [limb(c,[(hx-50+i*8,hy-70-i*34),(hx-6,hy-58-i*36),(hx+44,hy-76-i*34)],40,34,GSK,8) for i in range(3)] if q>.85 else None
    if g>0:
        for i in range(6): drip(c,140+i*160,260+(i*173)%300,t,300,i,20)
    full(c,(.16,.17,.30),MUL,.80*(1-g)); 
    if hit: speed(c,540,800,700,36,int(t*10))
def s_boxes(c,t,u,d):
    g=ease((u-.56)/.09); hit=.56<u<.72; cam(c,1.0+.12*ease(u),540,900,t,4+12*hit); rect(c,-700,-700,2500,3500,mix((.05,.06,.10),FD,.8*g))
    if g>0:
        for i in range(5): brush(c,[(-200,560+i*110),(540,470+i*120),(1300,560+i*110)],40,mix(FD,INK,.5),.7*g,t0=1,t1=1)
    else: bricks(c,-300,-100,1400,1500,seed=9); full(c,(.05,.06,.12),None,.72)
    girl(c,540,lerp(900,850,ease(u/.15)),.74,t=t,mouth='worry' if g<.5 else 'open',mo=.5,look=(-.7 if u<.3 else .7,0) if u<.56 else (0,-.85),pr=lerp(19,12,g),brow=1.,eyes=1.1+.1*g)
    if g<1: rect(c,-700,1440,2500,1500,(.09,.10,.16),1-g)
    for i,x in enumerate((-60,215,865,1140)): molar(c,x,1480+(10 if i in(1,2) else 0),262,lerp(520,480,g)*(1 if i in(1,2) else .92),g,0,.0)
    molar(c,540,1500,300,250,g)
    if g>0:
        Q=shape(c,[(-300,1450),(-60,1405),(80,1470),(215,1410),(375,1475),(540,1425),(705,1475),(865,1410),(1000,1470),(1140,1405),(1400,1450),(1400,2500),(-300,2500)],FL,13); brush(c,[(-200,1500),(200,1475),(700,1510),(1200,1480)],26,FH,.7)
        dn=lerp(-500,0,g)+60*ease((u-.75)/.25); 
        for i,x in enumerate((-60,240,540,840,1140)): molar(c,x,dn+120,280,430,1,1)
        shape(c,[(-300,-900),(1400,-900),(1400,dn+140),(1140,dn+185),(990,dn+120),(840,dn+185),(690,dn+120),(540,dn+185),(390,dn+120),(240,dn+185),(90,dn+120),(-60,dn+185),(-300,dn+140)],FL,13)
    full(c,(.42,.48,.75),MUL,.75*(1-g)+.1)
def s_run(c,t,u,d):
    cam(c,1.05+.10*ease(u),540,960,t,9); P=frontstairs(c,t,nums=()); slab(c,t,1,0); i=lerp(11.6,5.2,u); a=int(i); y=lerp(P[a][0],P[a+1][0],i-a); s=lerp(.34,.84,(i/12)**1.3); back(c,540,y+14,s,t)
    for k,(n,a0,a1) in enumerate([(12,.26,.50),(11,.50,.74),(10,.74,1.01)]):
        if a0<=u<a1: q=ease((u-a0)/.06); txt(c,str(n),250 if k%2==0 else 830,600,300*(1.35-.35*q),(1,.84,.32),edge=40,rot=-.08+.16*(k%2))
    dim(c,a=.2)
def s_chase(c,t,u,d):
    cam(c,1.04+.16*ease(u),540,860,t,10); rect(c,-700,-700,2500,3500,mix(FD,INK,.55)); [brush(c,[(540-300-j*150,430-j*150),(540,360-j*170),(840+j*150,430-j*150)],30+j*8,mix(FL,FD,.65),.8) for j in range(5)]
    for m in(-1,1): quad(c,[(540+m*120,520),(540+m*1300,-900),(540+m*1300,3000),(540+m*120,640)],mix(FD,INK,.35),10); [brush(c,[(540+m*(160+j*j*22),500-j*j*14),(540+m*(190+j*j*24),620+j*10),(540+m*(170+j*j*22),760+j*j*30)],16+j*5,mix(FL,FD,.5),.8) for j in range(1,7)]
    ell(c,540,580,190,170,INK); ell(c,540,580,160,145,(.02,.0,.02)); g=t*2.2%1
    for i in range(10): # stairs going down behind her
        f=((i+g)/10)**2.0; y=lerp(640,2100,f); h=lerp(130,900,f); f2=((i+.6+g)/10)**2.0; y2=lerp(640,2100,f2); h2=lerp(130,900,f2); quad(c,[(540-h,y),(540+h,y),(540+h2,y2),(540-h2,y2)],mix(WDK,WOOD,.25+.75*f),7); brush(c,[(540-h,y),(540,y-3),(540+h,y)],8+10*f,(.95,.75,.45),.6)
    k=ease(u/.85); w=60*math.sin(t*5); T=[(540,600),(470-w*.5,690),(640+w*.5,800),(lerp(560,780,k)+w*.3,lerp(840,960,k)),(lerp(560,960,k),lerp(860,820,k)),(lerp(560,880,k),lerp(870,600,k)+14*math.sin(t*9))]
    tongue(c,T,120,lerp(90,190,k),t); [drip(c,T[-1][0]-50+i*50,T[-1][1]+70,t,150,i) for i in range(3)] if k>.4 else None
    b=16*abs(math.sin(t*9)); A=math.sin(t*9)
    sleeve(c,[(300,1300),(130,1360),(110,1250-60*A)],130,1130-70*A,.95,-.15,1,130,104,.28); sleeve(c,[(720,1300),(900,1370),(930,1260+60*A)],915,1140+70*A,.95,.15,-1,130,104,.28)
    girl(c,480,960-b,.86,rot=-.05+.04*A,t=t,mouth='open',mo=.45+.2*A,look=(.8,-.35),pr=13,brow=1.1,eyes=1.18); speed(c,540,820,740,40,int(t*10)); dim(c,a=.12)
def s_slam(c,t,u,d):
    hit=u<.22; cam(c,1.14-.10*ease(u/.2)+.10*ease((u-.5)/.5),540,860,t,4+16*hit); hall(c,t); glow(c,900,200,900,(1,.85,.5),.4); door(c,540,130,1560,350,t)
    # the bolt
    q=ease((u-.66)/.08); quad(c,[(690,420),(880,420),(880,500),(690,500)],(.55,.55,.52),8); limb(c,[(lerp(690,760,q),460),(lerp(860,960,q),460)],34,34,(.80,.80,.74),7); quad(c,[(905,415),(985,415),(985,505),(905,505)],(.45,.45,.43),8); limb(c,[(lerp(690,760,q),460),(lerp(860,900,q),460)],34,34,(.80,.80,.74),7)
    p=10*math.sin(t*7); girl(c,480,900+p,.82,t=t,mouth='open' if u<.75 else 'worry',mo=.12+.12*math.sin(t*7),look=(.75,-.5) if u<.8 else (.2,.2),pr=16,brow=1.,blink=blink(t,2.1,.2),eyes=1.08)
    sleeve(c,[(700,1290),(880,1180),(lerp(900,885,q),900)],lerp(770,850,q),590,.95,.05,-1,124,98,.16); sleeve(c,[(250,1290),(110,1220),(120,1080)],150,960,.95,-.12,1,124,98,.26)
    if hit: speed(c,540,820,700,40,int(t*10))
    for i in range(3): drip(c,300+i*240,186,t,220,i,16) if u>.5 else None
    dim(c,a=.12)
def s_dad(c,t,u,d):
    k=ease(u); cam(c,1.0+.22*k,540,740,t,3); hall(c,t,.25); glow(c,180,240,900,(1,.85,.5),.55); body(c,540,1130,.98,(.52,.24,.20),'robe',340)
    m=abs(math.sin(t*10)); talk=.42<u<.88; face(c,'driver',540,660,1.0,.015*math.sin(t*2),t=t,mouth='open' if talk else 'worry',mo=-.35+.4*m if talk else 0,look=(0,.55) if u<.45 else (.25,-.75),pr=lerp(22,11,ease((u-.05)/.4)),brow=1.1,eyes=lerp(1.,1.2,k),blink=blink(t,2.7,.6) if u<.4 else 0)
    full(c,(.72,.85,.86),MUL,.55*ease(u/.35))
    # her, from behind, in front
    c.save(); c.translate(250,1530+8*math.sin(t*2)); c.scale(.78,.78); Q=shape(c,[(-262,-60),(-250,-250),(-120,-372),(70,-380),(230,-280),(275,-60),(292,220),(330,700),(-330,700),(-288,220)],(.13,.07,.07),12)
    with clip(c,Q): [brush(c,[(j*18,-370),(j*40,-100),(j*46,600)],11,INK if j%3 else (.36,.20,.16),.8) for j in range(-6,7)]
    c.restore()
def s_smile(c,t,u,d):
    a=ease((u-.24)/.14); g=ease((u-.44)/.08); hit=.44<u<.62; cam(c,1.0+.05*u+.03*g+.12*ease((u-.7)/.3),540,820,t,3+18*hit); hall(c,t,.12+.2*g); glow(c,540,600,1000,(1,.85,.5),.25)
    door(c,540,330,1560,250,t)
    # eyes in the wallpaper
    ek=ease((u-.40)/.07)
    for m in(-1,1):
        x,y=540+m*250,330; ex=192
        if ek<.05:
            if u>.15: brush(c,[(x-ex,y+10),(x,y+60),(x+ex,y+10)],16*ease((u-.12)/.2),INK,.8)
        else:
            poly(c,[(x-ex*1.25,y),(x,y-ex*1.05),(x+ex*1.25,y),(x,y+ex*1.0)],mix(WALL,INK,.55),.9)
            eye(c,x,y,ex,165*ek,(-m*.12,.45),lerp(80,44,g),ring=(.75,.52,.14),glow=(.96,.92,.72))
            for j in range(3): brush(c,[(x-ex*1.1,y-120-j*34),(x,y-215*ek-j*34),(x+ex*1.1,y-120-j*34)],11,INK,.7-.15*j)
    # the smile: starts as a crack across the door
    W_=lerp(0,lerp(215,470,g),a); up=lerp(20,250,g); op=lerp(6,330,g)*(1+.03*math.sin(t*9)); y0=850
    if a>.02:
        P=[(540-W_,y0-up),(540-W_*.62,y0-up*.18),(540,y0+up*.10),(540+W_*.62,y0-up*.18),(540+W_,y0-up),(540+W_*.80,y0+op*.62),(540+W_*.42,y0+op*1.02+30*g),(540,y0+op*1.12+40*g),(540-W_*.42,y0+op*1.02+30*g),(540-W_*.80,y0+op*.62)]
        if g>.1: poly(c,[(540+(p[0]-540)*1.09,y0+(p[1]-y0)*1.15) for p in P],FL,g); 
        Q=shape(c,P,(.05,.01,.02),14)
        with clip(c,Q):
            ell(c,540,y0+op*.55,W_*.55,op*.45,FD,.8*g)
            if g>.05:
                for i in range(-5,6): x=540+i*92; v=(i/5.6)**2; y=y0+up*.10-v*up*1.02; h=lerp(20,155,g)*(1-.25*v); Z=shape(c,[(x-42,y-60),(x+42,y-60),(x+40,y+h*.7),(x+20,y+h),(x-20,y+h),(x-40,y+h*.7)],TOO,8,n=5); brush(c,[(x-24,y-10),(x-26,y+h*.4),(x-22,y+h*.75)],9,(1,1,.95),.8)
                for i in range(-4,5): x=540+i*88; v=(i/4.6)**2; y=y0+op*1.12+40*g-v*op*.62; h=lerp(10,120,g); shape(c,[(x-38,y+80),(x+38,y+80),(x+36,y-h*.6),(x+16,y-h),(x-16,y-h),(x-36,y-h*.6)],mix(TOO,INK,.12),8,n=5)
        if g>.3:
            q=ease((u-.50)/.22); tongue(c,[(540,y0+op*.5),(560,y0+op*.9),(600+30*math.sin(t*3),y0+op*1.0+170*q),(610+40*math.sin(t*3),y0+op*1.0+330*q),(540+90*math.sin(t*3.4),y0+op*1.0+470*q)],230,170,t,groove=q>.55,steps=q>.55); [drip(c,200+i*170,y0+60-abs(i-2)*40,t,260,i,18) for i in range(5)]
    if g<.9:
        c.save(); c.translate(0,900*g*g); girl(c,540,1125,.50,t=t,mouth='worry',look=(.9*math.sin(t*2.4),-.3),pr=17,brow=1.1,eyes=1.1); c.restore()
    if g>.3: speed(c,540,800,800,48,int(t*11))
    dim(c,a=.12)
def s_loop(c,t,u,d):
    k=ease((u-.25)/.72); cam(c,1.02+.10*ease(u),lerp(560,600,ease(u)),950,t,4); lickshot(c,t,0,lerp(640,1075,k),ease((u-.55)/.25),lerp(-.18,0,k)); dim(c,a=.22)
LOOP=1
F=dict(lick=s_lick,count=s_count,wall=s_wall,cord=s_cord,boxes=s_boxes,run=s_run,chase=s_chase,slam=s_slam,dad=s_dad,smile=s_smile,loop=s_loop)
