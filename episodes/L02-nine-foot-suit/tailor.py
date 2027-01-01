"""Sets and characters of L02 (The Nine-Foot Suit): tailor's shop, street in the snow, Toby, Nell, Mr. Crewe, the Customer."""
from setl import *
AUB=(.25,.14,.20); OCH=(.84,.60,.24); CLO=(.10,.11,.16); MUS=(.86,.81,.67); MUD=(.50,.44,.40); CH=(.20,.36,.66); SNOW=(.78,.86,.92); SKN=(.84,.62,.47); HAIR=(.50,.24,.12); SHIRT=(.88,.85,.75); WV=(.52,.34,.16); TAPE=(.94,.80,.30); CUR=(.50,.12,.13); FELL='IM FELL English SC'; LET='La Belle Aurore'
CA=lambda c,z,x,y,t,sh=2,rot=0: cam(c,z,x,y,t,sh,rot)
def dash(c,P,n=10,w=6,col=INK,a=1,duty=.55):
    Q=spl(P,False,12); L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]); f=lambda s:(np.interp(s,L,Q[:,0]),np.interp(s,L,Q[:,1]))
    for i in range(n): a0=L[-1]*(i+.1)/n; brush(c,[f(a0),f(a0+L[-1]*duty/n*.5),f(a0+L[-1]*duty/n)],w,col,a,t0=.6,t1=.6,wb=.6)
def pin(c,x,y,a=0,l=46,col=(.85,.20,.16),s=1):
    dx,dy=math.sin(a)*l*s,-math.cos(a)*l*s; brush(c,[(x,y),(x+dx/2,y+dy/2),(x+dx,y+dy)],7*s,INK,t0=.7,t1=.9); brush(c,[(x,y),(x+dx/2,y+dy/2),(x+dx,y+dy)],3.5*s,(.85,.88,.90),t0=.7,t1=.9); ell(c,x+dx,y+dy,12*s,12*s,INK); ell(c,x+dx,y+dy,8.5*s,8.5*s,col); ell(c,x+dx-2*s,y+dy-3*s,2.6*s,2.6*s,(1,.9,.85))
def snowfall(c,t,n=90,a=.85,seed=2,x0=-200,x1=2120,y0=-100,y1=1180,wind=40):
    r=np.random.RandomState(seed)
    for i in range(n):
        v=.05+.09*r.rand(); x=x0+((r.rand()+t*wind*v/300)%1)*(x1-x0)+18*math.sin(t*1.3+i); y=y0+((r.rand()+t*v)%1)*(y1-y0); R=3+v*40*r.uniform(.5,1); ell(c,x,y,R,R,(.94,.97,1),a)
def tapeline(c,P,w=34,off=0,marks=1):
    Q=spl(P,False,14); brush(c,P,w+12,INK,t0=1,t1=1,pw=.05,n=14,wb=0); brush(c,P,w,TAPE,t0=1,t1=1,pw=.05,n=14,wb=0)
    if marks:
        L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]); s=24
        for i,p in enumerate(np.arange(8+off%s,L[-1]-4,s)):
            x,y=np.interp(p,L,Q[:,0]),np.interp(p,L,Q[:,1]); j=min(len(Q)-2,int(np.searchsorted(L,p))); d=Q[min(j+1,len(Q)-1)]-Q[max(0,j-1)]; d=d/(np.hypot(*d)+1e-6); nx,ny=-d[1],d[0]; h=w*(.5 if i%4==0 else .25)
            brush(c,[(x+nx*w*.5,y+ny*w*.5),(x+nx*(w*.5-h/2),y+ny*(w*.5-h/2)),(x+nx*(w*.5-h),y+ny*(w*.5-h))],4,INK,t0=1,t1=1,wb=0)
# ---------- heads
def toby_hair(c,hc=HAIR,hi=(.78,.46,.24)):
    Q=shape(c,[(-238,40),(-262,-130),(-225,-290),(-110,-385),(60,-400),(205,-330),(262,-160),(238,40),(215,-50),(200,-165),(120,-235),(-20,-215),(-110,-170),(-180,-150),(-214,-60)],hc,10)
    with clip(c,Q):
        for a in[(-180,-170,-215,-300),(-120,-190,-130,-340),(-50,-215,-30,-360),(40,-235,70,-370),(120,-240,160,-330),(200,-170,240,-260)]: brush(c,[(a[2],a[3]),((a[0]+a[2])/2+20,(a[1]+a[3])/2-10),(a[0],a[1])],13,hi,.8)
        brush(c,[(-110,-390),(-116,-280),(-112,-180)],9,INK,.8)
def specs(c,glare=0):
    for k in(-1,1):
        for w,cc in((20,INK),(9,(.90,.72,.34))): c.new_path(); c.arc(k*100,22,88,0,2*pi); c.set_line_width(w); c.set_source_rgb(*cc); c.stroke()
        if glare: ell(c,k*100,22,82,82,(.80,.90,.95),glare)
        brush(c,[(k*100-50,-20),(k*100-30,-40),(k*100-8,-50)],8,(1,1,1),.55); brush(c,[(k*188,14),(k*215,6),(k*240,4)],12,INK,t0=1,t1=1)
    brush(c,[(-16,10),(0,0),(16,10)],15,INK,t0=1,t1=1)
def toby(c,x,y,s,t,rot=0,seam=0,glare=0,glasses=1,xeyes=0,grey=0,**k):
    """head; seam = how much of the stitching shows (the thing that wears him)"""
    k.setdefault('blink',0 if seam else blink(t)); face(c,'plain',x,y,s,rot,t=t,**k); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if k.get('mouth','flat') not in('open','grin'): brush(c,[(-62,172),(-30,158),(0,166),(30,158),(62,172)],17,HAIR)
    if xeyes:
        for m in(-1,1):
            ell(c,m*100,22,76,76,MUS,xeyes)
            for q in(-1,1): brush(c,[(m*100-40,22-40*q),(m*100,22),(m*100+40,22+40*q)],20,CH,xeyes)
    toby_hair(c)
    if glasses: specs(c,glare)
    if seam:
        P=[(-214,-70),(-206,90),(-170,214),(-88,312),(0,334)]; dash(c,P,int(13*seam)+1,8,(.16,.07,.08)); [brush(c,[(p[0]-14,p[1]-6),(p[0],p[1]),(p[0]+14,p[1]+6)],5,(.16,.07,.08)) for p in spl(P,False,3)[:int(13*seam)]]
    c.restore()
