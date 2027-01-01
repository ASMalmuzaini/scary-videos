import cairocffi as C, numpy as np, math
W,H=1080,1920; INK=(.035,.045,.06); pi=math.pi
S=dict(boil=0)
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ease(x): x=cl(x); return x*x*(3-2*x)
def lerp(a,b,t): return a+(b-a)*t
def mix(a,b,t): return tuple(lerp(x,y,t) for x,y in zip(a,b))
def spl(P,closed=True,n=9):
    P=np.asarray(P,float); N=len(P)
    if closed: p0,p1,p2,p3=[np.roll(P,k,0) for k in(1,0,-1,-2)]
    else:
        E=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); p0,p1,p2,p3=E[:-3],E[1:-2],E[2:-1],E[3:]
    t=(np.arange(n)/n)[None,:,None]; p0,p1,p2,p3=[a[:,None,:] for a in(p0,p1,p2,p3)]
    Q=.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)
    Q=Q.reshape(-1,2)
    return Q if closed else np.vstack([Q,P[-1]])
def wob(Q,a=1.6):
    if a==0: return Q
    s=S['boil']*1.7+float(Q[0,0])*.013; x,y=Q[:,0]*.021,Q[:,1]*.021
    return Q+a*np.stack([np.sin(y*2.1+s)+.6*np.sin(x*3.7+y*1.3+s*2.3),np.sin(x*2.3+s*1.3)+.6*np.sin(y*4.1-x+s*.7)],1)
def path(c,Q,close=True):
    c.new_path(); L=Q.tolist(); c.move_to(*L[0]); f=c.line_to
    for p in L[1:]: f(p[0],p[1])
    if close: c.close_path()
def fill(c,col,a=1):
    if hasattr(col,'add_color_stop_rgba'): c.set_source(col)
    else: c.set_source_rgba(*col[:3],col[3] if len(col)>3 else a)
    c.fill()
def poly(c,P,col,a=1,sp=True,w=1.2,n=9):
    path(c,wob(spl(P,n=n) if sp else np.asarray(P,float),w)); fill(c,col,a)
def shape(c,P,col,w=9,sp=True,n=9,wb=1.6):
    P=np.asarray(P,float)
    if not sp: # densify straight edges
        q=[];N=len(P)
        for i in range(N):
            a,b=P[i],P[(i+1)%N]; m=max(2,int(np.hypot(*(b-a))/45)); q+= [a+(b-a)*k/m for k in range(m)]
        Q=np.array(q)
    else: Q=spl(P,n=n)
    Q=wob(Q,wb); d=np.roll(Q,-1,0)-np.roll(Q,1,0); L=np.hypot(d[:,0],d[:,1])+1e-6
    A=np.sum(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]); sg=1 if A>0 else -1
    nm=np.stack([d[:,1],-d[:,0]],1)/L[:,None]*sg
    wv=w*(.5+.8*np.clip(nm@np.array([.45,.9]),0,1))
    if w>0: path(c,Q+nm*wv[:,None]); fill(c,INK)
    path(c,Q); fill(c,col); return Q
class clip:
    def __init__(s,c,Q): s.c=c;s.Q=Q
    def __enter__(s): s.c.save(); path(s.c,s.Q); s.c.clip()
    def __exit__(s,*a): s.c.restore()
def brush(c,P,w,col=INK,a=1,t0=.05,t1=.05,n=8,wb=1.2,pw=.6):
    Q=wob(spl(P,False,n),wb); d=np.gradient(Q,axis=0); L=np.hypot(d[:,0],d[:,1])+1e-6
    nm=np.stack([d[:,1],-d[:,0]],1)/L[:,None]; u=np.linspace(0,1,len(Q))
    k=np.sin(pi*u)**pw; k=np.maximum(k,np.where(u<.5,t0,t1)); wv=(w/2*k)[:,None]
    path(c,np.vstack([Q+nm*wv,(Q-nm*wv)[::-1]])); fill(c,col,a)
