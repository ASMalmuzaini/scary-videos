from common import *
SK=(.88,.66,.52); GS=(.80,.68,.56); DT=(.34,.21,.14); DL=(.52,.34,.21); DD=(.15,.09,.08); GR=(.27,.42,.24); GL=(.45,.60,.30); RT=(.58,.44,.30); RD=(.30,.20,.15); STR=(.86,.68,.34); CARD=(.50,.28,.36)
NM=(.07,.16,.22)
def sky(c,m,hy=800):
    a=dict(day=((.10,.34,.38),(.32,.55,.52),(.88,.72,.42)),dusk=((.05,.16,.20),(.20,.38,.40),(.80,.52,.28)),night=((.02,.05,.09),(.05,.14,.20),(.12,.27,.32)))[m]
    rect(c,-700,-700,2500,3500,lin(0,-200,0,hy,(0,a[0]),(.6,a[1]),(1,a[2]))); hatch(c,-500,-500,1600,300,26,-.5,7,INK,.28,ln=600)
    if m=='night': ell(c,840,170,250,250,rad(840,170,250,(0,(.8,.9,.8,.35)),(1,(.8,.9,.8,0)))); ell(c,840,170,84,84,INK); ell(c,840,170,76,76,(.92,.93,.78)); ell(c,862,150,16,14,(.72,.75,.64)); ell(c,815,195,22,18,(.72,.75,.64))
def dirt(c,hy=800,rows=1,m='day'):
    Q=shape(c,[(-800,hy+8),(-200,hy-10),(300,hy+8),(800,hy-10),(1800,hy+8),(1900,2800),(-900,2800)],lin(0,hy,0,2000,(0,DL),(.4,DT),(1,DD)),9)
    r=np.random.RandomState(4)
    if rows:
        for i in range(-5,6): brush(c,[(540+i*70,hy+6),(540+i*330,hy+420),(540+i*760,2300)],46,DD,.75,t0=.05,t1=1,pw=1.2); brush(c,[(560+i*70,hy+6),(575+i*330,hy+420),(600+i*760,2300)],14,(.70,.49,.30),.5,t0=.05,t1=1,pw=1.2)
    for i in range(70):
        x,y=r.uniform(-400,1500),hy+30+r.uniform(0,1)**1.4*1100; w=(8+(y-hy)*.030)*r.uniform(.6,1.4)
        shape(c,[(x-w,y),(x-w*.3,y-w*.7),(x+w*.7,y-w*.5),(x+w,y+w*.2),(x,y+w*.5)],mix(DL,DT,r.uniform(0,1)),4,n=3)
def fence(c,hy=800,m='day'):
    col={'day':(.72,.60,.40),'dusk':(.50,.42,.34),'night':(.17,.27,.31)}[m]
    for y in(-190,-90): rect(c,-400,hy+y,1900,34,INK); rect(c,-400,hy+y+6,1900,22,mix(col,INK,.35))
    for i in range(-3,15):
        x=i*92+10*math.sin(i*3); quad(c,[(x,hy-250+8*math.sin(i*5)),(x+35,hy-292+8*math.sin(i*5)),(x+70,hy-250),(x+70,hy+24),(x,hy+24)],col,8); brush(c,[(x+48,hy-240),(x+52,hy-100),(x+48,hy+10)],9,INK,.35)
def house(c,x,y,s,m='day',lit=0):
    c.save(); c.translate(x,y); c.scale(s,s); w=(.30,.42,.40) if m!='night' else (.09,.17,.21)
    Q=quad(c,[(-300,-420),(300,-420),(300,30),(-300,30)],w,10)
    with clip(c,Q):
        for k in range(9): brush(c,[(-320,-390+k*50),(0,-387+k*50),(320,-390+k*50)],5,INK,.5,t0=1,t1=1)
        rect(c,120,-430,300,500,(.03,.06,.12),.4)
    quad(c,[(-370,-400),(0,-660),(370,-400)],(.42,.20,.15) if m!='night' else (.14,.11,.14),11)
    for k in(-160,160): quad(c,[(k-66,-300),(k+66,-300),(k+66,-150),(k-66,-150)],(.98,.76,.34) if lit else (.10,.18,.21),8); brush(c,[(k,-300),(k,-150)],8,t0=1,t1=1); brush(c,[(k-66,-225),(k+66,-225)],8,t0=1,t1=1)
    c.restore()
def garden(c,t,m='day',hy=800,h=1,rows=1):
    sky(c,m,hy)
    if h: house(c,230,hy-60,.95,m,m!='day')
    fence(c,hy,m)
    r=np.random.RandomState(7)
    for i in range(16):
        x=-150+i*92; z=r.uniform(50,85); ell(c,x,hy+6,z+8,z*.8+8,INK); ell(c,x,hy+6,z,z*.8,GR if m=='day' else mix(GR,NM,.6))
    dirt(c,hy,rows,m)