def nell(c,x,y,s,t,rot=0,**k):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); hc=(.30,.13,.10); hi=(.56,.28,.18)
    ell(c,70,-400,118,104,INK); ell(c,70,-400,106,92,hc); [brush(c,[(70-70+q*26,-430+q*6),(80+q*4,-440+q*20),(70+80-q*10,-400+q*16)],9,hi,.8) for q in range(4)]
    poly(c,[(-250,40),(-262,-160),(-120,-370),(60,-385),(240,-250),(258,40)],INK); c.restore()
    k.setdefault('blink',blink(t,3.3)); face(c,'plain',x,y,s,rot,t=t,**k); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    Q=shape(c,[(-240,60),(-262,-130),(-205,-300),(-70,-380),(80,-378),(210,-300),(262,-130),(240,60),(214,-60),(150,-180),(10,-262),(-130,-185),(-212,-60)],hc,10)
    with clip(c,Q):
        for a in range(-5,6): brush(c,[(a*12,-380),(a*36,-280),(a*46,-60)],10,hi if a%2 else INK,.7)
    for k_ in(-1,1): ell(c,k_*246,118,13,16,INK); ell(c,k_*246,118,9,12,(.95,.80,.35)); ell(c,k_*-0+k_*118,126,46,26,(.86,.30,.26),.25)
    brush(c,[(-30,214),(0,206),(30,214)],9,(.70,.20,.18),.8); c.restore()
def crewe(c,x,y,s,t,rot=0,**k):
    k.setdefault('blink',max(.25,blink(t,3.7))); face(c,'plain',x,y,s,rot,t=t,**k); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); w=(.90,.90,.86)
    for m in(-1,1): shape(c,[(m*205,-130),(m*290,-120),(m*330,-30),(m*300,60),(m*240,90),(m*220,0)],w,9); brush(c,[(m*230,-90),(m*285,-50),(m*270,30)],8,(.55,.58,.60)); brush(c,[(m*170,-92),(m*105,-122),(m*40,-88)],40,INK); brush(c,[(m*168,-94),(m*105,-120),(m*44,-90)],28,w)
    for q in range(3): brush(c,[(-90,-190-q*34),(0,-200-q*34),(90,-188-q*34)],6,SKD,.7)
    shape(c,[(0,150),(70,138),(160,190),(200,250),(120,262),(40,226),(0,216),(-40,226),(-120,262),(-200,250),(-160,190),(-70,138)],w,9)
    for m in(-1,1): brush(c,[(m*30,176),(m*100,196),(m*160,236)],7,(.55,.58,.60))
    c.restore()
def chead(c,x,y,s,t=0,rot=0,talk=0,marks=1,pins=1,sad=0):
    """The Customer: a cloth head with a face drawn on in tailor's chalk"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    Q=shape(c,[(-170,-120),(-140,-300),(-40,-392),(60,-390),(150,-290),(176,-110),(168,80),(128,250),(50,370),(-44,374),(-130,250),(-166,80)],MUS,13)
    with clip(c,Q):
        poly(c,[(60,-420),(90,-120),(130,60),(90,240),(40,420),(400,420),(400,-420)],MUD,.62); hatch(c,70,-60,180,360,15,-.9,5,INK,.5,ln=90)
        for q,(y0,b) in enumerate(((-250,26),(-160,-18),(130,22),(230,-20),(300,14))): brush(c,[(-180,y0+b),(-60,y0-b*.3),(40,y0+b*.5),(180,y0-b)],9,INK,.55); brush(c,[(-176,y0+b+13),(-60,y0-b*.3+13),(40,y0+b*.5+13)],9,(.98,.95,.84),.7)
        brush(c,[(-150,-260),(-158,-60),(-140,180)],16,(1,.98,.86),.7); dash(c,[(4,-390),(-4,-200),(6,0),(0,110)],15,7,(.42,.16,.14)); 
    for q in(-1,1): dash(c,[(q*166,-130),(q*160,80),(q*122,246),(q*50,352)],14,8,(.42,.16,.14))
    if marks:
        for m in(-1,1):
            for q in(-1,1): brush(c,[(m*80-44,-30-44*q*(1-.3*sad*m*q)),(m*80,-28),(m*80+44,-30+44*q)],21,CH,.95); brush(c,[(m*80-36,-30-38*q),(m*80,-30),(m*80+36,-30+38*q)],6,(.66,.78,.95),.8)
            dash(c,[(m*80+math.cos(a)*84,-30+math.sin(a)*84) for a in np.linspace(0,2*pi,9)],13,6,CH,.8)
        brush(c,[(-4,36),(-26,96),(14,102)],11,CH,.9)
    Mh=14+74*talk; yb=190-26*sad*0
    if talk>.03:
        Q=shape(c,[(-118,yb-18+30*sad),(-50,yb-6-Mh*.25),(0,yb-4-Mh*.3),(50,yb-6-Mh*.25),(118,yb-18+30*sad),(60,yb+Mh*.7),(0,yb+Mh*.85),(-60,yb+Mh*.7)],(.04,.01,.02),9)
        with clip(c,Q): 
            for q in range(-4,5): brush(c,[(q*25-5,yb-60),(q*25+3,yb+10),(q*25-2,yb+100)],8,(.80,.16,.14),t0=1,t1=1)
    else: brush(c,[(-120,yb-20+30*sad),(0,yb+14-14*sad),(120,yb-20+30*sad)],13,CH,.95)
    for q in range(-4,5): X=q*28; Y=yb+12-abs(q)**1.6*3.4+30*sad*abs(q)/4-Mh*.22*(1-abs(q)/5); brush(c,[(X-2,Y-20),(X+2,Y),(X-2,Y+18)],8,(.56,.10,.10))
    if pins:
        for px,py,a,cc in((-128,-292,-.8,0),(-60,-384,-.3,1),(54,-388,.25,2),(132,-300,.8,0),(-166,40,-1.5,2),(170,20,1.5,1),(140,230,2.0,0),(-132,236,-2.0,1)): pin(c,px,py,a+.04*math.sin(t*3+px),62,((.85,.20,.16),(.95,.78,.25),(.90,.92,.94))[cc],1.25)
    c.restore()
# ---------- bodies
def pinch(c,x,y,s,rot=0,mir=1,skin=SKN):
    """finger and thumb holding something at (x,y); the hand lies to +x before rotation"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*mir); d=mix(skin,INK,.45)
    for y0 in(104,72): limb(c,[(210,y0-40),(128,y0-6),(176,y0+22)],38,32,skin,8)
    limb(c,[(200,64),(104,54),(6,12)],46,28,skin,8); Q=shape(c,[(164,-58),(240,-66),(308,-30),(316,60),(270,116),(206,110),(170,60)],skin,8)
    with clip(c,Q): poly(c,[(250,-80),(262,40),(200,130),(400,130),(400,-80)],SKD,.45)
    limb(c,[(210,-22),(112,-74),(2,-6)],46,26,skin,8); brush(c,[(108,-92),(124,-76),(118,-52)],5,d); ell(c,10,-14,9,6,(.95,.80,.70)); c.restore()