def limb(c,P,w0,w1,col,ink=7,n=8):
    Q=wob(spl(P,False,n),1.2); d=np.gradient(Q,axis=0); L=np.hypot(d[:,0],d[:,1])+1e-6
    nm=np.stack([d[:,1],-d[:,0]],1)/L[:,None]; u=np.linspace(0,1,len(Q))[:,None]; wv=(w0+(w1-w0)*u)/2
    for e,cc in((ink,INK),(0,col)):
        path(c,np.vstack([Q+nm*(wv+e),(Q-nm*(wv+e))[::-1]])); fill(c,cc)
        c.arc(Q[-1,0],Q[-1,1],w1/2+e,0,2*pi); fill(c,cc); c.arc(Q[0,0],Q[0,1],w0/2+e,0,2*pi); fill(c,cc)
def hatch(c,x0,y0,x1,y1,gap=16,ang=-.8,w=4,col=INK,a=.75,ln=None,seed=1):
    r=np.random.RandomState(seed); cx,cy=(x0+x1)/2,(y0+y1)/2; R=math.hypot(x1-x0,y1-y0)/2; ca,sa=math.cos(ang),math.sin(ang)
    c.save(); c.rectangle(x0,y0,x1-x0,y1-y0); c.clip(); c.new_path()
    for k in np.arange(-R,R,gap):
        o=k+r.uniform(-2,2); l=(ln or 2*R)*r.uniform(.7,1.1); s=-l/2+r.uniform(-10,10); e=s+l
        a_=(cx+ca*s-sa*o,cy+sa*s+ca*o); b=(cx+ca*e-sa*o,cy+sa*e+ca*o)
        c.move_to(a_[0]-sa*w/2,a_[1]+ca*w/2); c.line_to(*b); c.line_to(a_[0]+sa*w/2,a_[1]-ca*w/2); c.close_path()
    fill(c,col,a); c.restore()
def lin(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for s in st: g.add_color_stop_rgba(s[0],*s[1],*( [1] if len(s[1])==3 else []))
    return g
def rad(x,y,r,*st,r0=0):
    g=C.RadialGradient(x,y,r0,x,y,r)
    for s in st: g.add_color_stop_rgba(s[0],*s[1],*( [1] if len(s[1])==3 else []))
    return g
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    if abs(rx)<.01 or abs(ry)<.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); fill(c,col,a)
def full(c,col,op=None,a=1):
    c.save(); c.identity_matrix(); c.scale(S.get('k',1),S.get('k',1)); c.rectangle(0,0,W,H)
    if op: c.set_operator(op)
    fill(c,col,a); c.restore()