def nite(c,a=.55): full(c,(.38,.55,.66),MUL,a)
def leaf(c,x,y,s,rot,col=GL):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); Q=shape(c,[(0,0),(-34,-50),(-30,-110),(0,-165),(32,-110),(34,-50)],col,7)
    with clip(c,Q): poly(c,[(2,10),(60,0),(60,-180),(0,-180)],mix(col,INK,.45),.6)
    brush(c,[(0,0),(2,-70),(0,-140)],5); c.restore()
def mound(c,x,y,w,h=1,seed=1,leafs=1,t=0):
    r=np.random.RandomState(seed)
    Q=shape(c,[(x-w,y+50*h),(x-w*.72,y-8*h),(x-w*.35,y-34*h),(x,y-20*h),(x+w*.38,y-36*h),(x+w*.75,y-4*h),(x+w,y+50*h),(x,y+84*h)],lin(0,y-40*h,0,y+80*h,(0,DL),(1,DT)),9)
    with clip(c,Q): hatch(c,x,y-30*h,x+w,y+70*h,14,-.8,5,INK,.5,ln=60)
    for i in range(12): X=x+w*r.uniform(-1.1,1.1); Y=y+r.uniform(-10,70)*h; z=w*r.uniform(.04,.10); shape(c,[(X-z,Y),(X-z*.3,Y-z*.8),(X+z*.7,Y-z*.6),(X+z,Y+z*.3),(X,Y+z*.5)],mix(DL,DT,r.uniform(0,1)),5,n=3)
    if leafs:
        sw=.06*math.sin(t*2); leaf(c,x-w*.45,y+4,w/190,-.75+sw); leaf(c,x+w*.48,y+6,w/220,.8+sw)
def star(c,x,y,r,col):
    P=[(x+(r if i%2==0 else r*.45)*math.sin(i*pi/5),y-(r if i%2==0 else r*.45)*math.cos(i*pi/5)) for i in range(10)]; quad(c,P,col,4)