def fist(c,x,y,s,rot=0,mir=1,skin=SKN):
    """closed hand around something; the wrist is to +y before rotation"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s); d=mix(skin,INK,.45)
    Q=shape(c,[(-50,-66),(20,-84),(66,-56),(70,20),(48,92),(-34,92),(-58,30)],skin,8)
    for q in range(4): limb(c,[(40-q*3,-50+q*33),(-10,-56+q*33),(-54+q*4,-46+q*33)],36,31,skin,7)
    limb(c,[(46,50),(14,6),(-22,-16)],38,28,skin,8); brush(c,[(-28,-26),(-18,-10),(-24,0)],5,d); poly(c,[(30,-60),(66,-50),(70,20),(48,90),(20,90),(40,20)],SKD,.35); c.restore()
def drape(c,x,y,w,h,col,flip=1):
    Q=shape(c,[(x,y),(x+w,y),(x+w*(.98 if flip>0 else 1.02),y+h*.6),(x+w,y+h),(x+w*.66,y+h-8),(x+w*.33,y+h+6),(x,y+h-4),(x+w*.02,y+h*.5)],col,10,sp=False)
    with clip(c,Q): [brush(c,[(x+w*(i+.5)/5,y-10),(x+w*(i+.4)/5,y+h*.5),(x+w*(i+.6)/5,y+h+10)],11,mix(col,INK,.5),.7,t0=.7,t1=.9) for i in range(5)]
def lady(c,x,y,s,t,head,arms=(None,None)):
    """Nell, whole; y = feet"""
    c.save(); c.translate(x,y); c.scale(s,s); dr=(.24,.42,.44)
    for k in(-1,1): limb(c,[(k*46,-200),(k*48,-30)],50,40,SKN,8); shape(c,[(k*48-36,-30),(k*48+34,-30),(k*48+44,8),(k*48-42,8)],(.28,.14,.10),8)
    Q=shape(c,[(-70,-1000),(70,-1000),(150,-950),(150,-780),(104,-640),(170,-420),(226,-130),(0,-108),(-226,-130),(-170,-420),(-104,-640),(-150,-780),(-150,-950)],dr,11)
    with clip(c,Q): poly(c,[(-90,-880),(90,-880),(80,-640),(150,-200),(-150,-200),(-80,-640)],(.84,.80,.68)); poly(c,[(60,-1050),(70,-640),(110,-60),(400,-60),(400,-1050)],INK,.35); brush(c,[(-130,-640),(0,-630),(130,-640)],20,(.74,.70,.58),t0=1,t1=1); [brush(c,[(q*40,-600),(q*60,-400),(q*76,-150)],6,INK,.5) for q in(-2,-1,1,2)]
    for i,k in enumerate((-1,1)):
        P=arms[i] or [(k*140,-920),(k*196,-740),(k*150,-580)]; limb(c,P,72,52,dr,10); X,Y=P[-1]; an=math.atan2(X-P[-2][0],-(Y-P[-2][1])); hand(c,X+math.sin(an)*38,Y-math.cos(an)*38,.62,an,skin=SKN,mir=-k,ink=9,spread=.12)
    shape(c,[(-80,-1010),(0,-960),(80,-1010),(110,-950),(40,-900),(0,-930),(-40,-900),(-110,-950)],SHIRT,8); limb(c,[(0,-990),(0,-1040)],66,66,mix(SKN,SKD,.5),8); head(c,0,-1150,.42); c.restore()
def bust(c,x,y,s,kind='vest',tape=1,w=320):
    """shoulders under a head at (x,y)"""
    if kind=='suit':
        body(c,x,y+455*s,s*.95,CLO,'jacket',w); c.save(); c.translate(x,y+455*s); c.scale(s*.95,s*.95); shape(c,[(-84,-24),(0,46),(84,-24),(60,120),(0,420),(-60,120)],SHIRT,8); shape(c,[(-30,48),(30,48),(20,90),(34,330),(0,390),(-34,330),(-20,90)],(.45,.10,.12),8)
        for k in(-1,1): Q=shape(c,[(k*84,-36),(k*160,20),(k*190,170),(k*20,440),(k*60,120)],mix(CLO,(1,1,1),.10),9); dash(c,[(k*150,40),(k*172,160),(k*40,400)],9,5,(.55,.58,.66),.7)
        ell(c,0,500,18,18,INK); ell(c,0,498,12,12,(.35,.36,.42))
    elif kind=='vest':
        body(c,x,y+455*s,s*.95,SHIRT,'plain',w); c.save(); c.translate(x,y+455*s); c.scale(s*.95,s*.95)
        for k in(-1,1):
            Q=shape(c,[(k*100,14),(k*215,70),(k*262,260),(k*270,900),(k*8,900),(k*10,330)],WV,10)
            with clip(c,Q):
                for q in range(-8,14): brush(c,[(k*q*26,0),(k*q*26+4,400),(k*q*26,900)],4,(.72,.52,.26),.7,t0=1,t1=1)
                if k>0: poly(c,[(150,0),(200,300),(180,900),(500,900),(500,0)],INK,.45)
        for q in range(4): ell(c,2,400+q*110,15,15,INK); ell(c,0,398+q*110,10,10,OCH)
        shape(c,[(0,50),(70,20),(76,90),(0,64),(-76,90),(-70,20)],(.20,.40,.42),8)
    elif kind=='apron': # Nell
        body(c,x,y+440*s,s*.90,(.24,.42,.44),'plain',290); c.save(); c.translate(x,y+440*s); c.scale(s*.9,s*.9); shape(c,[(-90,-20),(0,50),(90,-20),(140,50),(50,120),(0,80),(-50,120),(-140,50)],SHIRT,8); shape(c,[(-150,300),(0,280),(150,300),(190,900),(-190,900)],(.84,.80,.68),9); [brush(c,[(m*150,300),(m*170,160),(m*180,60)],30,(.84,.80,.68)) for m in(-1,1)]
    else: # Crewe
        body(c,x,y+455*s,s*.95,(.26,.24,.30),'jacket',w); c.save(); c.translate(x,y+455*s); c.scale(s*.95,s*.95); shape(c,[(-84,-24),(0,46),(84,-24),(50,150),(0,240),(-50,150)],SHIRT,8); shape(c,[(0,50),(70,20),(76,90),(0,64),(-76,90),(-70,20)],(.45,.10,.12),8)
    if tape: tapeline(c,[(-150,560),(-170,300),(-130,60),(-60,-10)],36); tapeline(c,[(60,-10),(130,60),(180,300),(150,680)],36)
    c.restore()
def man(c,x,y,s,t,head=None,suit=0,walk=0,arms=(None,None),hs=.44,skin=SKN,tp=0):
    """whole man, y = feet, about 1290 tall"""
    c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(t*9)*walk; pn=CLO if suit else (.20,.17,.20); slv=CLO if suit else SHIRT
    for k in(-1,1):
        limb(c,[(k*54,-590),(k*60+a*k*50,-310),(k*58+a*k*110,-30)],112,78,pn,10); X=k*58+a*k*110; shape(c,[(X-44,-34),(X+38,-34),(X+54+k*12,8),(X-52+k*12,8)],(.30,.15,.09) if not suit else INK,8)
    Q=shape(c,[(-80,-1010),(80,-1010),(185,-960),(196,-760),(160,-600),(170,-520),(0,-500),(-170,-520),(-160,-600),(-196,-760),(-185,-960)],slv if suit else WV,11)
    with clip(c,Q):
        poly(c,[(50,-1050),(90,-760),(70,-480),(400,-480),(400,-1050)],INK,.45)
        if suit: poly(c,[(-46,-1020),(46,-1020),(0,-780)],SHIRT,sp=False); poly(c,[(-12,-1000),(12,-1000),(14,-820),(0,-790),(-14,-820)],(.45,.10,.12)); [brush(c,[(k*46,-1012),(k*74,-900),(0,-760)],11,(.34,.36,.44)) for k in(-1,1)]; [ell(c,0,-730+q*60,8,8,(.5,.5,.58)) for q in range(3)]; brush(c,[(0,-770),(2,-640),(0,-500)],8)
        else: poly(c,[(-60,-1020),(60,-1020),(0,-860)],SHIRT,sp=False); brush(c,[(0,-860),(2,-700),(0,-500)],8); [ell(c,2,-810+q*66,9,9,OCH) for q in range(4)]
    for i,k in enumerate((-1,1)):
        P=arms[i] or [(k*168,-930),(k*236,-740),(k*214-a*k*60,-520)]
        limb(c,P,84,62,slv,10); X,Y=P[-1]; an=math.atan2(P[-1][0]-P[-2][0],-(P[-1][1]-P[-2][1])); hand(c,X+math.sin(an)*44,Y-math.cos(an)*44,.72,an,fl=1.0,skin=skin,mir=-k,ink=9,spread=.12)
    if not suit or tp: tapeline(c,[(-70,-700),(-88,-860),(-60,-990)],22); tapeline(c,[(60,-990),(90,-860),(74,-640)],22)
    limb(c,[(0,-1000),(0,-1050)],74,74,mix(skin,SKD,.5),8)
    if head: head(c,0,-1160,hs)
    c.restore()
def suit_hang(c,x,y,s,H=1000,arm=520,t=0,hook=1,col=CLO,sw=1):
    """black suit on a hanger; (x,y) = collar; H = total length"""
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(.008*math.sin(t*1.1)*sw); J=min(H*.46,520+H*.12); hi=mix(col,(.6,.7,.9),.16)
    if hook: brush(c,[(0,-20),(4,-70),(26,-92),(34,-66)],12,t0=.9); brush(c,[(-150,30),(0,-26),(150,30)],22,WOOD,t0=.6,t1=.6)
    for k in(-1,1): Q=shape(c,[(k*6,J-60),(k*128,J-70),(k*122,J+(H-J)*.5),(k*116,H),(k*18,H),(k*14,J+(H-J)*.4)],col,10); brush(c,[(k*66,J),(k*70,J+(H-J)*.5),(k*66,H-10)],6,hi,.9,t0=.6,t1=.8)
    for k in(-1,1):
        sx=6*math.sin(t*1.3+k); limb(c,[(k*150,70),(k*196+sx*.4,70+arm*.5),(k*188+sx,arm+40)],86,64,col,10); brush(c,[(k*170,110),(k*206+sx*.4,70+arm*.5),(k*200+sx,arm)],7,hi,.8); [ell(c,k*206+sx,arm-4-q*26,6,6,(.55,.55,.62)) for q in range(3)]
    Q=shape(c,[(-70,0),(70,0),(176,44),(184,J*.45),(160,J*.68),(178,J),(0,J+12),(-178,J),(-160,J*.68),(-184,J*.45),(-176,44)],col,11)
    with clip(c,Q): poly(c,[(60,-20),(100,J*.5),(80,J+40),(400,J+40),(400,-20)],INK,.5); brush(c,[(-165,60),(-170,J*.5),(-160,J)],12,hi,.8)
    poly(c,[(-50,2),(50,2),(0,J*.42)],(.05,.04,.07),sp=False)
    for k in(-1,1): shape(c,[(k*52,-8),(k*98,20),(k*110,90),(k*4,J*.44),(k*36,70)],mix(col,(1,1,1),.11),8); shape(c,[(k*78,J*.72),(k*146,J*.71),(k*146,J*.76),(k*78,J*.77)],mix(col,(1,1,1),.10),6)
    brush(c,[(0,J*.44),(3,J*.7),(0,J)],8); [(ell(c,12,J*(.50+.13*q),12,12,INK),ell(c,11,J*(.50+.13*q)-2,8,8,(.50,.50,.58))) for q in range(3)]; c.restore()
def form(c,x,y,s,t=0,sad=0,col=(.74,.66,.52),tape=0):
    """dress form, y = floor, about 1150 tall"""
    c.save(); c.translate(x,y); c.scale(s,s)
    for k in(-1,0,1): limb(c,[(0,-170),(k*70,-90),(k*120,-8)],20,16,WOOD,8); ell(c,k*120,-4,15,15,INK)
    limb(c,[(0,-160),(0,-330),(0,-500)],28,28,WOOD,8); d=56*sad
    Q=shape(c,[(-50,-1080+d*.5),(50,-1080+d*.5),(70,-1010+d*.6),(176,-940+d),(186,-860+d),(168,-740),(140,-620),(166,-470),(0,-446),(-166,-470),(-140,-620),(-168,-740),(-186,-860+d),(-176,-940+d),(-70,-1010+d*.6)],col,11)
    with clip(c,Q):
        poly(c,[(50,-1100),(90,-800),(70,-440),(400,-440),(400,-1100)],(.24,.14,.18),.55); hatch(c,60,-960,190,-460,17,-.8,6,INK,.45,ln=90); brush(c,[(0,-1080),(4,-760),(0,-440)],6,INK,.8,t0=1,t1=1)
        for k in(-1,1): brush(c,[(k*60,-1000),(k*100,-760),(k*66,-450)],5,INK,.6); dash(c,[(k*130,-930+d),(k*150,-820+d),(k*140,-720)],7,6)
        brush(c,[(-170,-616),(0,-600),(170,-616)],6,INK,.7)
    for k in(-1,1): ell(c,k*176,-890+d,24,46,INK); ell(c,k*176,-890+d,16,37,mix(col,INK,.35))
    shape(c,[(-50,-1092+d*.5),(0,-1108+d*.5),(50,-1092+d*.5),(44,-1066+d*.5),(-44,-1066+d*.5)],WOOD,8); ell(c,0,-1122+d*.5,20,20,INK); ell(c,0,-1122+d*.5,13,13,OCH)
    if tape: tapeline(c,[(-66,-640),(-86,-860+d),(-56,-1030+d*.6)],22); tapeline(c,[(56,-1030+d*.6),(90,-860+d),(72,-560)],22)
    c.restore()
def zig(c,P,w,t,n=6,col=MUS,ink=8):
    """folded cloth limb: overlapping pleats along P"""
    Q=spl(P,False,12); L=len(Q); I=np.linspace(0,L-1,n+1).astype(int); limb(c,P,w*.82,w*.7,mix(MUS,INK,.3),ink)
    for j in range(n):
        a,b=Q[I[j]],Q[I[j+1]]; d=(b-a)/(np.hypot(*(b-a))+1e-6); m=np.array([-d[1],d[0]]); k=1 if j%2 else -1; ww=w*(1-.25*j/n)
        shape(c,[a-m*ww*.62-d*6,a+m*ww*.5+d*10*k,b+m*ww*.60+d*12,b-m*ww*.5-d*6*k],mix(MUS,MUD,.55*(j%2)),ink*.85,sp=False); brush(c,[a+m*ww*.42,(a+b)/2+m*ww*.2,b+m*ww*.44],5,INK,.5)
def lhand(c,x,y,s,a,t=0,fl=1.9,mir=1,spread=.16): hand(c,x,y,s,a,fl=fl,skin=mix(MUS,PALE,.4),mir=mir,ink=8,spread=spread)
def folded(c,x,y,s,t,talk=0,rot=0,arm=None,head=1,br=0,hx=0):
    """The Customer, folded to the height of a man. y = feet, ~1300 tall"""
    c.save(); c.translate(x,y); c.scale(s,s); b=math.sin(t*1.8)*6
    for k in(-1,1):
        zig(c,[(k*50,-480),(k*120,-360),(k*40,-250),(k*110,-150),(k*58,-30)],104,t,7)
        Q=shape(c,[(k*58-32,-46),(k*58+30,-46),(k*58+48,0),(k*70+46,20),(k*70-46,20),(k*58-44,0)],mix(MUS,PALE,.4),8); [brush(c,[(k*70-30+q*18,2),(k*70-29+q*18,10),(k*70-30+q*18,20)],4) for q in range(4)]
    for k in(-1,1):
        if arm and arm[0]==k: zig(c,arm[1],92,t,9); X,Y=arm[1][-1]; an=math.atan2(X-arm[1][-2][0],-(Y-arm[1][-2][1])); lhand(c,X+math.sin(an)*44,Y-math.cos(an)*44,.85,an,t,2.1,-k)
        else: zig(c,[(k*150,-960),(k*290,-850),(k*160,-760),(k*300,-650),(k*180,-560),(k*250,-470)],90,t,9); lhand(c,k*252,-430,.8,pi,t,2.1,k,.07)
    N=11
    for j in range(N): # pleated trunk
        y0=-470-j*50; w=[150,168,158,172,160,178,166,186,176,190,150][j]+(b if j>4 else 0); o=(14 if j%2 else -14); q=14 if j%2 else -16
        shape(c,[(-w+o,y0+q),(0,y0+6),(w+o,y0-q),(w*.96-o,y0-62-q*.4),(0,y0-58),(-w*.96-o,y0-62+q*.4)],mix(MUS,MUD,.65 if j%2 else .10),9); brush(c,[(-w*.8+o,y0-30),(0,y0-22),(w*.8+o,y0-34)],6,INK,.5); hatch(c,w*.3,y0-56,w*.95,y0,15,-.8,5,INK,.45,ln=50,seed=j+1)
        k=1 if j%2 else -1; pin(c,k*(w-16)+o,y0-26,k*(1.2+.1*math.sin(t*2+j)),58,((.85,.20,.16),(.95,.78,.25),(.90,.92,.94))[j%3],1.1)
    zig(c,[(0,-1000),(26+hx*.5,-1040),(-10+hx,-1090)],110,t,3)
    if head: chead(c,hx,-1210,.47,t,rot+.03*math.sin(t*1.1),talk)
    c.restore()
# ---------- the shop
def door_(c,x,y,w,h,t,sky='night',bell=0,open_=0,snow=1):
    shape(c,[(x-26,y-26),(x+w+26,y-26),(x+w+26,y+h),(x-26,y+h)],mix(WOOD,INK,.25),12,sp=False); K={'night':((.04,.08,.16),(.18,.30,.42)),'day':((.72,.84,.90),(.90,.90,.84)),'spring':((.62,.82,.92),(.96,.90,.76))}[sky]
    if open_: 
        Q=quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],lin(0,y,0,y+h,(0,K[0]),(1,K[1])),9)
        with clip(c,Q): snowfall(c,t,24,.9,3,x-20,x+w+20,y,y+h); poly(c,[(x-20,y+h-46),(x+w*.5,y+h-62),(x+w+20,y+h-40),(x+w+20,y+h+20),(x-20,y+h+20)],SNOW)
        quad(c,[(x-10,y),(x-110,y-26),(x-110,y+h+40),(x-10,y+h)],(.26,.34,.30),10)
    else:
        quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(.26,.34,.30),9); Q=quad(c,[(x+36,y+44),(x+w-36,y+44),(x+w-36,y+h*.56),(x+36,y+h*.56)],lin(0,y,0,y+h*.6,(0,K[0]),(1,K[1])),9)
        with clip(c,Q):
            if snow: snowfall(c,t,16,.8,4,x,x+w,y,y+h*.6)
        quad(c,[(x+40,y+h*.64),(x+w-40,y+h*.64),(x+w-40,y+h*.93),(x+40,y+h*.93)],(.20,.27,.25),7); ell(c,x+w-20,y+h*.60,12,15,INK); ell(c,x+w-20,y+h*.60,8,11,OCH)
    bellx(c,x+w*.5,y-34,1,bell)
def bellx(c,x,y,s,sw=0):
    c.save(); c.translate(x,y); c.scale(s,s); brush(c,[(-60,-40),(0,-62),(8,-20)],13,INK,t0=1,t1=1); c.translate(8,-22); c.rotate(sw); brush(c,[(0,0),(1,10),(0,22)],8,t0=1,t1=1); ell(c,0,74,11,13,INK); ell(c,0,73,7,9,(.5,.36,.16)); Q=shape(c,[(0,14),(22,24),(30,50),(46,68),(0,74),(-46,68),(-30,50),(-22,24)],OCH,9); brush(c,[(-16,30),(-22,50),(-32,62)],7,(1,.94,.68),.9); c.restore()
def curtain(c,x,y,w,h,t,op=0,press=None,breathe=1,inside=None):
    Q=quad(c,[(x,y),(x+w,y),(x+w,y+h+30),(x,y+h+30)],(.03,.02,.03),10)
    with clip(c,Q):
        if inside: inside()
    n=9; W_=w*(1-.74*op); b=3*math.sin(t*1.8)*breathe
    Q=shape(c,[(x-8,y-6)]+[(x+W_*i/8,y-6+4*(i%2)) for i in range(1,9)]+[(x+W_+b,y+h*.5),(x+W_,y+h)]+[(x+W_*i/8,y+h+(10 if i%2 else -4)) for i in range(7,-1,-1)]+[(x-8+b,y+h*.5)],CUR,11,sp=False)
    with clip(c,Q):
        for i in range(n+1): X=x+W_*i/n; brush(c,[(X,y-20),(X+6*math.sin(i*2+t*.7)+b,y+h*.5),(X+4,y+h+20)],W_*.05,(.24,.05,.08),.85,t0=.7,t1=1); brush(c,[(X+W_*.045,y-20),(X+W_*.045+b,y+h*.5),(X+W_*.05,y+h+20)],W_*.03,(.76,.28,.22),.7,t0=.7,t1=1)
        if press: press()
    brush(c,[(x-50,y-20),(x+w/2,y-22),(x+w+50,y-20)],24,INK,t0=1,t1=1,pw=.05); brush(c,[(x-48,y-21),(x+w/2,y-23),(x+w+48,y-21)],13,OCH,t0=1,t1=1,pw=.05); [ell(c,x-50+q*(w+100),y-20,17,17,OCH) for q in(0,1)]
    for i in range(7): X=x+W_*(i+.5)/7; c.new_path(); c.arc(X,y-16,13,0,2*pi); c.set_line_width(7); c.set_source_rgb(*INK); c.stroke()
def mirror(c,x,y,w,h,inside=None):
    Q=shape(c,[(x-28,y+20),(x+w*.25,y-34),(x+w*.5,y-52),(x+w*.75,y-34),(x+w+28,y+20),(x+w+28,y+h+26),(x-28,y+h+26)],OCH,12,sp=False); Q=shape(c,[(x,y+30),(x+w*.27,y-8),(x+w*.5,y-20),(x+w*.73,y-8),(x+w,y+30),(x+w,y+h),(x,y+h)],lin(x,y,x+w,y+h,(0,(.30,.40,.46)),(1,(.14,.20,.26))),9,sp=False)
    with clip(c,Q):
        if inside: inside()
        for q in(0,1): poly(c,[(x+w*(.05+q*.16),y+h*.62),(x+w*(.11+q*.16),y+h*.62),(x+w*(.66+q*.16),y-20),(x+w*(.60+q*.16),y-20)],(1,1,1),.10,sp=False)
def bolts(c,x,y,w,h):
    shape(c,[(x-16,y-16),(x+w+16,y-16),(x+w+16,y+h+16),(x-16,y+h+16)],WOOD,11,sp=False); quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(.13,.08,.09),7); r=np.random.RandomState(4); CO=[(.55,.16,.16),(.20,.42,.44),(.80,.58,.26),(.30,.32,.44),(.74,.66,.52),(.34,.20,.30),(.24,.36,.26),(.12,.13,.18)]
    for j in range(4):
        y0=y+h*(j+1)/4; X=x+8
        while X<x+w-34: 
            ww=r.uniform(30,46); hh=h/4*r.uniform(.66,.86); col=CO[r.randint(8)]; shape(c,[(X,y0-hh),(X+ww,y0-hh),(X+ww,y0-8),(X,y0-8)],col,6,sp=False); ell(c,X+ww/2,y0-hh*.5,ww*.28,ww*.28,mix(col,INK,.5)); ell(c,X+ww/2,y0-hh*.5,ww*.14,ww*.14,(.84,.76,.6)); X+=ww+5
        brush(c,[(x,y0-2),(x+w/2,y0),(x+w,y0-2)],15,mix(WOOD,(1,.8,.5),.15),t0=1,t1=1,pw=.05)
def olamp(c,x,y,s,on=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); shape(c,[(-46,0),(46,0),(34,-30),(54,-62),(0,-84),(-54,-62),(-34,-30)],OCH,9)
    Q=shape(c,[(-26,-84),(26,-84),(48,-130),(24,-196),(22,-250),(-22,-250),(-24,-196),(-48,-130)],(1,.86,.52) if on else (.24,.28,.32),8); brush(c,[(-26,-120),(-22,-180),(-12,-220)],7,(1,1,.9),.8)
    if on: shape(c,[(0,-92),(15,-116),(4+4*math.sin(t*11),-166),(-13,-116)],(1,.98,.84),0)
    c.restore()
    if on: gl(c,x,y-130*s,(470+14*math.sin(t*10)+8*math.sin(t*17))*s,(1,.74,.34),.62)
def boards(c,y0=860,y1=1500,col=(.34,.20,.15)):
    Q=quad(c,[(-900,y0),(2900,y0),(2900,y1),(-900,y1)],lin(0,y0,0,y1,(0,mix(col,INK,.35)),(1,col)),10)
    with clip(c,Q):
        for i in range(-16,17): brush(c,[(960+i*130,y0),(960+i*130*1.5,(y0+y1)/2),(960+i*130*2.1,y1)],8,INK,.75,t0=.6,t1=1)
        r=np.random.RandomState(6)
        for i in range(26): X=r.uniform(-700,2700); Y=y0+20+(y1-y0)*r.rand()**1.3; brush(c,[(X,Y),(X+60,Y+3),(X+r.uniform(80,200),Y)],6,mix(col,(1,.7,.4),.25),.6)
def wallp(c,y1=880,col=AUB):
    rect(c,-900,-500,3900,y1+500,lin(0,-200,0,y1,(0,mix(col,INK,.5)),(.6,col),(1,mix(col,INK,.25))))
    for i in range(-10,34):
        X=i*96; brush(c,[(X,-400),(X+2,200),(X,y1)],6,mix(col,(1,.7,.5),.22),.55,t0=1,t1=1)
        for j in range(8): Y=-60+j*112+(i%2)*56; shape(c,[(X+48,Y-20),(X+60,Y),(X+48,Y+20),(X+36,Y)],mix(col,(1,.7,.5),.20),0)
def shop(c,t,sky='night',lampon=1,win=None,person=None,front_=None,cur=0,press=None,inside=None,mir=None,bell=0,dopen=0,snow=1,forms=1,counter=1,papers=0,feet=0,sad=0,table=None):
    wallp(c); shape(c,[(-900,690),(2900,690),(2900,884),(-900,884)],mix(WOOD,INK,.35),11,sp=False); [quad(c,[(i*170+14,722),(i*170+156,722),(i*170+156,850),(i*170+14,850)],mix(WOOD,INK,.15),6) for i in range(-5,17)]; boards(c)
    door_(c,80,270,250,604,t,sky,bell,dopen,snow)
    # shop window seen from inside
    shape(c,[(420,180),(900,180),(900,742),(420,742)],mix(WOOD,INK,.2),12,sp=False); K={'night':((.04,.08,.16),(.20,.32,.44)),'day':((.72,.84,.90),(.90,.90,.84)),'spring':((.62,.82,.92),(.96,.90,.76))}[sky]; Q=quad(c,[(446,206),(874,206),(874,700),(446,700)],lin(0,200,0,700,(0,K[0]),(1,K[1])),9)
    with clip(c,Q):
        r=np.random.RandomState(8)
        for i in range(4): hx=430+i*120; hh=r.uniform(150,280); poly(c,[(hx,720),(hx,720-hh),(hx+60,660-hh),(hx+120,720-hh),(hx+120,720)],mix(K[1],INK,.55 if sky=='night' else .22),sp=False)
        if sky=='night': ell(c,700,300,44,44,(.95,.92,.74)); gl(c,700,300,200,(.9,.9,.7),.35)
        if snow: snowfall(c,t,26,.85,5,430,890,190,720)
    if win: win()
    for X in(588,732): brush(c,[(X,206),(X+1,450),(X,700)],11,mix(WOOD,INK,.35),t0=1,t1=1)
    brush(c,[(446,420),(660,421),(874,420)],11,mix(WOOD,INK,.35),t0=1,t1=1); c.save(); c.translate(660,300); c.scale(-1,1); txt(c,'T. WREN',0,0,76,OCH,FELL,a=.75); txt(c,'TAILOR',0,66,46,OCH,FELL,a=.75); c.restore()
    bolts(c,980,210,330,440)
    mirror(c,1396,250,150,600,mir); feet and bare(c,1775,872,.5,t); curtain(c,1630,230,290,590,t,cur,press,1,inside)
    if forms: form(c,2060,930,.66,t); form(c,1350,900,.60,t,col=(.56,.46,.44))
    if person: person()
    if counter:
        Q=shape(c,[(960,720),(1700,720),(1680,1130),(980,1130)],(.44,.25,.15),13,sp=False)
        with clip(c,Q): 
            for i in range(4): quad(c,[(1006+i*170,770),(1156+i*170,770),(1156+i*170,860),(1006+i*170,860)],(.36,.19,.12),8); ell(c,1081+i*170,815,13,13,INK); ell(c,1081+i*170,815,9,9,OCH)
            poly(c,[(1420,700),(1720,700),(1720,1150),(1480,1150)],INK,.38)
        shape(c,[(926,690),(1734,690),(1734,738),(926,738)],(.60,.37,.20),12,sp=False)
        if table: table()
        else: shape(c,[(1180,690),(1200,660),(1380,654),(1420,690)],(.20,.42,.44),9); brush(c,[(1210,676),(1300,668),(1390,676)],7,INK,.6); shears(c,1120,676,.34,1.45,.25)
        olamp(c,1590,690,.78,lampon,t)
        if papers: [paper(c,1020+q*26,676-q*3,120,20,.05*q) for q in range(3)]
    if front_: front_()
def bare(c,x,y,s,t,curl=0,long_=1.,gap=1.):
    """two bare feet seen from the front"""
    c.save(); c.translate(x,y); c.scale(s,s); sk=mix(MUS,PALE,.45)
    for k in(-1,1):
        X=k*92*gap; limb(c,[(X,-420),(X+k*4,-240),(X,-90)],78,66,sk,9); Q=shape(c,[(X-40,-130),(X+40,-130),(X+62,-20),(X+66+k*10,40*long_),(X-58+k*10,40*long_),(X-58,-20)],sk,10)
        with clip(c,Q): poly(c,[(X+10,-160),(X+30,80),(X+120,80),(X+120,-160)],MUD,.6); [brush(c,[(X-30+q*18,-70),(X-36+q*21+k*4,-20),(X-40+q*24+k*6,20)],5,INK,.45) for q in range(4)]
        for y0 in(-330,-260,-190): dash(c,[(X-44,y0),(X,y0+12),(X+44,y0)],6,7,(.42,.16,.14))
        for q in range(5): a=X+k*8+(q-2)*27; w=(22 if q*k==(0 if k>0 else -0) else 15); L=(34+6*math.sin(t*3+q)*curl)*long_; limb(c,[(a*1.0,26*long_),(a+2,26*long_+L*.5),(a+4*curl,26*long_+L)],26-q*(2 if k>0 else 0),20,sk,7); ell(c,a+1,26*long_+L+3,7,8,(.56,.50,.46))
    c.restore()
def shears(c,x,y,s,rot=0,op=.3,ink=9):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    for k in(-1,1):
        c.save(); c.rotate(k*op); Q=shape(c,[(-14*k,20),(20*k,10),(26*k,-120),(4*k,-420),(-12*k,-200)],(.66,.74,.78),ink); brush(c,[(6*k,-10),(10*k,-180),(2*k,-390)],8,(.95,.98,1),.8)
        for w,cc in((52,INK),(34,(.14,.13,.17))): c.save(); c.translate(-46*k,170); c.rotate(.25*k); c.scale(1,1.55); c.new_path(); c.arc(0,0,58,0,2*pi); c.restore(); c.set_line_width(w); c.set_source_rgb(*cc); c.stroke()
        limb(c,[(0,10),(-16*k,60),(-24*k,96)],34,34,(.14,.13,.17),ink); c.restore()
    ell(c,0,10,22,22,INK); ell(c,0,10,14,14,OCH); c.restore()
def tabletop(c,t,y=360):
    """looking down at the work table"""
    rect(c,-500,-400,3000,y+420,mix(AUB,INK,.55)); quad(c,[(-500,y),(2500,y),(2500,1700),(-500,1700)],(.46,.27,.16),13); r=np.random.RandomState(3)
    for i in range(34): x,yy=r.uniform(-300,2100),r.uniform(y+20,1250); l=r.uniform(120,460); brush(c,[(x,yy),(x+l/2,yy+r.uniform(-6,6)),(x+l,yy)],6,(.28,.14,.09),.8)
    brush(c,[(-500,y+14),(960,y+10),(2500,y+14)],9,(.90,.62,.34),.6,t0=1,t1=1)
def letter(c,t,lines,k,x=960,y=560,w=1120,h=860,rot=-.02,size=112,lh=128,font=LET,col=(.05,.05,.09),x0=None,y0=None,pc=(.88,.84,.72)):
    """k = how much is written"""
    c.save(); c.translate(x,y); c.rotate(rot); c.translate(-x,-y); paper(c,x,y,w,h,0,pc); c.select_font_face(font); c.set_font_size(size); n=sum(len(l) for l in lines); q=int(n*cl(k)+.5); X=x0 or x-w/2+90; mw=max([c.text_extents(l)[4] for l in lines]+[1]); mw>w-170 and c.set_font_size(size*(w-170)/mw); Y=y0 or y-h/2+lh+40
    for i,l in enumerate(lines):
        if q<=0: break
        c.move_to(X,Y+i*lh); c.text_path(l[:q]); c.set_source_rgb(*col); c.set_line_width(2.6); c.stroke_preserve(); c.fill(); q-=len(l)
    c.restore()
# ---------- outside
def house(c,x,w,h,col,roof,lit,sky,t,base=900,seed=0,chim=1):
    Q=shape(c,[(x,base-h),(x+w,base-h+10),(x+w-6,base),(x+4,base)],col,12,sp=False); r=np.random.RandomState(seed)
    with clip(c,Q): poly(c,[(x+w*.7,base-h),(x+w,base-h),(x+w,base),(x+w*.78,base)],INK,.35); [brush(c,[(x+r.uniform(0,w),base-r.uniform(0,h)),(x+r.uniform(0,w),base-r.uniform(0,h)),(x+r.uniform(0,w),base-r.uniform(0,h))],0,INK) for _ in range(0)]
    if chim: shape(c,[(x+w*.7,base-h-190),(x+w*.84,base-h-190),(x+w*.84,base-h-40),(x+w*.7,base-h-40)],mix(col,INK,.3),9,sp=False)
    shape(c,[(x-34,base-h+20),(x+w*.46,base-h-190),(x+w*.54,base-h-190),(x+w+34,base-h+24)],roof,12,sp=False)
def pane(c,x,y,w,h,on,sky,t=0):
    quad(c,[(x-10,y-10),(x+w+10,y-10),(x+w+10,y+h+10),(x-10,y+h+10)],mix(WOOD,INK,.1),8); quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(1,.80,.42) if on else ((.08,.13,.20) if sky=='night' else (.42,.56,.62)),7); brush(c,[(x+w/2,y),(x+w/2+1,y+h/2),(x+w/2,y+h)],7,t0=1,t1=1); brush(c,[(x,y+h*.5),(x+w/2,y+h*.5),(x+w,y+h*.5)],7,t0=1,t1=1)
    if on: gl(c,x+w/2,y+h/2,w*1.5,(1,.74,.34),.45)
def street(c,t,sky='night',snow=0,inwin=None,lit=1,bed=0,prints_=0,fall=0,bell=0):
    if sky=='night': rect(c,-700,-700,3400,2400,lin(0,-300,0,900,(0,(.03,.05,.12)),(1,(.22,.30,.42)))); ell(c,1500,60,80,80,(.95,.92,.76)); gl(c,1500,60,420,(.95,.9,.7),.4)
    elif sky=='day': rect(c,-700,-700,3400,2400,lin(0,-300,0,900,(0,(.56,.68,.76)),(1,(.86,.88,.84))))
    else: rect(c,-700,-700,3400,2400,lin(0,-300,0,900,(0,(.42,.70,.86)),(1,(.98,.90,.74))))
    dk=.62 if sky=='night' else .12; f=lambda a:mix(a,(.10,.15,.24) if sky=='night' else (.8,.85,.85),dk); rf=SNOW if snow else f((.34,.20,.22)); rf=mix(rf,(.2,.3,.45),.45) if snow and sky=='night' else rf
    for i,(x,w,h,cc) in enumerate(((-640,330,560,(.52,.40,.34)),(-300,300,700,(.40,.46,.44)),(10,330,610,(.58,.44,.30)),(1370,330,640,(.44,.38,.46)),(1710,300,540,(.56,.42,.34)),(2020,340,690,(.40,.46,.44)))):
        house(c,x,w,h,f(cc),rf,0,sky,t,seed=i); [pane(c,x+50+q*(w-170),900-h+70+j*190,76,104,sky=='night' and (i*3+q*2+j)%7==0,sky,t) for q in(0,1) for j in range(2)]; shape(c,[(x+w*.36,740),(x+w*.64,740),(x+w*.64,900),(x+w*.36,900)],f((.30,.20,.16)),9,sp=False)
    # the shop
    house(c,380,960,800,f((.50,.22,.22)) if sky=='night' else (.58,.28,.26),rf,0,sky,t); pane(c,560,170,130,170,bed,sky,t); pane(c,1010,170,130,170,0,sky,t)
    if snow: [shape(c,[(X-20,352),(X+75,340),(X+160,352),(X+150,368),(X-10,368)],SNOW,7) for X in(552,1002)]
    wc=(.13,.24,.24); shape(c,[(430,440),(1290,440),(1290,900),(430,900)],wc,12,sp=False); shape(c,[(400,408),(1320,408),(1306,506),(414,506)],mix(wc,(1,1,1),.06),12,sp=False); txt(c,'T. WREN  -  TAILOR',860,456,72,OCH,FELL)
    Q=quad(c,[(480,540),(960,540),(960,830),(480,830)],(1,.78,.42) if lit else (.07,.10,.16) if sky=='night' else (.34,.42,.46),10)
    with clip(c,Q):
        if lit: poly(c,[(480,830),(960,830),(960,740),(480,750)],(.66,.40,.20),sp=False)
        if inwin: inwin()
    for X in(640,800): brush(c,[(X,540),(X+1,690),(X,830)],9,wc,t0=1,t1=1)
    shape(c,[(1030,540),(1230,540),(1230,900),(1030,900)],(.30,.38,.33) ,10,sp=False); quad(c,[(1062,572),(1198,572),(1198,740),(1062,740)],(1,.78,.42) if lit else (.08,.12,.18),8); ell(c,1206,770,9,11,OCH); bellx(c,1128,536,.62,bell)
    if lit: gl(c,720,690,520,(1,.70,.30),.55); gl(c,1130,650,260,(1,.70,.30),.4)
    gc=(SNOW if sky!='night' else (.46,.58,.74)) if snow else ((.16,.17,.24) if sky=='night' else (.56,.50,.44)); Q=quad(c,[(-700,896),(2700,896),(2700,1700),(-700,1700)],gc,11)
    with clip(c,Q):
        if not snow:
            for j in range(7):
                for i in range(-16,36): y=910+j**1.5*30; w=60+j*16; X=i*w*1.06+(j%2)*w/2; brush(c,[(X,y+14),(X+w*.5,y+4),(X+w*.92,y+14)],6,INK,.5)
            if lit: poly(c,[(480,896),(960,896),(1180,1300),(300,1300)],(1,.70,.34),.22)
        else:
            for j in range(9): brush(c,[(-300+j*290,960+30*(j%3)),(-130+j*290,944+30*(j%3)),(60+j*290,962+30*(j%3))],9,mix(gc,INK,.35),.5)
        if prints_: prints_()
    # street lamp
    limb(c,[(240,1000),(242,700),(240,420)],22,16,(.10,.11,.15),8); shape(c,[(200,330),(280,330),(268,424),(212,424)],(1,.84,.50) if sky=='night' else (.7,.78,.8),9,sp=False); shape(c,[(186,334),(240,286),(294,334)],(.10,.11,.15),8,sp=False)
    if sky=='night': gl(c,240,380,360,(1,.78,.40),.6)
    if fall: snowfall(c,t,100)
def foot(c,x,y,L,w,rot=0,mir=1,col=(.30,.42,.60),a=1):
    """print in the snow, pointing to -y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(mir,1)
    P=[(-w*.34,L*.5),(0,L*.54),(w*.34,L*.48),(w*.26,L*.1),(w*.50,-L*.28),(w*.1,-L*.38),(-w*.46,-L*.30),(-w*.30,0)]
    poly(c,[(p[0]+4,p[1]+7) for p in P],(1,1,1),.8*a); poly(c,P,col,a); poly(c,[(p[0]*.72+w*.06,p[1]*.84+L*.03) for p in P],mix(col,INK,.45),.75*a)
    for q in range(5): qx=-w*.42+q*w*.22; qy=-L*(.47-.016*q*q+.02*q); rr=w*(.14-.014*q); ell(c,qx,qy,rr,rr*2.1,col,a); ell(c,qx+1,qy+2,rr*.6,rr*1.5,mix(col,INK,.45),.7*a)
    c.restore()
