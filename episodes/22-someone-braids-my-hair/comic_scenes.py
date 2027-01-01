from common import *
RED=(.64,.25,.10); RDK=(.30,.08,.07); RHI=(.96,.55,.26); BLO=(.90,.74,.36); GRY=(.70,.72,.74); BLK=(.13,.11,.17); BRN=(.34,.20,.15)
GSK=(.88,.66,.52); GOWN=(.86,.76,.44); GNDK=(.42,.28,.22); WAL=(.36,.28,.46); WLD=(.17,.12,.26); BLANK=(.20,.42,.46); PIL=(.84,.82,.90)
MSK=(.78,.79,.80); MSD=(.33,.31,.44); NAIL=(.20,.15,.22)
def glow(c,x,y,r,col=(.75,.72,1),a=.5): ell(c,x,y,r,r,rad(x,y,r,(0,(*col,a)),(1,(*col,0))))
def dim(c,col=(.50,.50,.78),a=.5): full(c,col,MUL,a)
def nrm(Q):
    d=np.gradient(Q,axis=0); d=d/(np.hypot(d[:,0],d[:,1])+1e-6)[:,None]; return d,np.stack([-d[:,1],d[:,0]],1)
def braid(c,P,w0,w1=None,col=RED,tail=1,ink=7,tie=None,seed=0):
    """a plait along P; col is a colour or a function of the lobe number"""
    w1=w0 if w1 is None else w1; Q=spl(P,False,12); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]); L=s[-1]; x=0; X=[]
    while x<L: X.append(x); x+=max(6,lerp(w0,w1,x/L)*.40)
    if len(X)<2: return
    X=np.array(X); C_=np.stack([np.interp(X,s,Q[:,0]),np.interp(X,s,Q[:,1])],1); d,m=nrm(C_); f=col if callable(col) else (lambda i:col)
    if max(w0,w1)<2*min(w0,w1): limb(c,[tuple(p) for p in C_[::max(1,len(C_)//24)]]+[tuple(C_[-1])],w0*.6,w1*.6,mix(f(0),INK,.6),4)
    for i in range(len(X)):
        w=lerp(w0,w1,X[i]/L); k=1 if i%2 else -1; q,D,M=C_[i],d[i],m[i]*k; cc=f(i); g=lambda a,b:tuple(q+M*w*a+D*w*b)
        shape(c,[g(.30,-.44),g(.52,-.20),g(.47,.10),g(.16,.44),g(-.20,.62),g(-.16,.32),g(.02,-.06)],cc,ink,n=4,wb=1)
        brush(c,[g(.40,-.24),g(.30,.05),g(.02,.36)],w*.10,mix(cc,(1,.95,.8),.45),.8,n=4); brush(c,[g(.22,-.26),g(.12,.02),g(-.08,.34)],w*.05,INK,.55,n=4)
    if tail:
        q,D,M=C_[-1],d[-1],m[-1]; w=w1; cc=f(len(X))
        for j in(-2,-1,1,2,0): brush(c,[tuple(q),tuple(q+D*w*.5+M*w*.16*j),tuple(q+D*w*1.25+M*w*.15*j)],w*.34,INK,1,t0=.7,t1=0); brush(c,[tuple(q),tuple(q+D*w*.5+M*w*.16*j),tuple(q+D*w*1.18+M*w*.15*j)],w*.22,cc,1,t0=.7,t1=0)
        if tie: brush(c,[tuple(q-M*w*.34),tuple(q+D*w*.05),tuple(q+M*w*.34)],w*.24,INK,t0=.9,t1=.9); brush(c,[tuple(q-M*w*.30),tuple(q+D*w*.05),tuple(q+M*w*.30)],w*.14,tie,t0=.9,t1=.9)
def finger(c,P,w):
    limb(c,P,w,w*.62,MSK,7); Q=spl(P,False,8); n=len(Q); d,m=nrm(Q)
    brush(c,[tuple(p) for p in (Q+m*w*.22)[::4]],w*.34,MSD,.75,n=4); brush(c,[tuple(p) for p in (Q-m*w*.2)[::4]],w*.13,(1,1,1),.7,n=4)
    for f in(.36,.68):
        i=int(n*f)
        for k in(-1,1): q=Q[i]+d[i]*k*w*.12; brush(c,[tuple(q-m[i]*w*.32),tuple(q+d[i]*w*.06),tuple(q+m[i]*w*.32)],w*.09,INK,.7,n=4)
    a=math.atan2(d[-1][1],d[-1][0])+pi/2; s=w/60; c.save(); c.translate(*Q[-1]); c.rotate(a); shape(c,[(-16*s,14*s),(-17*s,-14*s),(0,-52*s),(17*s,-14*s),(16*s,14*s)],NAIL,5,n=5); c.restore()
def phand(c,x,y,s,rot=0,mir=1,t=0,curl=.3,spread=1.,wig=.10):
    """her hand: four very long fingers to -y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s)
    def one(P,w,a,L,i):
        a1=a*spread+wig*math.sin(t*5+i*1.3); a2=a1+curl*.8; a3=a2+curl; p=P
        R=[(p[0]*.7,p[1]+50),p]
        for A,l in((a1,.40),(a2,.34),(a3,.28)): p=(p[0]+math.sin(A)*L*l,p[1]-math.cos(A)*L*l); R.append(p)
        finger(c,R,w)
    one((-46,30),40,-1.0,170,7)
    for i,(bx,by,a,L) in enumerate([(-44,-40,-.34,265),(-15,-54,-.10,310),(16,-52,.12,300),(44,-36,.34,245)]): one((bx,by),40,a,L,i)
    Q=shape(c,[(-58,-44),(0,-62),(58,-42),(54,30),(36,110),(-36,110),(-58,30)],MSK,8)
    with clip(c,Q): poly(c,[(10,-70),(90,-70),(90,130),(0,130)],MSD,.55)
    for k in(-28,0,28): brush(c,[(k,-36),(k*.7,20),(k*.5,76)],5,INK,.45)
    c.restore()
def reach(c,x0,y0,x1,y1,s=1,t=0,bend=.15,mir=1,curl=.3,w=1.,spread=1.,wig=.1):
    """arm from off screen to a hand at x1,y1"""
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); mx,my=(x0+x1)/2-dy*bend,(y0+y1)/2+dx*bend; vx,vy=x1-mx,y1-my; l=math.hypot(vx,vy); vx/=l; vy/=l
    P=[(x0,y0),(mx,my),(x1-vx*90*s,y1-vy*90*s)]; limb(c,P,96*s*w,62*s*w,MSK,9); Q=spl(P,False,8); d,m=nrm(Q); brush(c,[tuple(p) for p in (Q+m*26*s)[::4]],40*s,MSD,.7,n=4); brush(c,[tuple(p) for p in (Q-m*24*s)[::4]],12*s,(1,1,1),.6,n=4)
    ell(c,mx,my,26*s,22*s,MSD,.5); phand(c,x1,y1,s,math.atan2(vx,-vy),mir,t,curl,spread,wig)
# ---------- people
def hairback(c,col):
    shape(c,[(-238,60),(-266,-120),(-218,-300),(-100,-384),(0,-396),(100,-384),(218,-300),(266,-120),(238,60),(170,140),(-170,140)],mix(col,INK,.35),11)
def hairtop(c,col):
    """hair pulled up and back into the plait"""
    Q=shape(c,[(-232,40),(-264,-120),(-216,-298),(-100,-382),(0,-394),(100,-382),(216,-298),(264,-120),(232,40),(214,-60),(176,-150),(96,-206),(0,-190),(-96,-206),(-176,-150),(-214,-60)],col,9)
    with clip(c,Q):
        poly(c,[(60,-420),(120,-240),(190,-130),(220,60),(400,60),(400,-420)],mix(col,INK,.6),.6)
        for k in range(-7,8): brush(c,[(k*34,-40-(7-abs(k))*24),(k*26,-260),(k*9,-400)],9,INK if k%2 else mix(col,(1,.9,.6),.5),.75)
def lface(c,**k):
    face(c,'lass',0,0,1,**k)
    if k.get('blink',0)>.97:
        for m in(-1,1):
            x=m*100; Q=shape(c,[(x-82,18),(x-50,-38),(x,-54),(x+50,-38),(x+82,18),(x+56,74),(x,92),(x-56,74)],(.72,.50,.44) if m<0 else (.58,.38,.38),0); ell(c,x-14,-8,40,18,(1,.85,.75),.20)
            brush(c,[(x-76,22),(x-40,52),(x,62),(x+40,52),(x+76,22)],15)
            for q,(a,b) in enumerate(((-56,42),(-22,58),(18,60),(54,42))): brush(c,[(x+a,b),(x+a*1.12,b+15),(x+a*1.3,b+26)],9,t0=1)
            brush(c,[(x-64,-24),(x,-50),(x+64,-24)],5,INK,.5)
def head(c,x,y,s,rot=0,col=RED,**k):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); hairback(c,col); lface(c,**k); hairtop(c,col); c.restore()
def girl(c,x,y,s,rot=0,**k):
    c.save(); c.translate(x,y); c.rotate(rot); body(c,0,365*s,s*.95,GOWN,'robe',270); c.restore(); head(c,x,y,s,rot,**k)
def sleeve(c,P,hx,hy,hs,hr,mir=1,w0=120,w1=96,spread=.22,fl=1.,curl=0):
    limb(c,[P[-1],((P[-1][0]+hx)/2,(P[-1][1]+hy)/2),(hx,hy)],w1*.62,w1*.55,GSK,8); hand(c,hx,hy,hs,hr,skin=GSK,mir=mir,spread=spread,fl=fl,curl=curl)
    limb(c,P,w0,w1,GOWN,9); brush(c,[(p[0]+w0*.2,p[1]+w0*.12) for p in P],w0*.4,GNDK,.55); brush(c,[(p[0]-w0*.24,p[1]-w0*.1) for p in P],w0*.10,(1,.97,.8),.8)
def fist(c,x,y,s,rot,mir=1):
    """her small hand closed round the plait (plait runs along local x)"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s); shape(c,[(-74,-50),(70,-54),(84,20),(60,84),(-60,84),(-84,20)],GSK,9)
    for i in range(4): limb(c,[(-54+i*36,-58),(-58+i*37,0),(-52+i*35,42)],38,33,GSK,7)
    limb(c,[(-84,44),(-30,74),(34,64)],38,32,GSK,7); c.restore()
# ---------- places
def wallp(c,a=0.,day=0):
    w=mix(WAL,(.62,.52,.56),day); rect(c,-900,-900,2900,3800,w)
    for i in range(-5,14): rect(c,i*140,-900,64,3800,mix(w,INK,.16),.8)
    for j in range(-4,16):
        for i in range(-5,14): x,y=i*140+102,j*170+(i%2)*85; [brush(c,[(x+k*4,y+26),(x+k*16,y),(x+k*6,y-22)],10,mix(w,(1,.85,.7),.35),.7,n=4) for k in(-1,1)]
    full(c,(.08,.06,.18),None,a)
def sheets(c,t,pillow=1):
    rect(c,-700,-700,2500,3500,(.40,.37,.54))
    for i in range(9): brush(c,[(-300+i*210,-500),(-240+i*190,500),(-330+i*215,1400)],30,(.27,.24,.42),.55)
    if pillow:
        Q=shape(c,[(10,420),(180,350),(540,372),(900,350),(1070,420),(1110,800),(1060,1230),(880,1300),(540,1275),(200,1300),(20,1230),(-30,800)],PIL,13)
        with clip(c,Q):
            poly(c,[(760,300),(820,760),(740,1320),(1300,1320),(1300,300)],(.45,.42,.62),.55); hatch(c,820,420,1120,1260,24,-.8,6,INK,.4,ln=120)
            for a,b in(((60,440),(260,560)),((1020,440),(830,560)),((60,1230),(240,1120)),((1020,1230),(850,1120))): brush(c,[a,((a[0]+b[0])/2,(a[1]+b[1])/2-16),b],12,INK,.7)
def blanket(c,y,t):
    y+=6*math.sin(t*2); Q=shape(c,[(-300,y+40),(60,y-20),(300,y+24),(540,y-16),(800,y+22),(1040,y-22),(1400,y+30),(1400,2700),(-300,2700)],BLANK,13)
    with clip(c,Q):
        for i in range(-2,9):
            for j in range(5):
                if (i+j)%2: quad(c,[(i*190-60,y+120+j*190),(i*190+130,y+120+j*190),(i*190+130,y+310+j*190),(i*190-60,y+310+j*190)],mix(BLANK,(.80,.45,.30) if (i+2*j)%3 else (.9,.8,.5),.42),5)
        rect(c,-400,y-60,2000,150,mix(BLANK,(1,1,1),.35),.9); brush(c,[(-300,y+100),(540,y+92),(1400,y+104)],10,t0=1,t1=1)
# ---------- shots
def bedtop(c,t,k4,net=0.,wake=0.,fl=0):
    """from above: she sleeps, the plait climbs out of the picture, the hands work on it"""
    sheets(c,t); 
    if net>0:
        for i in range(12): x=-76+i*112; x+=(700 if i>5 else -700)*max(0,1-net)**1.5; braid(c,[(x,-700),(x+40*math.sin(i*2.1),600),(x+50*math.sin(i*1.3),1500),(x,2100)],92,92,[BLK,GRY,BLO,BRN][i%4],0,6)
        full(c,(.08,.05,.18),None,.45*net)
    sw=10*math.sin(t*2.2); braid(c,[(540,700),(540+sw*.4,480),(540-sw,200),(540+sw,-160),(540,-700)],168,190,RED,0,9)
    head(c,540,1010,1.0,.02*math.sin(t*1.6),t=t,mouth='soft',blink=1,brow=-.2)
    blanket(c,1380,t)
    w=math.sin(t*5); 
    if k4>0: reach(c,-260,-300,lerp(-200,250,k4),60-14*w,1.05,t+2,.10,1,.45); reach(c,1340,-340,lerp(1280,830,k4),110+14*w,1.05,t+3,-.10,-1,-.45 if 0 else .45)
    reach(c,-320,900,262+14*w,500-18*w,1.28,t,-.18,1,.34); reach(c,1400,820,815-14*w,420+18*w,1.28,t+1.4,.18,-1,.34)
def s_braid(c,t,u,d):
    cam(c,1.10-.06*ease(u),540,840,t,4); bedtop(c,t,ease((u-.38)/.18)); dim(c,a=.50); glow(c,540,900,900,(.80,.78,1),.22)
def mom(c,x,y,s,t,**k):
    c.save(); c.translate(x,y); body(c,0,375*s,s,(.22,.46,.36),'jacket',310); c.restore()
    c.save(); c.translate(x,y); c.rotate(k.pop('rot',0)); c.scale(s,s); ell(c,0,-440,124,112,INK); ell(c,0,-440,112,100,BRN); [brush(c,[(-80+i*12,-440+i*12),(0,-520+i*22),(80-i*12,-430+i*10)],10,INK if i%2 else (.60,.38,.24),.8) for i in range(5)]
    hairback(c,BRN); lface(c,t=t,**k); hairtop(c,BRN); c.restore()
def s_mom(c,t,u,d):
    cam(c,1.0+.14*ease(u),560,800,t,3); W1=(.72,.62,.38); rect(c,-700,-700,2500,3500,W1)
    for j in range(-3,12):
        for i in range(-3,12): quad(c,[(i*160+6,j*160+6),(i*160+154,j*160+6),(i*160+154,j*160+154),(i*160+6,j*160+154)],mix(W1,(1,1,.8),.12+.06*((i*j)%3)),4)
    quad(c,[(90,150),(430,150),(430,620),(90,620)],(.35,.24,.18),12); quad(c,[(120,180),(400,180),(400,590),(120,590)],(.98,.93,.70),6); rect(c,250,180,20,410,(.35,.24,.18)); rect(c,120,372,280,20,(.35,.24,.18)); glow(c,260,380,700,(1,.95,.7),.45)
    m=abs(math.sin(t*9)) if .05<u<.72 else 0; sh=.09*math.sin(t*6.5)*(.15<u<.8)
    mom(c,650,700,.92,t,rot=sh,mouth='open' if m else 'worry',mo=-.45+.35*m,look=(-.55,.45),pr=20,brow=.9,blink=blink(t,2.2,.3))
    rect(c,-700,1330,2500,1500,(.42,.27,.19)); rect(c,-700,1322,2500,14,INK); shape(c,[(760,1250),(960,1250),(940,1350),(900,1390),(820,1390),(780,1350)],(.90,.88,.82),9); brush(c,[(850,1230),(830,1170),(862,1110)],12,(1,1,1),.5)
    # she sits with her back to us, the plait hangs down
    c.save(); c.translate(270,1180+5*math.sin(t*2)); c.scale(.86,.86); Q=shape(c,[(-90,180),(90,180),(290,270),(350,1100),(-350,1100),(-290,270)],GOWN,11)
    with clip(c,Q): poly(c,[(90,150),(160,500),(120,1200),(500,1200),(500,150)],GNDK,.5); [brush(c,[(k*120,330),(k*100,600),(k*140,1000)],9,INK,.5) for k in(-1,1)]
    Q=shape(c,[(-228,60),(-262,-120),(-214,-300),(-100,-384),(0,-394),(100,-384),(214,-300),(262,-120),(228,60),(120,190),(0,230),(-120,190)],RED,12)
    with clip(c,Q): poly(c,[(90,-420),(150,-100),(60,240),(400,240),(400,-420)],RDK,.6); [brush(c,[(k*40,-380),(k*38,-120),(k*6,200)],11,INK if k%2 else RHI,.7) for k in range(-6,7)]
    c.restore(); braid(c,[(270,1340),(276,1560),(262,1800),(270,2050)],150,140,RED,0,9); dim(c,(.9,.8,.75),.35)
def s_longer(c,t,u,d):
    D=0 if u<.20 else 1 if u<.40 else 2; u0=(0,.20,.40)[D]; k=ease((u-u0)/.10); gro=(.0,.42,1.)[D]; pre=(.0,.0,.42)[D]; q=lerp(pre,gro,k)
    cam(c,1.04+.03*D+.05*ease(u),540,835,t,3+10*(1-k)); wallp(c,0,.75); quad(c,[(640,120),(1010,120),(1010,700),(640,700)],(.40,.28,.26),13); quad(c,[(672,152),(978,152),(978,668),(672,668)],(1,.90,.66),6); rect(c,815,152,20,516,(.40,.28,.26)); rect(c,672,400,306,20,(.40,.28,.26)); glow(c,820,400,900,(1,.9,.66),.4)
    rect(c,-700,1230,2500,1700,(.44,.29,.24)); rect(c,-700,1216,2500,20,INK); [brush(c,[(-600,1300+i*90),(540,1292+i*92),(1700,1302+i*90)],8,INK,.5,t0=1,t1=1) for i in range(7)]
    poly(c,[(280,1390),(540,1350),(860,1390),(820,1450),(540,1470),(300,1450)],INK,.35)
    c.save(); c.translate(540,1400)
    for m in(-1,1): limb(c,[(m*58,-330),(m*60,-170),(m*58,-26)],70,50,GSK,9); ell(c,m*62,-12,50,26,INK); ell(c,m*62,-15,42,19,GSK)
    for m in(-1,1): limb(c,[(m*215,-420),(m*222,-370),(m*218,-330)],46,44,GSK,8); ell(c,m*218,-318,30,34,INK); ell(c,m*218,-320,24,28,GSK); limb(c,[(m*128,-770),(m*205,-620),(m*216,-440)],92,74,GOWN,9)
    Q=shape(c,[(-130,-820),(0,-850),(130,-820),(165,-600),(232,-260),(120,-235),(0,-255),(-120,-235),(-232,-260),(-165,-600)],GOWN,12)
    with clip(c,Q): poly(c,[(60,-900),(90,-500),(70,-200),(300,-200),(300,-900)],GNDK,.45); [brush(c,[(k*.6,-640),(k,-440),(k*1.3,-240)],9,INK,.5) for k in(-120,-60,70,130)]
    Q=shape(c,[(-146,-900),(-168,-1020),(-136,-1136),(-60,-1186),(0,-1192),(60,-1186),(136,-1136),(168,-1020),(146,-900),(70,-815),(0,-795),(-70,-815)],RED,11)
    with clip(c,Q): poly(c,[(60,-1200),(100,-1000),(40,-790),(300,-790),(300,-1200)],RDK,.6); [brush(c,[(j*26,-1180),(j*24,-1010),(j*4,-820)],8,INK if j%2 else RHI,.7) for j in range(-6,7)]
    c.restore()
    full_=[(540,590),(546,760),(536,960),(544,1150),(540,1330),(450,1450),(250,1440),(170,1350),(330,1290),(560,1400),(820,1450),(960,1370),(880,1290),(1010,1230),(1150,1290),(1300,1340)]
    S_=spl(full_,False,10); n=int(len(S_)*lerp(.24,1,q)); braid(c,[tuple(p) for p in S_[:max(n,12):5]],112,92,RED,1,8,(.30,.62,.62))
    txt(c,('MONDAY','TUESDAY','FRIDAY')[D],540,128,104*(1.25-.25*k),(1,.84,.34),edge=32,rot=-.03)
def s_colors(c,t,u,d):
    cam(c,1.05+.12*ease(u),lerp(500,560,u),880,t,4); rect(c,-700,-700,2500,3500,lin(0,0,1080,1900,(0,(.50,.38,.52)),(1,(.18,.13,.28)))); hatch(c,-300,-300,1400,2200,44,-.8,9,INK,.16,ln=500)
    a=ease((u-.02)/.24); b=ease((u-.44)/.24)
    def col(i):
        if i>11-3.2*0 and i%3==1 and i<(12+16*b): 
            return GRY if i>=17-2 else (BLO if i<8+16*a else RED)
        return BLO if i%3!=1 and 3<i<3+9*a*1.2 else (GRY if b>0 and i>=13 and i<13+10*b else RED)
    def col(i): # red at the top, then blonde, then gray
        if i<3: return RED
        if i<8: return BLO if (i-3)<5*a*1.05 and i not in(4,) else RED
        if i<9: return RED
        return GRY if (i-9)<8*b*1.05 and i not in(11,) else RED
    sw=12*math.sin(t*1.5); P=[(330,-260),(410,250),(520+sw,760),(640+sw,1260),(760,1900)]
    sleeve(c,[(-300,1750),(-60,1500),(130,1330)],330,1130,1.75,1.05,1,230,190,.16); braid(c,P,430,430,col,0,15)
    for i in range(3): limb(c,[(330+i*26,1180+i*70),(470+i*26,1120+i*74),(590+i*24,1160+i*72)],62,52,GSK,9)
    # a stranger's bow and name tag, plaited in
    k=ease((u-.30)/.10)
    if k>0:
        c.save(); c.translate(425+sw*.5,520); c.rotate(.2); c.scale(k,k); [shape(c,[(0,0),(m*70,-74),(m*150,-66),(m*140,10),(m*156,74),(m*66,54)],(.80,.24,.34),10) for m in(-1,1)]; [brush(c,[(m*20,0),(m*80,-20),(m*120,-24)],9,INK,.6) for m in(-1,1)]; ell(c,0,0,34,34,INK); ell(c,0,0,25,25,(.92,.36,.42)); c.restore()
    k=ease((u-.72)/.08)
    if k>0:
        c.save(); c.translate(660+sw,985); c.rotate(-.10+.05*math.sin(t*2)); c.scale(1.25*k,1.25*k); quad(c,[(-170,-70),(170,-70),(170,90),(-170,90)],(.93,.88,.72),11); txt(c,'LUCY',0,-14,74,(.20,.16,.22)); txt(c,'1962',0,54,54,(.62,.20,.20)); ell(c,0,-62,13,13,INK); c.restore()
    dim(c,(.8,.72,.9),.35)
def s_awake(c,t,u,d):
    op=ease((u-.60)/.08); cam(c,1.25+.22*ease(u),540,900,t,4); sheets(c,t); braid(c,[(540,640),(545,380),(535,0),(540,-300)],180,190,RED,0,9)
    c.save(); c.translate(540,960); c.scale(1.12,1.12); hairback(c,RED); lface(c,t=t,mouth='flat' if op<.5 else 'worry',look=(.0,-.75),pr=16,brow=-.2+1.1*op,blink=1-op*(.45+.35*ease((u-.75)/.1)),eyes=1.05); hairtop(c,RED); c.restore(); blanket(c,1420,t)
    k=ease((u-.12)/.34); w=6*math.sin(t*4); reach(c,-420,-200,lerp(-150,230,k),lerp(260,520,k)+w,1.15,t,-.2,1,.30); reach(c,1500,-240,lerp(1240,860,k),lerp(240,500,k)-w,1.15,t+1,.2,-1,.30); dim(c,(.42,.44,.78),.68); glow(c,540,940,620,(.8,.8,1),.22*op+.08)
def s_count(c,t,u,d):
    N=0 if u<.41 else 1 if u<.556 else 2 if u<.74 else 3; u0=(0,.41,.556,.74)[N]; hit=ease((u-u0)/.06) if N else 1
    cam(c,1.02+.05*N+.05*ease(u),540,930,t,4+14*(1-hit)); sheets(c,t); braid(c,[(540,640),(545,380),(535,0),(540,-300)],180,190,RED,0,9)
    c.save(); c.translate(540,960); hairback(c,RED); e=.9+.1*N; lface(c,t=t,mouth='worry',look=(.75*math.sin(t*6),-.45),pr=18-2*N,brow=.9+.1*N,blink=0,eyes=1.0+.07*N); hairtop(c,RED); c.restore(); blanket(c,1400,t)
    A=[(-420,-200,215,470,1.05,-.2,1,1),(1500,-240,870,450,1.05,.2,-1,1),(-420,700,50,850,1.0,-.2,1,2),(1500,640,1030,830,1.0,.2,-1,2),(-420,1500,95,1300,1.0,.2,-1,3),(1500,1560,985,1290,1.0,-.2,1,3),(150,-600,385,330,.95,.1,1,3),(960,-600,705,320,.95,-.1,-1,3)]
    for i,(x0,y0,x1,y1,s,b,m,g) in enumerate(A):
        if g<=max(N,1):
            k=1 if g==1 else ease((u-(0,.41,.556,.74)[g]+.02)/.07); w=8*math.sin(t*5+i); reach(c,x0,y0,lerp(x0,x1,k),lerp(y0,y1,k)+w,s,t+i,b,m,.28)
    dim(c,(.45,.46,.78),.58); glow(c,540,940,620,(.8,.8,1),.20)
    if N: txt(c,('','10','20','30')[N],540,300,290*(1.3-.3*hit),(1,.84,.32),edge=44,rot=(-.06,.0,.05)[N-1])
def s_pull(c,t,u,d):
    g=ease((u-.02)/.16); p=ease((u-.36)/.07)*(1-ease((u-.60)/.05)); y=ease((u-.60)/.06); hit=.60<u<.78; cam(c,1.0+.10*ease(u)+.05*y,540,900+60*y,t,4+17*hit); wallp(c,.45)
    dx,dy=120*y-60*p,150*y-60*p; r=.16*y-.10*p
    jig=10*math.sin(t*26)*p; X,Y=640+dx*.9-50*p,880+dy*.55-60*p
    braid(c,[(400+dx,270+dy),(560+dx,150+dy),(740+dx,300+dy),(750+dx,600+dy*.8),(X,Y)],104,104,RED,0,8)
    girl(c,390+dx,560+dy,.84,r,t=t,mouth='worry' if y<.5 else 'open',mo=.45,look=(.55,.75),pr=18-6*y,brow=-.5 if y<.3 else 1.1,eyes=1.05+.12*y)
    quad(c,[(-700,1130),(1800,1130),(1800,1260),(-700,1260)],PIL,12); rect(c,-700,1330,2500,1700,(.05,.04,.09)); quad(c,[(-700,1240),(1800,1240),(1800,1345),(-700,1345)],(.36,.23,.20),12); brush(c,[(-600,1266),(540,1262),(1700,1266)],10,(.66,.46,.34),.8)
    for x in(-20,1060): quad(c,[(x-40,1335),(x+40,1335),(x+30,1900),(x-30,1900)],(.30,.19,.17),11)
    c.save(); c.translate(0,0); brush(c,[(60,1150),(300,1120),(620,1146)],14,INK,.5); c.restore()
    braid(c,[(X,Y),(X+90-30*max(p,y),1030+jig),(780-30*y,1260),(760+20*math.sin(t*3)*(1-y),1700),(700,2200)],104,120,RED,0,8)
    sleeve(c,[(300+dx,1010+dy*.5),(420+dx,1070+dy*.3),(X-110,Y+110)],X-20,Y+20,.5,.6,1,118,96); fist(c,X-4,Y+4,.92,.25); sleeve(c,[(520+dx,940+dy*.5),(600+dx,1060+dy*.3),(X+30,Y+190)],X+60,Y+110,.5,.3,1,112,92); fist(c,X+44,Y+92,.92,.35)
    quad(c,[(-700,2000),(1800,2000),(1800,2700),(-700,2700)],(.03,.02,.06),0)
    if hit: speed(c,700,1000,640,44,int(t*11))
    if u>.66: # two small lights under the bed
        for m in(-1,1): ell(c,330+m*56,1640,17*ease((u-.66)/.05),15,(1,.95,.72)); glow(c,330+m*56,1640,80,(1,.9,.6),.5)
    dim(c,(.50,.50,.80),.48)
def s_under(c,t,u,d):
    if u<.44:
        k=ease(u/.25); cam(c,1.02+.12*ease(u/.44),540,760,t,4); rect(c,-700,-700,2500,3500,(.05,.04,.09)); rect(c,-700,1220,2500,1600,(.20,.13,.15)); [brush(c,[(-600,1290+i*90),(540,1280+i*96),(1700,1290+i*90)],8,INK,.6,t0=1,t1=1) for i in range(7)]
        glow(c,540,700,900,(1,.88,.58),.40)
        head(c,540,lerp(20,700,k),.98,pi+.05*math.sin(t*2),t=t,mouth='worry',look=(.2*math.sin(t*3),-.55),pr=15,brow=1.,eyes=1.12,lit=1)
        braid(c,[(540,lerp(300,1060,k)),(560,1250),(440,1390),(200,1420),(-200,1480)],150,190,RED,0,9)
        quad(c,[(-700,-900),(1800,-900),(1800,150),(-700,150)],(.36,.23,.20),13); [brush(c,[(-600,60-i*60),(540,54-i*60),(1700,60-i*60)],9,INK,.6,t0=1,t1=1) for i in range(4)]
        sleeve(c,[(1000,-200),(1010,60),(960,240)],930,420,1.0,pi,1,124,98,.2); dim(c,(.62,.56,.80),.45)
    else:
        v=(u-.44)/.56; cam(c,1.0+.55*ease(v),540,800,t,6); rect(c,-700,-700,2500,3500,INK); R=np.random.RandomState(4)
        for i in range(9): # rings of hair
            f=.80**i; g=f*(1+.0*v); shape(c,[(540+1150*g*math.cos(a)*(1+.05*math.sin(a*5+i)),800+1350*g*math.sin(a)*(1+.05*math.sin(a*4+i*2))) for a in np.linspace(0,2*pi,15)[:-1]],mix((.34,.17,.26),(.03,.02,.05),i/8),12*f+3,n=5)
            for j in range(18): a=j/18*2*pi+i*.3; r0,r1=1.0*g,.80*g; brush(c,[(540+1150*r0*math.cos(a),800+1350*r0*math.sin(a)),(540+1150*(r0+r1)/2*math.cos(a+.10),800+1350*(r0+r1)/2*math.sin(a+.10)),(540+1150*r1*math.cos(a+.05),800+1350*r1*math.sin(a+.05))],26*f,INK if j%3 else (.55,.30,.34),.7,n=4)
        for i,(a,cc) in enumerate([(.35,BLO),(1.15,GRY),(2.55,BRN),(3.6,BLK),(4.35,GRY),(5.5,BLO)]):
            P=[(540+r*math.cos(a+q),800+1.15*r*math.sin(a+q)) for r,q in((1500,.0),(900,.10),(460,-.04),(170,.06),(40,0))]; braid(c,P,300,14,mix(cc,(.10,.06,.14),.10),0,7)
        braid(c,[(560,2500),(500,1800),(600,1350),(520,1000),(540,820)],330,16,RED,0,9); ell(c,540,800,70,80,rad(540,800,80,(0,(0,0,0,1)),(.6,(0,0,0,.9)),(1,(0,0,0,0))))
        L=rad(540,800,1000,(0,(.01,.01,.03,.55)),(.28,(0,0,0,0)),(.62,(0,0,0,.15)),(1,(.01,.01,.03,.92))); full(c,(1,.90,.70),MUL,.35); ell(c,540,800,1700,1700,L)
def cot(c,x,y,s,col,q,t,wake=0.,seed=0):
    """a small bed from above: pillow, sleeper, quilt"""
    c.save(); c.translate(x,y); c.scale(s,s); quad(c,[(-400,-520),(400,-520),(400,1250),(-400,1250)],(.34,.22,.22),14); quad(c,[(-360,-480),(360,-480),(360,1210),(-360,1210)],(.50,.46,.66),8)
    shape(c,[(-330,-380),(-180,-440),(0,-425),(180,-440),(330,-380),(350,0),(320,300),(0,330),(-320,300),(-350,0)],PIL,12)
    hairback(c,col); lface(c,t=t+seed,mouth='soft' if wake<.5 else 'flat',blink=1-wake,pr=12,look=(0,.1),brow=-.2+.5*wake,eyes=1+.12*wake); hairtop(c,col)
    Q=shape(c,[(-385,330),(-180,286+8*math.sin(t*2+seed)),(0,312),(180,286+8*math.sin(t*2+seed)),(385,330),(395,800),(385,1240),(-385,1240),(-395,800)],q,12)
    with clip(c,Q): rect(c,-500,250,1000,150,mix(q,(1,1,1),.35),.9); [quad(c,[(-400+i*200,440+j*200),(-200+i*200,440+j*200),(-200+i*200,640+j*200),(-400+i*200,640+j*200)],mix(q,(.9,.75,.5),.35),5) for i in range(4) for j in range(4) if (i+j)%2]
    c.restore()
def s_asleep(c,t,u,d):
    w=ease((u-.80)/.05); cam(c,1.42-.40*ease(u/.8)+.10*ease((u-.8)/.2),540,830,t,4+8*(.8<u<.9)); rect(c,-900,-900,2900,3900,(.20,.15,.28)); [brush(c,[(-800,i*120-500),(540,i*120-506),(1900,i*120-500)],9,INK,.7,t0=1,t1=1) for i in range(26)]
    R=[(BLK,(.44,.24,.34)),(BLO,(.24,.42,.44)),(GRY,(.46,.34,.24)),(BRN,(.30,.30,.50)),(GRY,(.26,.40,.34)),(BLK,(.48,.38,.22)),(BLO,(.42,.24,.28)),(BRN,(.22,.36,.46)),(BLK,(.36,.28,.44)),(BLO,(.28,.42,.36)),(GRY,(.44,.26,.30)),(BRN,(.26,.34,.48))]
    G=[(x,y,i) for i,(x,y) in enumerate((x,y) for y in(130,820,1510) for x in(150,540,930))]
    for x,y,i in G: cot(c,x,y,.46,R[i%12][0],R[i%12][1],t,w,i)
    for x,y,i in G: # every plait runs the same way, up and out of the picture
        k=1 if i%3<2 else -1; X=x+(195 if i%3<2 or i==99 else -195)+(i//3-1)*22; cc=mix(R[i%12][0],(.14,.10,.22),.08); braid(c,[(x,y-176),(x+k*60,y-262),(X,y-200),(X+10*math.sin(t+i),y-460),(X-6,y-900),(X,-900)],50,50,cc,0,6)
    dim(c,(.52,.50,.86),.50); glow(c,540,830,900,(.8,.75,1),.22)
# ---------- she whose mouth is a comb
def crone(c,x,y,s,t,o,jaw=0.):
    """o 0..1: how far the comb of teeth is out"""
    c.save(); c.translate(x,y); c.scale(s,s)
    Q=shape(c,[(-190,-200),(-130,-350),(0,-400),(130,-350),(190,-200),(214,20),(206,300),(160,560+jaw),(70,690+jaw),(0,706+jaw),(-70,690+jaw),(-160,560+jaw),(-206,300),(-214,20)],MSK,13)
    with clip(c,Q):
        poly(c,[(60,-420),(100,-80),(150,100),(110,420),(50,800),(400,800),(400,-420)],MSD,.62); hatch(c,90,-100,230,640,18,-.9,6,INK,.5,ln=100)
        for k in(-1,1): poly(c,[(k*220,110),(k*130,150),(k*120,330),(k*150,560),(k*240,520)],MSD,.55)
        for k in range(6): brush(c,[(-110,-300+k*24),(0,-318+k*24),(110,-300+k*24)],6,INK,.45)
    for k in(-1,1):
        ell(c,k*98,-60,106,116,(.24,.20,.34),.95); eye(c,k*98,-64,82,92,(0,.18),11,0,ring=(.86,.66,.20),glow=(.97,.96,.86))
        for q in range(3): brush(c,[(k*(30+q*12),40+q*22),(k*(100+q*6),76+q*24),(k*(180-q*4),40+q*22)],8,INK,.6)
    for k in(-1,1): brush(c,[(k*14,66),(k*20,104),(k*12,120)],12)
    w=196; y0=190; h=lerp(8,470+jaw,o); Q=shape(c,[(-w,y0-60*o),(-w*.6,y0-14),(0,y0),(w*.6,y0-14),(w,y0-60*o),(w*.96,y0+h*.55),(w*.66,y0+h*.92),(0,y0+h),(-w*.66,y0+h*.92),(-w*.96,y0+h*.55)],(.05,.01,.04),12)
    if o>.1:
        with clip(c,Q):
            ell(c,0,y0+h*.9,150,90,(.42,.10,.16),.9)
            for i in range(-7,8): # strands combed through the teeth
                xx=i*25+12; brush(c,[(xx,y0-20),(xx+10*math.sin(t*3+i),y0+h*.5),(xx+6,y0+h*1.1)],9,[RED,BLO,GRY,BRN][i%4],.95,t0=1,t1=1,n=5)
            for i in range(-7,8):
                v=(i/7.5)**2; L=h*(.86-.30*v); yy=y0+10-v*60*o; shape(c,[(i*26-9,yy),(i*26+9,yy),(i*26+7,yy+L*.7),(i*26,yy+L),(i*26-7,yy+L*.7)],(.94,.90,.74),5,n=4,wb=.6); brush(c,[(i*26-3,yy+20),(i*26-3,yy+L*.45),(i*26-1,yy+L*.75)],4,(1,1,1),.8,n=4)
        B=shape(c,[(-w-26,y0-66),(-w*.6,y0-40),(0,y0-30),(w*.6,y0-40),(w+26,y0-66),(w+20,y0-18),(w*.6,y0+6),(0,y0+14),(-w*.6,y0+6),(-w-20,y0-18)],(.74,.66,.50),9)
        with clip(c,B): brush(c,[(-w,y0-46),(0,y0-16),(w*.6,y0-28)],6,(1,1,.9),.7); [brush(c,[(i*30,y0-60+(i/7)**2*-20),(i*30+3,y0+20)],5,INK,.55,t0=1,t1=1) for i in range(-7,8)]
    c.restore()
def s_part(c,t,u,d):
    k=ease((u-.10)/.28); o=ease((u-.36)/.08); hit=.36<u<.50; m=abs(math.sin(t*8)) if .47<u<.64 else 0
    cam(c,1.0+.10*ease(u)+.18*ease((u-.72)/.28),540,lerp(820,760,u),t,3+17*hit); rect(c,-700,-700,2500,3500,(.07,.05,.13)); glow(c,540,760,900,(.62,.50,.95),.35)
    crone(c,540,590,1.10,t,o,26*m)
    # the curtain of hair: two halves
    for g in(-1,1):
        off=g*(lerp(0,322,k)+6*math.sin(t*1.4)); E=540+off-g*14
        shape(c,[(540+g*2,-420),(540+g*2,60),(540+g*6+off*.10,170),(540+g*10+off*.72,310),(E,560),(E+g*10,1000),(E-g*24,1500),(E,2300),(540+g*1000,2300),(540+g*1000,-420)],BLK,13)
        for i in range(15):
            b=i*46+18; brush(c,[(540+g*(6+i*20),-420),(540+g*(10+i*26),90),(540+g*(14+i*34)+off*.62,300),(E+g*b,600),(E+g*(b*1.03)+8*math.sin(t*1.5+i),1200),(E+g*b*.96,2200)],20 if i%3 else 26,INK if i%3 else (.34,.30,.50),.9,t0=.8,t1=.8,n=6)
        for i,cc in enumerate((RED,GRY,BLO)): b=170+i*150; braid(c,[(540+g*(90+i*110),-420),(540+g*(110+i*120)+off*.3,120),(E+g*b,520),(E+g*b+8*math.sin(t+i),900),(E+g*(b-14),1500)],64,50,mix(cc,(.2,.14,.3),.18),1,6)
    # hands that hold it open, and more behind them
    if k>=0:
        x=lerp(40,300,k); w=6*math.sin(t*4); q=ease(u/.10)
        h=lerp(20,455,k); up=lerp(0,70,k)
        reach(c,-500,200,lerp(-200,540-h,q),430-up+w,.86,t,-.12,1,.42,1,.8,.05); reach(c,1580,200,lerp(1280,540+h,q),430-up-w,.86,t+1,.12,-1,.42,1,.8,.05)
        reach(c,-500,1400,lerp(-200,540-h,q),1010+up-w,.86,t+2,.12,1,.42,1,.8,.05); reach(c,1580,1400,lerp(1280,540+h,q),1010+up+w,.86,t+3,-.12,-1,.42,1,.8,.05)
    if hit: speed(c,540,760,720,50,int(t*11))
    # the small head in front of her, seen from behind
    c.save(); c.translate(540,1800+10*math.sin(t*9)); c.scale(.80,.80); Q=shape(c,[(-228,60),(-262,-120),(-214,-300),(-100,-384),(0,-394),(100,-384),(214,-300),(262,-120),(228,60),(250,400),(-250,400)],RED,13)
    with clip(c,Q): poly(c,[(90,-420),(150,-100),(60,440),(400,440),(400,-420)],RDK,.6); [brush(c,[(j*36,380),(j*40,-100),(j*6,-390)],11,INK if j%2 else RHI,.7) for j in range(-6,7)]
    c.restore(); dim(c,(.66,.62,.92),.32)
def s_loop(c,t,u,d):
    k=ease(u/.92); cam(c,lerp(.80,1.10,k),540,840,t,4); bedtop(c,t,0,net=1-ease((u-.45)/.45)+.001); dim(c,a=.50); glow(c,540,900,900,(.80,.78,1),.22)
LOOP=1
F=dict(braid=s_braid,mom=s_mom,longer=s_longer,colors=s_colors,awake=s_awake,count=s_count,pull=s_pull,under=s_under,asleep=s_asleep,part=s_part,loop=s_loop)