MUL,SCR,OVL=C.OPERATOR_MULTIPLY,C.OPERATOR_SCREEN,C.OPERATOR_OVERLAY
# ---------- characters
SKIN=(.80,.56,.42); SKD=(.45,.27,.28); PALE=(.74,.78,.70)
def hand(c,x,y,s=1,rot=0,fl=1.,spread=.22,skin=SKIN,mir=1,flat=None,ink=7,curl=0):
    """open hand, fingers to -y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s)
    F=[]
    for i,(bx,by,l,w) in enumerate([(-42,-42,92,27),(-14,-54,112,29),(15,-52,104,28),(42,-38,80,25)]):
        a=(i-1.5)*spread; l*=fl; k=(.06*l)*(1 if i<2 else -1)
        F.append(([(bx*.8,by+25),(bx+math.sin(a)*l*.5+k,by-math.cos(a)*l*.5),(bx+math.sin(a+curl)*l,by-math.cos(a+curl)*l)],w,w*(.72 if fl<1.3 else .5)))
    F.append(([(-40,30),(-78,-2),(-104,-40*fl)],32,20))
    palm=[(-52,-50),(0,-62),(52,-48),(56,10),(36,62),(-34,62),(-58,14)]
    if flat:
        for P,a,b in F: limb(c,P,a,b,flat,0)
        poly(c,palm,flat)
    else:
        for P,a,b in F: limb(c,P,a,b,skin,ink)
        shape(c,palm,skin,ink)
        for P,a,b in F: limb(c,P,a-1,b-1,skin,0)
        poly(c,palm,skin); d=mix(skin,INK,.45)
        brush(c,[(-34,-22),(2,-14),(40,-24)],5,d); brush(c,[(-30,8),(-8,2),(6,34)],5,d)
        poly(c,[(10,20),(50,-30),(56,10),(36,62),(0,62)],d,.35)
    c.restore()
def eye(c,x,y,rx,ry,look,pr,blink=0,ring=(.23,.15,.12),side=1,glow=(.93,.92,.80)):
    ell(c,x,y+6,rx*1.22,ry*1.24,SKD,.55)
    Q=shape(c,[(x+rx*math.cos(a),y+ry*math.sin(a)) for a in np.linspace(0,2*pi,10)[:-1]],glow,8)
    with clip(c,Q):
        px,py=x+look[0]*rx*.55,y+look[1]*ry*.58
        ell(c,px,py,pr*1.75,pr*1.75,INK); ell(c,px,py,pr*1.55,pr*1.55,ring); ell(c,px,py,pr,pr,(.01,.01,.02))
        ell(c,px-pr*.6,py-pr*.7,pr*.38,pr*.38,(1,1,.95))
        ell(c,x,y-ry*1.15,rx*1.3,ry*.62,(.2,.25,.3),.38)
        for k in(-1,1): brush(c,[(x+k*rx,y+ry*.2),(x+k*rx*.72,y+ry*.28),(x+k*rx*.55,y+ry*.45)],3,(.7,.25,.22),.8)
        if blink>0:
            ly=y-ry*1.1+2.25*ry*blink
            poly(c,[(x-rx*1.4,y-ry*1.6),(x+rx*1.4,y-ry*1.6),(x+rx*1.3,ly-6),(x,ly+8),(x-rx*1.3,ly-6)],mix(SKIN,SKD,.35)); brush(c,[(x-rx*1.1,ly-8),(x,ly+6),(x+rx*1.1,ly-8)],10)
    brush(c,[(x-rx*.95,y+ry*1.22),(x,y+ry*1.42),(x+rx*.95,y+ry*1.2)],6,INK,.8)
    brush(c,[(x-rx*.55,y+ry*1.5),(x+rx*.1,y+ry*1.62),(x+rx*.6,y+ry*1.48)],4,INK,.5)
def curls(c,L,col=(.13,.08,.09),hi=(.34,.20,.16)):
    for x,y,r in L: ell(c,x,y+2,r+8,r+8,INK)
    for x,y,r in L: ell(c,x,y,r,r,col)
    for x,y,r in L:
        brush(c,[(x-r*.6,y+r*.05),(x-r*.3,y-r*.55),(x+r*.35,y-r*.55)],r*.2,hi); brush(c,[(x-r*.25,y+r*.3),(x+r*.1,y-r*.1),(x+r*.5,y+r*.1)],r*.12,INK)
CURL=[(-225,-130,52),(-205,-215,66),(-140,-290,74),(-50,-335,80),(50,-338,80),(142,-290,74),(206,-212,66),(226,-126,50),(-95,-225,62),(0,-250,66),(98,-222,60),(-160,-170,46),(162,-165,44)]
def face(c,kind,x,y,s=1,rot=0,look=(0,0),pr=26,blink=0,mouth='flat',brow=0,lit=-1,t=0,mo=0,shade=.62,eyes=1.,void=0,tears=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); kid=kind=='kid'; j={'kid':0,'girl':22,'lass':22}.get(kind,70); sk=SKIN if kid else {'girl':(.88,.66,.52),'lass':(.88,.66,.52),'guard':(.74,.50,.36),'driver':(.80,.58,.43)}.get(kind,(.84,.62,.47))
    if kind=='girl':
        Q=shape(c,[(-262,-60),(-250,-250),(-120,-372),(70,-380),(230,-280),(275,-60),(292,220),(300,520),(210,560),(120,500),(-110,505),(-215,560),(-300,520),(-288,220)],(.17,.09,.08),10)
        with clip(c,Q):
            for k in range(-6,7): brush(c,[(k*44,-300),(k*48,100),(k*46,540)],9,INK if k%2 else (.34,.19,.15),.8)
    elif not kid and kind not in('plain','lass'): # back hair
        poly(c,[(-250,-60),(-262,-250),(-130,-380),(60,-395),(230,-290),(262,-90),(215,60),(-215,60)],INK)
    for k in(-1,1):
        E=shape(c,[(k*215,-10),(k*262,-22),(k*278,40),(k*250,104),(k*205,96)],sk,8); brush(c,[(k*232,10),(k*258,28),(k*238,72)],6,SKD)
    P=[(-230,-60),(-215,-200),(-110,-310),(0,-335),(110,-310),(215,-200),(230,-60),(224,60),(182,170+j*.6),(92,248+j),(0,270+j),(-92,248+j),(-182,170+j*.6),(-224,60)]
    Q=shape(c,P,sk,11)
    with clip(c,Q):
        m=-lit
        poly(c,[(m*70,-360),(m*95,-140),(m*150,-20),(m*165,90),(m*105,140),(m*120,200),(m*40,300+j),(m*60,460),(m*420,460),(m*420,-360)],SKD,shade)
        c.save(); poly(c,[(m*190,-360),(m*195,60),(m*150,180),(m*90,460),(m*420,460),(m*420,-360)],(.10,.09,.16),.5); c.restore()
        hatch(c,min(m*95,m*165)-10,40,max(m*95,m*165)+30,250+j,15,-.9,5,INK,.55,ln=70)
        poly(c,[(-260,-340),(260,-340),(250,-125),(120,-95),(0,-130),(-120,-95),(-250,-125)],SKD,.6) # hair shadow
        ell(c,-lit*-150,125,58,34,(.85,.33,.27),.28)
        brush(c,[(lit*226,-120),(lit*222,40),(lit*180,165+j*.6),(lit*95,240+j)],15,(1,.88,.62),.65) # rim
        if kid:
            for fx,fy in[(-150,118),(-128,134),(-104,120),(-140,146),(106,122),(130,136),(152,116)]: ell(c,fx,fy,5,4,(.5,.25,.18),.75)
    ry=(76 if kid else 62)*eyes; rx=(72 if kid else 64)*(.5+.5*eyes)
    if void:
        for k in(-1,1):
            ell(c,k*100,24,rx*1.35,ry*1.35,(.13,.10,.14),.9*void); ell(c,k*100,20,rx*1.02,ry*1.05,(.01,.01,.02)); ell(c,k*100,24,30,30,rad(k*100,24,30,(0,(1,.95,.75,.5)),(1,(1,.95,.75,0)))); ell(c,k*100,24,9,9,(1,.97,.85))
    else:
        for k in(-1,1): eye(c,k*100,20,rx,ry,look,pr,blink)
    if tears:
        for k in(-1,1):
            for q in range(2):
                yy=100+((t*90+q*80+k*20)%170); Q=shape(c,[(k*(118+q*26),yy-22),(k*(118+q*26)+12,yy+6),(k*(118+q*26),yy+18),(k*(118+q*26)-12,yy+6)],(.72,.88,.95),4)
            brush(c,[(k*112,92),(k*122,170),(k*116,250+j*.5)],16,(.72,.88,.95),.75)
    # brows
    for k in(-1,1): brush(c,[(k*170,-78-brow*10),(k*105,-100-brow*34),(k*42,-78-brow*42 if brow>=0 else -78-brow*24)],20 if kid else 26,INK)
    # nose
    poly(c,[(-lit*4,70),(-lit*30,118),(-lit*12,132),(lit*14,128)],SKD,.8); brush(c,[(-26,120),(-6,134),(20,132),(30,118)],8)
    my=192 if kid else 215
    if mouth=='flat': brush(c,[(-52,my+4),(0,my-3),(50,my+6)],10); brush(c,[(-22,my+26),(20,my+27)],5,SKD)
    elif mouth=='smile':
        w=70+20*mo
        Q=shape(c,[(-w,my-18-10*mo),(-30,my+4),(30,my+4),(w,my-18-10*mo),(48,my+22+12*mo),(0,my+34+14*mo),(-48,my+22+12*mo)],(.16,.04,.06),7)
        with clip(c,Q):
            poly(c,[(-w,my-34),(w,my-34),(50,my+12),(0,my+17),(-50,my+12)],(.90,.87,.74))
            for tx in range(-60,61,20): brush(c,[(tx,my-20),(tx,my+16)],3.5)
        for k in(-1,1): brush(c,[(k*(w+4),my-34),(k*(w+14),my-18),(k*(w+2),my-4)],7)
    elif mouth=='soft': brush(c,[(-58,my-10),(-20,my+7),(25,my+6),(60,my-14)],10); brush(c,[(-20,my+28),(20,my+28)],5,SKD)
    elif mouth=='open':
        h=56+46*mo
        Q=shape(c,[(-50,my-16),(0,my-30),(50,my-16),(58,my+h*.4),(32,my+h),(0,my+h+8),(-32,my+h),(-58,my+h*.4)],(.10,.02,.04),9)
        with clip(c,Q):
            poly(c,[(-60,my-46),(60,my-46),(44,my-6),(0,my-10),(-44,my-6)],(.90,.87,.74)); ell(c,0,my+h+8,38,26,(.55,.16,.17))
            for tx in(-30,-10,10,30): brush(c,[(tx,my-30),(tx,my-7)],3)
    elif mouth=='grin':
        w=150; m0=my-34; Q=shape(c,[(-w,m0-36),(-80,m0+8),(0,m0+20),(80,m0+8),(w,m0-36),(112,m0+52+26*mo),(0,m0+92+30*mo),(-112,m0+52+26*mo)],(.07,.01,.03),8)
        with clip(c,Q):
            for k in range(-8,9):
                x0=k*18; yy=m0+16-(k/8)**2*46
                shape(c,[(x0-8,yy-26),(x0+8,yy-26),(x0+7,yy+24),(x0-7,yy+24)],(.90,.86,.70),3,sp=False,wb=.5); shape(c,[(x0-7,yy+34),(x0+7,yy+34),(x0+8,yy+110),(x0-8,yy+110)],(.80,.75,.58),3,sp=False,wb=.5)
        for k in(-1,1): brush(c,[(k*(w+2),m0-62),(k*(w+18),m0-34),(k*(w+2),m0-4)],9); brush(c,[(k*(w+26),m0-70),(k*(w+42),m0-30),(k*(w+22),m0+16)],6,INK,.6)
    elif mouth=='worry': brush(c,[(-50,my+14),(-20,my-3),(20,my-3),(52,my+16)],11); brush(c,[(-24,my+26),(22,my+26)],6,SKD)
    sw=math.sin(t*2)*4
    if kid: curls(c,CURL)
    elif kind=='girl':
        Q=shape(c,[(-250,30),(-262,-150),(-205,-300),(-90,-372),(60,-378),(200,-310),(262,-150),(252,30),(214,-60),(190,-122),(110,-104),(40,-120),(-30,-102),(-110,-118),(-190,-106),(-214,-50)],(.17,.09,.08),8)
        with clip(c,Q):
            for k in range(-6,7): brush(c,[(k*16,-370),(k*34,-260),(k*40,-100)],12,(.36,.20,.16) if k%3==0 else INK,.75)
    elif kind in('plain','lass'): pass # no hair: the episode draws its own
    elif kind=='guard':
        for k in(-1,1): poly(c,[(k*238,-60),(k*216,-170),(k*200,-60),(k*214,30)],INK)
        shape(c,[(-262,-120),(-275,-260),(-190,-392),(0,-430),(190,-392),(275,-260),(262,-120),(0,-160)],(.13,.22,.36),11)
        shape(c,[(-262,-150),(0,-196),(262,-150),(290,-92),(150,-122),(0,-130),(-150,-122),(-290,-92)],(.07,.12,.21),10)
        shape(c,[(0,-330),(40,-305),(30,-240),(0,-215),(-30,-240),(-40,-305)],(.88,.70,.28),7); brush(c,[(-200,-330),(-120,-385),(-20,-402)],12,(.35,.50,.68))
        shape(c,[(-86,150),(-40,132),(0,142),(40,132),(86,150),(60,172),(0,162),(-60,172)],(.12,.09,.09),5)
    elif kind=='driver':
        shape(c,[(-246,20),(-262,-150),(-215,-300),(-90,-378),(70,-385),(210,-310),(262,-150),(246,20),(216,-60),(200,-170),(100,-215),(-20,-190),(-120,-222),(-200,-165),(-216,-60)],(.10,.08,.09),8)
        for a in[(-150,-300),(-40,-340),(90,-335),(180,-270)]: brush(c,[a,(a[0]*.96,a[1]+50),(a[0]*.9,a[1]+100)],11,(.28,.25,.27))
        Q=shape(c,[(-226,60),(-190,150),(-120,165),(-100,280),(0,296),(100,280),(120,165),(190,150),(226,60),(200,250),(100,350),(0,372),(-100,350),(-200,250)],(.11,.09,.09),7)
        with clip(c,Q):
            for k in range(-9,10): brush(c,[(k*24,150),(k*22,260),(k*18,360)],5,(.27,.23,.23),.7)
    else:
        top=[(-250,-40),(-262,-170),(-300,-215+sw),(-240,-262),(-262,-345+sw),(-170,-338),(-140,-425+sw),(-60,-372),(10,-440+sw),(60,-378),(150,-418+sw),(165,-335),(262,-330+sw),(240,-245),(300,-190+sw),(258,-140),(248,-40),(222,-110),(196,-150),(170,-84+sw),(120,-178),(78,-70+sw),(30,-188),(-20,-60+sw),(-70,-182),(-128,-78+sw),(-160,-170),(-205,-90)]
        shape(c,top,(.10,.10,.14),7,sp=False,wb=2)
        for a in[(-190,-240),(-110,-320),(-20,-340),(80,-320),(170,-250)]: brush(c,[a,(a[0]*.92-8,a[1]+60),(a[0]*.8,a[1]+120)],12,(.24,.34,.40))
    c.restore()
def torso(c,x,y,s,kind,w=300,t=0,back=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if kind=='kid':
        shape(c,[(-60,-60),(60,-60),(70,40),(-70,40)],mix(SKIN,SKD,.6),8)
        Q=shape(c,[(-70,0),(0,34),(70,0),(w*.8,40),(w,130),(w*1.05,700),(-w*1.05,700),(-w,130),(-w*.8,40)],(.80,.60,.22),10)
        with clip(c,Q):
            for k in range(9): brush(c,[(-w*1.5,60+k*78),(0,(104 if not back else 84)+k*78),(w*1.5,60+k*78)],30,(.40,.22,.16),pw=.05,t0=1,t1=1)
            poly(c,[(60,-20),(110,200),(90,800),(500,800),(500,-20)],(.10,.09,.18),.5); hatch(c,60,80,150,700,20,-.8,6,INK,.5,ln=90)
            if not back: brush(c,[(0,30),(6,300),(2,700)],7,INK)
            for k in range(0 if back else 4): ell(c,4,110+k*130,13,13,INK); ell(c,2,108+k*130,9,9,(.92,.88,.74))
        if back: shape(c,[(-110,-10),(0,-24),(110,-10),(120,40),(0,62),(-120,40)],(.70,.50,.22),7)
        else: shape(c,[(-78,-10),(0,52),(-34,92),(-110,30)],(.87,.70,.32),7); shape(c,[(78,-10),(0,52),(34,92),(110,30)],(.70,.50,.22),7)
    else:
        shape(c,[(-80,-90),(80,-90),(90,60),(-90,60)],mix(SKIN,SKD,.6),8)
        Q=shape(c,[(-90,-6),(0,60),(90,-6),(w*.85,50),(w*1.05,170),(w*1.15,800),(-w*1.15,800),(-w*1.05,170),(-w*.85,50)],(.20,.42,.44),10)
        with clip(c,Q):
            poly(c,[(70,-20),(120,200),(90,900),(600,900),(600,-20)],(.05,.10,.17),.55); hatch(c,60,80,170,800,20,-.8,6,INK,.5,ln=100)
            for k in(-1,1): brush(c,[(k*200,130),(k*150,260),(k*190,420)],9)
        shape(c,[(-110,-40),(-60,20),(0,66),(60,20),(110,-40),(150,20),(70,110),(0,136),(-70,110),(-150,20)],(.16,.33,.36),8)
        for k in(-1,1): brush(c,[(k*30,110),(k*36,200),(k*28,270)],9,(.85,.82,.68),t1=.8)
    c.restore()
def lady_face(c,x,y,s,rot=0,t=0,grin=1.,look=(0,0),flash=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); sk=PALE
    # hair behind, falls toward -y (she hangs upside down after rot=pi)
    r=np.random.RandomState(3)
    poly(c,[(-215,150),(-265,-80),(-215,-300),(0,-370),(215,-300),(265,-80),(215,150)],INK)
    Q=shape(c,[(-165,-140),(-120,-270),(0,-310),(120,-270),(165,-140),(172,20),(140,190),(70,320),(0,350),(-70,320),(-140,190),(-172,20)],sk,11)
    with clip(c,Q):
        poly(c,[(50,-320),(80,-60),(120,60),(80,200),(40,380),(300,380),(300,-320)],(.22,.30,.34),.7); hatch(c,60,40,150,340,14,-.9,5,INK,.6,ln=80)
        for k in(-1,1):
            poly(c,[(k*165,90),(k*105,130),(k*88,215),(k*130,260),(k*180,200)],(.20,.25,.28),.65)
        for k in range(5): brush(c,[(-90+k*45,-190+abs(k-2)*8),(-84+k*45,-165),(-94+k*45,-140)],4,INK,.4)
    for k in(-1,1):
        poly(c,[(k*28,-40),(k*80,-92),(k*142,-50),(k*138,46),(k*80,84),(k*34,40)],(.13,.14,.18))
        ell(c,k*84,2,50,60,(.01,.01,.02)); ell(c,k*84+look[0]*20,6+look[1]*20,13,13,(1,.95,.72)); ell(c,k*84+look[0]*20,6+look[1]*20,46,46,rad(k*84,6,46,(0,(1,.9,.5,.45)),(1,(1,.9,.5,0))))
        for q in range(3): brush(c,[(k*(60+q*20),78+q*4),(k*(62+q*21),130+q*10),(k*(58+q*22),170+q*22)],6,INK,.65)
    brush(c,[(-16,108),(-10,122),(-14,130)],9); brush(c,[(16,108),(10,122),(14,130)],9)
    g=grin; Q=shape(c,[(-135*g,150-24*g),(-70,186),(0,196),(70,186),(135*g,150-24*g),(92,232+20*g),(0,262+26*g),(-92,232+20*g)],(.05,.01,.02),8)
    with clip(c,Q):
        for k in range(-8,9):
            x0=k*17; yy=196-(k/8)**2*46*g
            shape(c,[(x0-8,yy-22),(x0+8,yy-22),(x0+6,yy+30),(x0-6,yy+30)],(.84,.80,.60),3,sp=False,wb=.5)
            shape(c,[(x0-7,yy+38),(x0+7,yy+38),(x0+8,yy+110),(x0-8,yy+110)],(.72,.68,.50),3,sp=False,wb=.5)
    for k in(-1,1): brush(c,[(k*142*g,104),(k*158*g,130),(k*140*g,162)],8)
    # strands: gravity is toward the top of the head once inverted
    for i in range(46):
        u=r.uniform(-1,1); x0=u*225; y0=-150+140*abs(u)-r.uniform(60,150); L=r.uniform(380,820); sw=math.sin(t*1.3+i*.7)*26
        brush(c,[(x0,y0+(250 if abs(u)>.72 else 0)),(x0*1.08+sw*.3,y0-L*.35),(x0*.95+sw,y0-L)],r.uniform(12,38),INK if i%4 else (.17,.24,.28),pw=.45)
    c.restore()