def above(c,y): c.save(); c.rectangle(-3000,-3000,8000,3000+y); c.clip()
def finger(c,x,y,s,b=(0,0,0),sk=SK,band=0,grow=1.):
    """one finger standing up from y, back of the finger to us; b = bend of the three joints"""
    above(c,y+45*s); c.translate(x,y); c.scale(s,s); c.translate(0,(1-grow)*420)
    P=[(0,160)]; a=0; L=[330,170,150]
    for i in range(3): a+=b[i]; p=P[-1]; P.append((p[0]+math.sin(a)*L[i],p[1]-math.cos(a)*L[i]))
    pts=[]; cu=0; W_=[92,82,74,60]; A=[b[0],b[0]+b[1],a]
    Lh,Rh=[],[]
    for i in range(4):
        aa=A[0] if i==0 else (A[i-1]+A[min(i,2)])/2; nx,ny=math.cos(aa),math.sin(aa); w=W_[i]
        if i==3: w=58
        Lh.append((P[i][0]-nx*w,P[i][1]-ny*w)); Rh.append((P[i][0]+nx*w,P[i][1]+ny*w))
        if i<3:
            q=((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2); nx,ny=math.cos(A[i]),math.sin(A[i]); w=(W_[i]+W_[i+1])/2-7; Lh.append((q[0]-nx*w,q[1]-ny*w)); Rh.append((q[0]+nx*w,q[1]+ny*w))
    tip=(P[3][0]+math.sin(a)*52,P[3][1]-math.cos(a)*52)
    Q=shape(c,Lh+[tip]+Rh[::-1],sk,11)
    with clip(c,Q):
        O=[((p[0]*.42+q[0]*.58),(p[1]*.42+q[1]*.58)) for p,q in zip(Lh,Rh)]; far=[(q[0]+90,q[1]) for q in Rh]
        poly(c,O+[(tip[0]+50,tip[1]-60)]+far[::-1],mix(sk,SKD,.75),.75)
        brush(c,[(p[0]*.86+q[0]*.14,p[1]*.86+q[1]*.14) for p,q in zip(Lh,Rh)],14,(1,.88,.66),.75)
        for i in(1,2):
            for k in(-1,0,1):
                u=k*.17; X=P[i][0]-math.sin(A[i])*u*130; Y=P[i][1]+math.cos(A[i])*u*130; aa=(A[i-1]+A[i])/2; q=W_[i]*(.62-.12*abs(k)); brush(c,[(X-math.cos(aa)*q,Y-math.sin(aa)*q+4),(X,Y-9),(X+math.cos(aa)*q,Y+math.sin(aa)*q+4)],8,INK,.75)
    # nail
    c.save(); c.translate(P[3][0],P[3][1]); c.rotate(a); N=shape(c,[(-36,44),(-42,-8),(-34,-52),(0,-66),(34,-52),(42,-8),(36,44),(0,56)],(.95,.80,.70),7)
    with clip(c,N): poly(c,[(-50,-46),(0,-54),(50,-46),(50,-90),(-50,-90)],(.42,.32,.24)); brush(c,[(-22,30),(-26,-10),(-20,-36)],10,(1,1,.95),.8)
    c.restore()
    if band:
        i=1; c.save(); q=((P[1][0]*.35+P[2][0]*.65),(P[1][1]*.35+P[2][1]*.65)); c.translate(*q); c.rotate(A[1]); Q=shape(c,[(-90,-44),(0,-52),(90,-44),(92,40),(0,48),(-92,40)],(.98,.78,.20),9)
        with clip(c,Q): poly(c,[(24,-70),(120,-70),(120,70),(30,70)],(.62,.36,.10),.6)
        star(c,-6,-2,33,(.86,.24,.18)); c.restore()
    c.restore()
def point(c,x,y,s,rot=0,band=1,sl=(.17,.36,.38)):
    """girl's pointing hand; fingertip at x,y, arm goes to +x"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    limb(c,[(560,70),(760,130),(1200,260)],210,280,sl,11); limb(c,[(470,50),(560,72)],150,150,SK,10)
    limb(c,[(330,150),(250,176),(300,214)],76,62,SK,10)
    Q=shape(c,[(290,-52),(400,-74),(520,-40),(560,60),(530,170),(420,210),(320,180),(280,70)],SK,11)
    with clip(c,Q): poly(c,[(270,110),(420,90),(600,120),(600,260),(270,260)],SKD,.6)
    for i in range(3): limb(c,[(360+i*8,40+i*52),(270,44+i*52),(262,72+i*50),(340,80+i*50)],66,56,mix(SK,SKD,.12*i),9)
    Q=shape(c,[(-4,0),(20,-34),(80,-42),(190,-48),(330,-58),(400,-20),(330,48),(190,42),(80,38),(20,32)],SK,10)
    with clip(c,Q): brush(c,[(10,30),(180,38),(340,46)],34,SKD,.6)
    shape(c,[(14,-30),(60,-41),(74,-30),(56,-16),(16,-14)],(.95,.80,.70),5); limb(c,[(400,-20),(330,20),(250,26)],62,50,SK,8)
    if band:
        Q=shape(c,[(118,-50),(200,-54),(204,48),(120,44)],(.98,.78,.20),8); star(c,160,-6,29,(.86,.24,.18))
    c.restore()
def bighand(c,x,y,s,t,gy=None,spread=.22,rot=0,mir=1,wave=0,sk=SK,arm=1,curl=0,fl=1.):
    above(c,gy if gy else 5000); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if arm: limb(c,[(0,300),(2,180),(0,40)],82,70,sk,7); brush(c,[(24,270),(26,150),(24,60)],24,SKD,.6)
    c.save(); c.rotate(wave); hand(c,0,0,1,0,skin=sk,spread=spread,mir=mir,curl=curl,fl=fl)
    c.restore(); c.restore()
def drops(c,x,y,t,n=16,w=120,H_=420,seed=2):
    r=np.random.RandomState(seed)
    for i in range(n):
        q=(t*1.5+r.uniform(0,1))%1; X=x+r.uniform(-1,1)*w*(.5+.5*q); Y=y+q*H_; shape(c,[(X,Y-24),(X+10,Y+4),(X,Y+16),(X-10,Y+4)],(.66,.86,.92),5)
def can(c,x,y,s,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); G=(.36,.52,.50)
    limb(c,[(90,-120),(210,-40),(150,80)],26,26,G,8); limb(c,[(-100,60),(-200,-10),(-290,-110)],52,34,G,9); shape(c,[(-270,-150),(-330,-90),(-350,-130),(-300,-180)],G,8)
    Q=shape(c,[(-120,-120),(120,-120),(130,130),(-130,130)],G,11,sp=False)
    with clip(c,Q): rect(c,40,-140,120,300,(.05,.12,.16),.5); rect(c,-130,-92,270,16,(.70,.42,.22)); brush(c,[(-92,-60),(-96,20),(-92,100)],16,(.80,.90,.82),.7)
    c.restore()
def hat(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    Q=shape(c,[(-430,30),(-300,-50),(0,-84),(300,-50),(430,30),(300,74),(0,50),(-300,74)],STR,12)
    with clip(c,Q):
        for i in range(-10,11): brush(c,[(i*18,-80),(i*42,70)],5,(.45,.30,.13),.8)
        poly(c,[(60,-100),(500,-100),(500,100),(120,100)],(.30,.17,.10),.5)
    Q=shape(c,[(-205,-20),(-190,-190),(-90,-270),(90,-270),(190,-190),(205,-20),(0,10)],STR,11)
    with clip(c,Q):
        for i in range(6): brush(c,[(-210,-240+i*46),(0,-222+i*46),(210,-240+i*46)],5,(.45,.30,.13),.8)
        poly(c,[(60,-300),(300,-300),(300,20),(90,20)],(.30,.17,.10),.5); brush(c,[(-230,-54),(0,-24),(230,-54)],62,(.13,.33,.34),t0=1,t1=1)
    for i in range(6): a=i/6*2*pi; ell(c,-120+26*math.cos(a),-56+26*math.sin(a),21,21,INK)
    for i in range(6): a=i/6*2*pi; ell(c,-120+26*math.cos(a),-56+26*math.sin(a),16,16,(.93,.90,.78))
    ell(c,-120,-56,15,15,(.85,.52,.16)); c.restore()
def granny(c,x,y,s,t,smile=1,hatd=0,rot=0,dark=0,sil=0,spr=0):
    if not sil: return granny_(c,x,y,s,t,smile,hatd,rot,dark)
    c.push_group(); granny_(c,x,y,s,t,smile,hatd,rot,0)
    for i in range(7 if spr else 0): u=(i-3)/3; X=x+u*170*s; limb(c,[(X,y-170*s),(X+u*20,y-(190+35*spr)*s),(X+u*50*spr+14*math.sin(t*3+i),y-(215+(75+30*math.cos(i*2.))*spr)*s)],30*s,12*s,(.5,.5,.4),4)
    g=c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(.07,.17,.23,sil); c.mask(g)
def granny_(c,x,y,s,t,smile=1,hatd=0,rot=0,dark=0,body_=1,hy=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if body_:
        body(c,0,430,.95,CARD,'jacket',320); quad(c,[(-335,1200),(335,1200),(420,2700),(-420,2700)],CARD,10); quad(c,[(-120,470),(120,470),(230,2700),(-230,2700)],(.84,.80,.66),9)
    c.rotate(rot); 
    ell(c,0,-20,268,262,INK); 
    for k in range(-5,6): ell(c,k*48,-120+abs(k)*42,66,66,(.72,.74,.70) if k%2 else (.62,.66,.64))
    curls(c,[(k*a,b,r) for k in(-1,1) for a,b,r in((205,-20,48),(232,40,46),(226,105,44),(200,160,38))],(.66,.69,.66),(.86,.88,.84))
    Q=shape(c,[(-205,-60),(-180,-190),(0,-250),(180,-190),(205,-60),(200,90),(165,200),(85,290),(0,308),(-85,290),(-165,200),(-200,90)],GS,11)
    with clip(c,Q):
        poly(c,[(70,-260),(110,-40),(130,120),(60,330),(330,330),(330,-260)],SKD,.6); hatch(c,90,60,200,280,15,-.9,5,INK,.5,ln=70)
        for k in(-1,1):
            for q in range(3): brush(c,[(k*(150+q*10),92+q*20),(k*(168+q*8),112+q*24),(k*(172+q*6),142+q*26)],6,INK,.7)
            brush(c,[(k*62,130),(k*112,180),(k*118,250)],8,INK,.75); ell(c,k*128,140,48,34,(.85,.33,.27),.28)
        for q in range(3): brush(c,[(-90,-132+q*24),(0,-142+q*24),(90,-130+q*24)],6,INK,.55)
    for k in(-1,1):
        ell(c,k*92,20,84,80,INK); ell(c,k*92,20,72,68,lin(k*92-60,-40,k*92+60,90,(0,(.92,.97,.90)),(.5,(.62,.80,.78)),(1,(.30,.48,.50)))); brush(c,[(k*92-36,44),(k*92-6,4),(k*92+22,-30)],15,(1,1,1),.8)
    brush(c,[(-14,14),(0,6),(14,14)],12,t0=1,t1=1); brush(c,[(-26,112),(-8,130),(20,128),(30,110)],9)
    w=90+34*smile
    brush(c,[(-w,186-22*smile),(-44,212),(44,212),(w,186-22*smile)],12); brush(c,[(-34,238),(34,238)],6,SKD)
    for k in(-1,1): brush(c,[(k*w,168-22*smile),(k*(w+12),186-22*smile),(k*(w-4),204-22*smile)],7)
    poly(c,[(-230,-260),(230,-260),(230,-60),(0,-40),(-230,-60)],INK,.55)
    if dark: poly(c,[(-215,-260),(215,-260),(215,100),(150,240),(0,320),(-150,240),(-215,100)],(.02,.05,.08),dark)
    hat(c,0,-105+hatd,1.0); c.restore()
def root(c,P,w,col=RT):
    limb(c,P,w,w*.25,col,6); brush(c,[(p[0]+w*.14,p[1]+w*.12) for p in P],w*.34,RD,.8)
def roothand(c,x,y,s,rot,mir=1,t=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s); root(c,[(10,1100),(40,640),(-20,280),(0,10)],100)
    for i,(a,L) in enumerate([(-.75,250),(-.34,330),(.02,350),(.36,320),(.74,240)]):
        w=.12*math.sin(t*5+i); a2=a+.5*(1 if a<0 else -1)+w; x1,y1=math.sin(a)*L*.55,-math.cos(a)*L*.55; root(c,[(a*40,30),(x1,y1),(x1+math.sin(a2)*L*.5,y1-math.cos(a2)*L*.5)],44); brush(c,[(x1,y1),(x1+30,y1-20),(x1+64,y1-14)],7,RD)
    c.restore()
def monster(c,x,y,s,t,op=1.,ey=1.):
    """the gardener: an old root that wears grandma; every eye on it is open"""
    c.save(); c.translate(x,y); c.scale(s,s); r=np.random.RandomState(6)
    body(c,0,470,1.1,CARD,'jacket',350)
    for i in range(9): u=(i-4)/4; root(c,[(u*70,330),(u*190,450),(u*330+20*math.sin(t*3+i),640+70*math.sin(i*2.)),(u*380,900)],54)
    # sprouts
    for i in range(9):
        u=(i-4)/4; sw=20*math.sin(t*2.3+i); X=u*230; Y=-320+90*u*u; limb(c,[(X,Y+50),(X+u*60+sw*.4,Y-110),(X+u*130+sw,Y-210-70*math.cos(i*2.))],34,12,(.78,.74,.50),6); 
        if i%2==0: leaf(c,X+u*130+sw,Y-200-70*math.cos(i*2.),.62,u*.9+sw*.01,GL)
    Q=shape(c,[(-310,-70),(-285,-230),(-160,-345),(10,-330),(150,-360),(290,-240),(325,-50),(290,120),(330,270),(230,430),(40,470),(-150,455),(-290,330),(-280,130)],lin(-300,-300,300,450,(0,(.80,.62,.40)),(.5,RT),(1,RD)),14)
    with clip(c,Q):
        poly(c,[(130,-400),(190,-100),(150,150),(210,300),(100,520),(500,520),(500,-400)],RD,.6); hatch(c,140,-250,330,440,17,-.8,6,INK,.55,ln=110)
        for i in range(26): X,Y=r.uniform(-300,300),r.uniform(-330,440); brush(c,[(X-26,Y),(X,Y+8),(X+28,Y-2)],7,RD,.8)
        for k in range(5): brush(c,[(-120+k*60,-270),(-130+k*62,-200),(-118+k*60,-140)],7,INK,.4)
    M=1.0*op; Q=shape(c,[(-262,150),(-150,205),(0,222),(150,205),(262,150),(225,250+60*M),(110,310+110*M),(-110,310+110*M),(-225,250+60*M)],(.07,.02,.03),13)
    with clip(c,Q):
        for i in range(-7,8):
            u=i/7; X=i*36; y0=222-u*u*66; L=(66 if i%2 else 46); shape(c,[(X-17,y0-34),(X+17,y0-34),(X+15,y0+L*.6),(X,y0+L),(X-15,y0+L*.6)],(.93,.78,.40),6,sp=False,wb=.6); brush(c,[(X-7,y0-10),(X-6,y0+L*.5)],6,(1,.95,.75),.8)
            y1=312+110*M-u*u*100; shape(c,[(X+3,y1+34),(X+33,y1+34),(X+31,y1-L*.5),(X+18,y1-L*.9),(X+5,y1-L*.5)],(.80,.62,.30),6,sp=False,wb=.6)
    E=[(-120,10,78),(122,-4,86),(4,-130,58),(-212,-120,44),(196,-168,48),(-84,-226,40),(98,-258,34),(16,96,40),(-236,60,32),(252,92,36),(-10,-30,26),(214,-60,22)]
    for i,(X,Y,R_) in enumerate(E):
        o=cl(ey*(len(E)+3)-i-1); lk=(math.sin(t*5+i*2)*.5*(ey<1),.1); eye(c,X,Y,R_,R_*.92,lk,R_*.27,blink=1-ease(o),glow=(.96,.92,.70))
    # her glasses still hang on it
    c.save(); c.translate(6,14); c.rotate(.20)
    for k in(-1,1):
        c.new_path(); c.arc(k*122,0,102,0,2*pi); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke(); c.new_path(); c.arc(k*122,0,102,0,2*pi); c.set_source_rgb(.80,.62,.28); c.set_line_width(9); c.stroke()
    brush(c,[(-22,0),(0,-12),(22,0)],18,t0=1,t1=1); c.restore()
    c.restore()
def girl(c,x,y,s,t,b=1,**k):
    if b: body(c,x,y+440*s,s*.95,(.17,.36,.38),'jacket',300)
    face(c,'girl',x,y,s,t=t,**k)
def close(c,t,m='day'):
    c.save(); c.translate(0,60); garden(c,t,m,820); c.restore()
def crumbs(c,x,y,q,n=10,w=170,seed=5):
    r=np.random.RandomState(seed)
    for i in range(n):
        v=r.uniform(260,620); X=x+r.uniform(-1,1)*w*(1+q); Y=y-v*q+900*q*q; z=r.uniform(9,22)
        if Y<y+60: shape(c,[(X-z,Y),(X-z*.3,Y-z*.8),(X+z*.8,Y-z*.5),(X+z,Y+z*.4),(X,Y+z*.7)],DT,5,n=3)
def s_finger(c,t,u,d):
    cam(c,1.02+.12*ease(u),540,930,t); close(c,t); g=.62+.38*ease(u/.45); w=math.sin(t*7)*.10
    ell(c,640,1370,330,60,(.05,.04,.06),.45); finger(c,540,1300,1.25,(.05+w*.4,w-.10,.12+w*1.8),grow=g); mound(c,540,1330,260,1.1,1,1,t); crumbs(c,540,1300,(t%.8)) if u<.5 else 0
def s_touch(c,t,u,d):
    k=ease(u/.22); h=ease((u-.50)/.10); cam(c,1.02+.22*ease((u-.45)/.3),560,860,t,3+8*(.5<u<.62)); close(c,t); pr=.5*math.sin(pi*cl((u-.2)/.12))
    X=lerp(1200,650,k)-20*pr+10*h
    b=(.02-.10*pr,.03-.05*pr,-.02-.06*pr) if h<=0 else (lerp(.02,.16,h),lerp(.03,.50,h),lerp(-.02,1.15,h))
    ell(c,560,1370,330,60,(.05,.04,.06),.45)
    point(c,X,760+225*h,1.0,-.10+.10*h); finger(c,480,1300,1.25,b); mound(c,480,1330,260,1.1,1,1,t)
    if h>0:
        for i in range(8): a=i/8*2*pi+.2; R=250+60*h; brush(c,[(690+math.cos(a)*R,770+math.sin(a)*R),(690+math.cos(a)*(R+130),770+math.sin(a)*(R+130))],20,(1,.92,.6),.9*(1-cl((u-.72)/.15)))
def s_hand(c,t,u,d):
    cam(c,1.0+.16*ease(u),540,900,t,3); close(c,t); g=ease(u/.30); op=ease((u-.25)/.35); ell(c,660,1370,380,64,(.05,.04,.06),.45)
    bighand(c,540,lerp(1250,850,g),2.75,t,gy=1360,spread=lerp(.03,.27,op),curl=lerp(.9,.10*math.sin(t*4),op),fl=lerp(.7,1.15,op),wave=.05*math.sin(t*5)); mound(c,540,1330,300,1.2,2,1,t)
    if u<.45: crumbs(c,540,1290,u*d*.9,14,240)
def s_ripe(c,t,u,d):
    if u<.38:
        cam(c,1.0+.08*u,540,900,t); close(c,t); granny(c,800,470,.92,t)
        bighand(c,300,1010,1.9,t,gy=1360,spread=.25,curl=.14*math.sin(t*6),wave=.10*math.sin(t*4)); mound(c,300,1340,230,1,2,1,t); drops(c,330,650,t,18,110,560); limb(c,[(960,1030),(860,960),(720,800)],150,96,CARD,10); can(c,600,740,.9,-.42); hand(c,712,770,1.05,-1.1,skin=GS)
    else:
        v=(u-.38)/.62; cam(c,1.0+.22*ease(v),540,860,t); sky(c,'dusk',900); house(c,120,860,.9,'dusk',1); fence(c,1000,'dusk'); dirt(c,1000); granny(c,540,860,1.28,t,smile=ease((v-.5)/.2),rot=.10*ease((v-.45)/.2),dark=.35*ease((v-.5)/.3))
        s=ease(v/.12)*(1-ease((v-.52)/.1)); hand(c,lerp(1200,860,s),lerp(1500,1200,s),1.5,-.35+.12*math.sin(t*12)*(v<.45),skin=GS,mir=-1)
def rowsof(c,t,wv,n=5,seed=3):
    r=np.random.RandomState(seed); 
    for j,z in enumerate([.17,.24,.33,.46,.64,.90]):
        for i in range(-4,5):
            x=540+(i+(.5 if j%2 else 0))*330*z; y=800+640*z
            if -120<x<1200:
                ph=r.uniform(0,1); a=.10*math.sin(t*1.5+ph*6)*(1-wv)+.42*math.sin(t*8)*wv; bighand(c,x,y-150*z*1.1,z*1.05,t,gy=y+110*z,spread=.2,rot=0,wave=a,mir=1 if r.rand()<.5 else -1,curl=.1*math.sin(t*3+ph*6)); mound(c,x,y+90*z,90*z,z*.7,int(ph*50),0)
def s_rows(c,t,u,d):
    if u<.36:
        cam(c,1.0+.10*u,540,880,t); rect(c,-300,-300,1700,2700,(.08,.15,.19)); hatch(c,-300,-300,1400,2400,24,.9,9,INK,.4,ln=900)
        Q=quad(c,[(110,220),(970,220),(970,1400),(110,1400)],lin(0,220,0,1400,(0,(.45,.30,.15)),(1,(.72,.47,.20))),16)
        with clip(c,Q): girl(c,540,860,1.08,t,look=(-.1,.55*ease((u-.12)/.08)),mouth='flat' if u<.2 else 'worry',brow=.9*ease((u-.16)/.08),eyes=1+.2*ease((u-.16)/.08),pr=lerp(26,17,ease((u-.16)/.08)),blink=blink(t,3,.2))
        for P in([(110,220),(970,220)],[(110,1400),(970,1400)],[(110,220),(110,1400)],[(970,220),(970,1400)]): limb(c,[P[0],((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2),P[1]],48,48,(.62,.62,.52),9)
        hand(c,250,1330,1.2,-.05,skin=SK); nite(c,.30)
    else:
        v=(u-.36)/.64; cam(c,1.0+.14*ease(v),540,900,t,3+6*(v>.55)); garden(c,t,'night',800,0,1); rowsof(c,t,ease((v-.50)/.06)); nite(c,.62)
def plane(c):
    rect(c,-500,-500,2100,3000,lin(0,-200,0,2000,(0,DL),(1,DT))); r=np.random.RandomState(12); hatch(c,-400,-400,1500,2300,34,-.5,6,DD,.5,ln=240)
    for i in range(80):
        x,y=r.uniform(-300,1400),r.uniform(-300,2200)
        if 90<x<990 and 260<y<1330: continue
        w=r.uniform(12,40); shape(c,[(x-w,y),(x-w*.3,y-w*.7),(x+w*.7,y-w*.5),(x+w,y+w*.2),(x,y+w*.5)],mix(DL,DT,r.uniform(0,1)),5,n=3)
LN=[('SHE IS',420),('NOT YOUR',700),('GRANDMA',980)]
def writing(c,p):
    """p 0-3 lines written; returns the pen position"""
    pen=(0,0)
    for i,(s,y) in enumerate(LN):
        k=cl(p-i); c.select_font_face('Kalam'); c.set_font_size(250); w=c.text_extents(s)[4]; z=min(250,250*900/w); c.set_font_size(z); w=c.text_extents(s)[4]; x=540-w/2
        if k>0:
            c.save(); c.rectangle(x-40,y-300,40+w*k+(60 if k>=1 else 0),420); c.clip()
            for o,wd,cc in((7,30,(.72,.50,.31)),(0,26,(.07,.04,.04))): c.move_to(x+o*.6,y+o); c.text_path(s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(wd); c.set_source_rgb(*cc); c.stroke_preserve(); c.fill()
            c.restore()
        if p>=i: pen=(x+w*k,y-z*.28+z*.24*math.sin(k*w/28))
    return pen
def penhand(c,x,y,t): point(c,x,y,.95,.95+.04*math.sin(t*9),0,SK)
def s_write(c,t,u,d):
    if u<.32:
        cam(c,1.0+.10*u,540,880,t); garden(c,t,'night',800,1,1); v=u/.32
        for i,(x,z) in enumerate([(60,.9),(1010,1.0),(180,.55),(900,.6)]): bighand(c,x,1060+250*z-60,z*1.3,t,gy=1130+320*z,wave=(.32 if x<540 else -.32)+.06*math.sin(t*4+i),spread=.18); mound(c,x,1130+250*z+60*z,110*z,z,i,0)
        girl(c,540,lerp(860,900,v),.86,t,look=(.7*math.sin(t*3),.5),brow=.9,mouth='worry',eyes=1.15,pr=17); nite(c,.6)
    else:
        v=(u-.32)/.68; cam(c,1.32-.18*ease(v),500,560,t,4); plane(c); pen=writing(c,.05+1.55*v); penhand(c,*pen,t); nite(c,.45)
def s_word(c,t,u,d):
    p=1.6+1.4*cl(u/.50); cam(c,1.14-.14*ease(u/.4)+.10*ease((u-.65)/.35),lerp(500,540,ease(u/.4)),lerp(560,800,ease(u/.4)),t,4); plane(c); pen=writing(c,p); q=ease((u-.55)/.1); penhand(c,pen[0]+q*500,pen[1]+q*900,t)
    # a hat's shadow slides over the words
    k=ease((u-.62)/.35); y=lerp(-900,560,k); c.push_group(); ell(c,540,y,560,130,INK); ell(c,540,y-90,270,250,INK); ell(c,540,y+60,240,300,INK); c.rectangle(170,y-1700,0,0); shape(c,[(200,y+300),(880,y+300),(1100,y+1900),(-20,y+1900)],INK,0) if 0 else None; g=c.pop_group(); c.set_source_rgba(.01,.03,.06,.66); c.mask(g); nite(c,.45)
def s_drip(c,t,u,d):
    cam(c,1.04+.10*ease(u),540,880,t,4); garden(c,t,'night',900,0,1); z=lerp(.62,.80,ease(u))
    granny(c,800,560,z,t,sil=.90); can(c,920,1130,.72,-.35); 
    for k in range(3): q=(t*.9+k*.34)%1; Y=1130+q*q*420; shape(c,[(705,Y-40),(722,Y+4),(705,Y+24),(688,Y+4)],(.66,.86,.92),6)
    for k in(-1,1): ell(c,800+k*92*z,560+20*z,60*z,60*z,rad(800+k*92*z,560+20*z,60*z,(0,(.85,1,.9,.8)),(1,(.6,.9,.9,0))))
    nite(c,.6); girl(c,330,1000,.98,t,look=(lerp(-.2,.95,ease((u-.38)/.12)),-.25*ease((u-.38)/.12)),pr=14,eyes=1.25,brow=1.2,mouth='worry',lit=1); full(c,(.55,.70,.76),MUL,.6)
def slipper(c,x,y,s,mir):
    c.save(); c.translate(x,y); c.scale(s*mir,s); Q=shape(c,[(-120,-60),(-60,-120),(70,-124),(150,-70),(230,0),(250,60),(200,92),(-110,92),(-140,30)],(.78,.42,.46),11)
    with clip(c,Q): poly(c,[(-160,40),(260,30),(260,120),(-160,120)],SKD,.6); [brush(c,[(-100+i*42,-90+abs(i-3)*8),(-84+i*46,-10),(-104+i*50,60)],6,INK,.35) for i in range(8)]
    ell(c,130,-60,56,48,INK); ell(c,128,-62,46,38,(.94,.88,.78)); ell(c,0,-104,92,30,INK); c.restore()
def s_roots(c,t,u,d):
    k=ease((u-.36)/.40); cam(c,1.0+.14*ease(u),540,lerp(820,960,ease(u/.3)),t,3+5*(.4<u<.8)); garden(c,t,'night',560,0,1)
    for m in(-1,1):
        x=540+m*215
        # legs that are roots
        for i in range(4): root(c,[(x+(i-1.5)*26,150),(x+(1.5-i)*34,520),(x+(i-1.5)*30,900),(x+(i-1.5)*34,1130)],62)
    Q=shape(c,[(120,-300),(960,-300),(1010,440),(860,500),(700,455),(540,505),(380,455),(220,500),(70,440)],CARD,12)
    with clip(c,Q): [brush(c,[(140+i*100,-300),(130+i*102,100),(110+i*106,500)],14,INK,.5) for i in range(9)]
    for m in(-1,1):
        x=540+m*215; slipper(c,x,1170,1.25,m)
        for i in range(6):
            a=(i-2.5)/2.5; L=k*(1+.15*math.sin(i*4)); 
            if L>.03: x0=x+m*60+a*150; root(c,[(x0,1215),(x0+a*80*L+20*math.sin(t*4+i),1215+70*L),(x0+a*210*L,1235+190*L+20*math.sin(t*3+i)),(x0+a*330*L+30*math.sin(t*3+i*2),1240+330*L)],54*min(1,.4+L*.6))
    nite(c,.55)
def s_hat(c,t,u,d):
    if u<.40:
        v=u/.40; cam(c,1.05+.10*v,540,860,t,5); garden(c,t,'night',900,0,1); l=ease((v-.25)/.7)
        granny(c,540,860,1.15,t,sil=.90,hatd=-250*l,spr=l)
        for k in(-1,1): ell(c,540+k*106,883,70,70,rad(540+k*106,883,70,(0,(.85,1,.9,.6)),(1,(.6,.9,.9,0))))
        for k in(-1,1): roothand(c,540+k*430,900-285*l,.62,-k*.25,k,t)
        nite(c,.6)
    else:
        v=(u-.40)/.60; j=(1-ease(v/.4))*16+4; cam(c,1.0+.26*ease(v),540,800,t,j); sky(c,'night',1000); hatch(c,-300,-300,1400,2000,26,.9,9,INK,.5,ln=900); dirt(c,1150); full(c,(.40,.58,.68),MUL,.6)
        monster(c,540,760+(1-ease(v/.10))*240,1.06,t,op=.15+.85*ease((v-.12)/.25),ey=cl(.25+v/.42)); g=ease((v-.35)/.35)
        for k in(-1,1): roothand(c,540+k*lerp(760,450,g),1270-50*g,1.0,-k*.20,k,t)
        speed(c,540,800,900,34,int(t*8)); full(c,rad(540,760,900,(0,(.30,.24,.10,.35)),(1,(0,0,0,0))),SCR)
def s_new(c,t,u,d):
    k=ease((u-.12)/.72); cam(c,1.0+1.1*k,lerp(540,400,k),lerp(860,1110,k),t); garden(c,t,'day',800,1,1); granny(c,780,520,.62,t); limb(c,[(880,900),(800,850),(700,790)],100,64,CARD,8); can(c,610,760,.6,-.42); hand(c,684,780,.7,-1.1,skin=GS); drops(c,420,700,t,16,70,480)
    finger(c,400,1210,.42,(.03*math.sin(t*3),.05,.08*math.sin(t*5)),band=1,grow=.10+.12*ease(u)); mound(c,400,1222,92,.45,1,1,t)
def s_mine(c,t,u,d):
    # same framing as the first shot, so the video loops
    cam(c,1.02+.12*ease(u),540,930,t); close(c,t); g=.32+.68*ease(u/.32); w=math.sin(t*9)*.10; h=ease((u-.42)/.12)*(.5+.5*math.sin(max(0,u-.42)*d*7))
    ell(c,640,1370,330,60,(.05,.04,.06),.45); finger(c,540,1300,1.25,(.05+w*.4,w-.10+.25*h,.12+w+.75*h),band=1,grow=g); mound(c,540,1330,260,1.1,1,1,t); crumbs(c,540,1300,u*d) if u<.35 else 0
LOOP=1
F=dict(finger=s_finger,touch=s_touch,hand=s_hand,ripe=s_ripe,rows=s_rows,write=s_write,word=s_word,drip=s_drip,roots=s_roots,hat=s_hat,new=s_new,mine=s_mine)
