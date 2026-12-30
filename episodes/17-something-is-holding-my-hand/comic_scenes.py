from common import *
RED=(.62,.17,.13); RDK=(.27,.06,.08); RHI=(.84,.34,.22); SK=(.88,.66,.52); GRY=(.70,.76,.68); FUR=(.90,.82,.62); IV=(.95,.88,.66); GUM=(.34,.06,.09); TW=(.16,.33,.34); TD=(.07,.15,.18)
def nite(c,a=.5): full(c,(.42,.58,.68),MUL,a)
def glow(c,x,y,r,col=(1,.75,.35),a=.6): ell(c,x,y,r,r,rad(x,y,r,(0,(*col,a)),(1,(*col,0))))
# ---------- the coat
def gfinger(c,P,w,nail=1):
    """one long grey finger along P with knuckles and a dark nail"""
    limb(c,P,w,w*.62,GRY,8); Q=spl(P,False,8); n=len(Q)
    brush(c,[(p[0]+w*.20,p[1]+w*.16) for p in P],w*.34,(.30,.38,.37),.7)
    for f in(.36,.68):
        i=int(n*f); d=Q[min(i+1,n-1)]-Q[i-1]; d=d/(np.hypot(*d)+1e-6); m=np.array([-d[1],d[0]])
        for k in(-1,0,1): q=Q[i]+d*k*w*.17; r=w*(.36-.08*abs(k)); brush(c,[tuple(q-m*r),tuple(q+d*w*.08),tuple(q+m*r)],w*.095,INK,.75)
    if nail:
        d=Q[-1]-Q[-4]; a=math.atan2(d[1],d[0])+pi/2; c.save(); c.translate(*Q[-1]); c.rotate(a); s=w/60; shape(c,[(-15*s,18*s),(-17*s,-16*s),(0,-58*s),(17*s,-16*s),(15*s,18*s)],(.24,.20,.20),6); brush(c,[(-6*s,10*s),(-5*s,-25*s)],6*s,(.75,.75,.65),.8); c.restore()
def ghand(c,x,y,s,rot=0,mir=1,t=0,curl=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s)
    for i,(bx,by,a,L) in enumerate([(-44,-30,-.42,190),(-16,-46,-.14,235),(16,-46,.12,225),(44,-30,.40,185)]):
        a2=a+curl+.10*math.sin(t*4+i); p=(bx+math.sin(a)*L*.5,by-math.cos(a)*L*.5); gfinger(c,[(bx*.8,by+30),p,(p[0]+math.sin(a2)*L*.5,p[1]-math.cos(a2)*L*.5)],36)
    gfinger(c,[(-34,36),(-96,-8),(-112,-88)],38)
    Q=shape(c,[(-58,-44),(0,-60),(58,-42),(56,20),(34,80),(-34,80),(-60,22)],GRY,8)
    with clip(c,Q): poly(c,[(14,-70),(80,-70),(80,100),(4,100)],(.30,.38,.37),.6)
    for k in(-26,0,26): brush(c,[(k,-34),(k*.7,10),(k*.5,56)],5,INK,.5)
    c.restore()
def sleeve(c,P,w0,w1,h=None,hs=1.,t=0,mir=1,curl=0.):
    """red sleeve along P; h = add the grey hand, turned with the end of the sleeve"""
    d=(P[-1][0]-P[-2][0],P[-1][1]-P[-2][1]); a=math.atan2(d[1],d[0])+pi/2; n=math.hypot(*d); e=(P[-1][0]+d[0]/n*w1*.85,P[-1][1]+d[1]/n*w1*.85)
    if h: limb(c,[P[-1],((P[-1][0]+e[0])/2,(P[-1][1]+e[1])/2),e],58*hs,58*hs,GRY,8); ghand(c,e[0]+d[0]/n*40*hs,e[1]+d[1]/n*40*hs,hs,a,mir,t,curl)
    limb(c,P,w0,w1,RED,10); brush(c,[(p[0]+w0*.20,p[1]+w0*.10) for p in P],w0*.42,RDK,.75); brush(c,[(p[0]-w0*.28,p[1]-w0*.06) for p in P],w0*.12,RHI,.7)
    c.save(); c.translate(*P[-1]); c.rotate(a); Q=shape(c,[(-w1*.62,-w1*.30),(0,-w1*.38),(w1*.62,-w1*.30),(w1*.60,w1*.22),(0,w1*.14),(-w1*.60,w1*.22)],FUR,8)
    with clip(c,Q): poly(c,[(w1*.1,-w1),(w1,-w1),(w1,w1),(w1*.2,w1)],(.45,.32,.24),.6)
    c.restore()
def opening(op=0):
    return [(-205,-260-60*op),(0,-345-90*op),(205,-260-60*op),(290,-60),(292,150),(215,330),(0,420),(-215,330),(-292,150),(-290,-60)]
def coatbody(c,H_,t,btn=0,pk=1):
    Q=shape(c,[(-120,330),(120,330),(330,395),(410,560),(450,900),(520,H_),(260,H_+26),(0,H_),(-260,H_+26),(-520,H_),(-450,900),(-410,560),(-330,395)],RED,12)
    with clip(c,Q):
        poly(c,[(110,300),(170,700),(140,1100),(200,H_+60),(700,H_+60),(700,300)],RDK,.7); hatch(c,120,430,330,H_,22,-.8,7,INK,.5,ln=110)
        brush(c,[(-380,560),(-420,900),(-470,H_)],22,RHI,.6)
        for k in(-1,1): brush(c,[(k*250,440),(k*205,640),(k*270,900)],10); brush(c,[(k*150,H_-300),(k*190,H_-100),(k*170,H_)],10,INK,.7)
        brush(c,[(0,420),(8,800),(0,H_)],11,t0=1,t1=1)
    if pk:
        for k in(-1,1):
            shape(c,[(k*130,860),(k*340,840),(k*352,1090),(k*240,1130),(k*138,1100)],mix(RED,INK,.14),9); brush(c,[(k*130,880),(k*238,872),(k*342,860)],15,INK)
    for i in range(3):
        y=560+i*165
        if btn>0: eye(c,-4,y,52,40,(.5*math.sin(t*3+i),.1),15,blink=1-ease(btn*1.6-i*.25),glow=(.96,.88,.55))
        else: ell(c,0,y,40,40,INK); ell(c,-3,y-3,31,31,(.80,.60,.26)); ell(c,-12,y-3,6,6,INK); ell(c,8,y-3,6,6,INK); brush(c,[(-24,y-16),(-6,y-28),(12,y-25)],7,(1,.92,.6))
def hoodback(c,op=0,eyes=0.,t=0):
    u=110*op
    Q=shape(c,[(-400,330),(-425,60),(-385,-260),(-270,-500-u*.7),(-110,-610-u),(0,-628-u),(110,-610-u),(270,-500-u*.7),(385,-260),(425,60),(400,330),(270,480),(0,540),(-270,480)],RED,13)
    with clip(c,Q):
        poly(c,[(150,-800),(230,-420),(300,-100),(310,600),(700,600),(700,-800)],RDK,.7); hatch(c,230,-420,400,360,20,-.8,7,INK,.5,ln=90); brush(c,[(-350,-200),(-240,-460-u*.6),(-90,-575-u)],26,RHI,.7); brush(c,[(0,-630-u),(6,-500-u),(0,-380-u)],8,INK,.7)
    for k in(-1,1):
        X,Y=k*158,-470-u*.85
        if eyes<=0: brush(c,[(X-62,Y-6),(X,Y+20),(X+62,Y-6)],11); [brush(c,[(X+q*20,Y+4-abs(q)*3),(X+q*23,Y+30-abs(q)*3)],7,INK,.8) for q in(-2,-1,0,1,2)]
        else: ell(c,X,Y,110,100,INK,.55); eye(c,X,Y,82,74,(.12*math.sin(t*3)*k,.35),20,blink=1-ease(eyes),glow=(.97,.86,.36),ring=(.62,.20,.10)); brush(c,[(X-k*92,Y-40),(X-k*10,Y-92),(X+k*100,Y-96)],24,RDK)
def hoodrim(c,op=0,t=0):
    P=opening(op); Q=spl(P,True,8); n=len(Q); C0=np.array([0,20.]); g=mix(FUR,GUM,ease(op*1.5))
    for i in range(n):
        a,b=wob(Q,1)[i],wob(Q,1)[(i+1)%n]; c.new_path(); c.move_to(*a); c.line_to(*b); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(82); c.set_source_rgb(*INK); c.stroke()
    path(c,wob(Q,1)); c.set_line_width(62); c.set_source_rgb(*g); c.stroke()
    if op<.04:  # soft fur trim until the mouth opens
        m=40
        for o in(9,0):
            for i in range(m): q=Q[int(i*n/m)]; ell(c,q[0]+5*math.sin(i*7),q[1]+5*math.cos(i*5),40+6*math.sin(i*3)+o,38+6*math.cos(i*4)+o,FUR if not o else INK)
        for i in range(m):
            q=Q[int(i*n/m)]; a=i*2.4; brush(c,[(q[0]-18*math.cos(a),q[1]-18*math.sin(a)),(q[0]+8*math.sin(a),q[1]-8*math.cos(a)),(q[0]+18*math.cos(a),q[1]+18*math.sin(a))],7,(.58,.44,.30),.8)
            if q[0]>60: ell(c,q[0]+10,q[1]+8,34,32,(.35,.22,.18),.30)
        return
    m=34
    for i in range(m):
        j=int(i*n/m); q=Q[j]; tg=Q[(j+1)%n]-Q[j-1]; tg=tg/np.hypot(*tg); nn=np.array([-tg[1],tg[0]]); 
        if nn@(C0-q)<0: nn=-nn
        L=lerp(58,(128 if i%2 else 92)+8*math.sin(t*3+i),op); w=lerp(25,23,op); base=q-nn*lerp(20,4,op); tip=q+nn*L+tg*(1-op)*18*math.sin(i*3+t*1.5)
        shape(c,[tuple(base-tg*w),tuple(q-tg*w*.8+nn*L*.45),tuple(tip),tuple(q+tg*w*.8+nn*L*.45),tuple(base+tg*w)],mix(FUR,IV,op),6,n=4); 
        if op>.3: brush(c,[tuple(base-tg*w*.3),tuple(q-tg*w*.25+nn*L*.6)],6,(1,1,.9),.8)
        if op<.5: o=q-nn*20; brush(c,[tuple(q),tuple(o-nn*30+tg*14)],15,FUR,1-op)
def wearer(c,x,y,s,t,H_=1300,op=0,lids=0.,btn=0,arms=1,back=None,rot=0,head=1,body_=1,**k):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if back: back(c)
    if arms==1:
        for m in(-1,1): sleeve(c,[(m*330,470),(m*480,720),(m*400,900)],190,140)
    if body_: coatbody(c,H_,t,btn)
    if arms==1:
        for m in(-1,1): sleeve(c,[(m*340,480),(m*475,700),(m*330,850)],180,130)
    hoodback(c,op,lids,t); Q=wob(spl(opening(op)),1); path(c,Q); fill(c,(.05,.03,.05))
    if head:
        c.save(); c.rectangle(-420,-700,840,1090); c.clip(); path(c,Q); c.clip(); limb(c,[(0,200),(0,330),(0,470)],150,170,mix(SK,SKD,.5),8); c.translate(0,30); face(c,'girl',0,0,.92,t=t,**k); c.restore()
    hoodrim(c,op,t); c.restore()
# ---------- places
def window(c,x,y,w,h,t):
    quad(c,[(x-24,y-24),(x+w+24,y-24),(x+w+24,y+h+24),(x-24,y+h+24)],(.62,.52,.32),10); Q=quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],lin(0,y,0,y+h,(0,(.02,.05,.10)),(1,(.10,.22,.28))),9)
    with clip(c,Q):
        for i in range(5):
            X=x+((i*260-t*900)%(w+500))-200; brush(c,[(X,y+h*.55+i*22),(X+90,y+h*.55+i*22),(X+190,y+h*.55+i*22)],12,(1,.75,.35),.7)
        for k in range(3): brush(c,[(x+w*.12+k*50,y+h*.55),(x+w*.35+k*50,y+20)],12,(.7,.9,.9),.22)
def train(c,t,seat=1):
    rect(c,-600,-600,2400,3200,lin(0,-100,0,1400,(0,(.24,.44,.42)),(1,TW))); hatch(c,-500,-400,1600,1400,30,-.7,7,INK,.22,ln=400)
    rect(c,-600,110,2400,60,INK); rect(c,-600,120,2400,40,(1,.88,.55)); glow(c,540,140,900,(1,.8,.4),.30)
    for i in range(-1,3): window(c,40+i*560,330,430,430,t)
    for i in range(-2,8):
        x=60+i*230+14*math.sin(t*2.4); brush(c,[(60+i*230,165),(x,235)],12,INK,t0=1,t1=1); c.new_path(); c.arc(x,275,38,0,2*pi); c.set_line_width(24); c.set_source_rgb(*INK); c.stroke_preserve(); c.set_line_width(11); c.set_source_rgb(.85,.75,.5); c.stroke()
    rect(c,-600,1420,2400,1500,lin(0,1420,0,2000,(0,(.20,.17,.17)),(1,(.07,.06,.08)))); rect(c,-600,1412,2400,14,INK)
    if seat:
        for i in range(-1,4):
            quad(c,[(-60+i*400,820),(320+i*400,820),(330+i*400,1180),(-70+i*400,1180)],(.17,.36,.42),10); quad(c,[(-80+i*400,1170),(330+i*400,1170),(345+i*400,1290),(-95+i*400,1290)],(.13,.27,.33),10); brush(c,[(-20+i*400,860),(130+i*400,850),(280+i*400,860)],12,(.45,.62,.60),.6)
        rect(c,-600,1290,2400,120,(.06,.08,.10))
def grab(c,t,tight,x=0,y=0):
    """grey fingers from the pocket over her wrist (at 0,0), tight 0..1"""
    c.save(); c.translate(x,y)
    for i in range(4):
        k=ease(tight*1.7-i*.22); yy=-10-i*92; w=.05*math.sin(t*5+i)
        if k<=0: continue
        st=(225-i*6,250); a=(268-i*8,lerp(210,yy+10,min(1,k*1.6))); e=(lerp(240,-168+i*10,k),lerp(120,yy+58+16*math.sin(t*4+i),k)); m=(lerp(250,60,k),lerp(140,yy-26,k)); gfinger(c,[st,a,m,e],74)
    c.restore()
def pocketshot(c,t,tight,tug=0,op=0):
    Q=shape(c,[(-700,-700),(1800,-700),(1800,2700),(-700,2700)],RED,0,sp=False)
    poly(c,[(850,-400),(960,300),(900,1000),(980,2400),(1900,2400),(1900,-400)],RDK,.7); hatch(c,820,-200,1300,2300,28,-.8,9,INK,.5,ln=240)
    brush(c,[(40,-300),(90,700),(30,2300)],20,INK,.9,t0=1,t1=1); brush(c,[(-10,-300),(30,700),(-30,2300)],26,RHI,.5)
    for a in[(180,-100,240,500),(900,-150,820,420)]: brush(c,[(a[0],a[1]),((a[0]+a[2])/2+30,200),(a[2],a[3])],14,INK,.6)
    # button
    ell(c,-10,330,104,104,INK); ell(c,-14,326,88,88,(.80,.60,.26)); [ell(c,-14+q*26,326,13,13,INK) for q in(-1,1)]
    y=tug
    ell(c,560,930,370,70,INK)
    # her arm in its sleeve, wrist and hand going in
    limb(c,[(690,-420),(640,60),(590,330+y)],420,300,mix(RED,INK,.10),13); brush(c,[(800,-300),(745,60),(690,320+y)],120,RDK,.7); brush(c,[(545,-300),(500,60),(470,300+y)],30,RHI,.7)
    limb(c,[(588,330+y),(565,560+y),(552,740+y)],176,190,SK,11); Q=shape(c,[(440,700+y),(545,660+y),(665,700+y),(690,860+y),(670,1090+y),(430,1090+y),(415,860+y)],SK,11)
    with clip(c,Q): poly(c,[(590,640+y),(610,900+y),(590,1100+y),(760,1100+y),(760,640+y)],SKD,.65)
    brush(c,[(655,380+y),(640,560+y),(630,700+y)],60,SKD,.6); 
    for q in range(3): brush(c,[(480+q*50,800+y),(484+q*48,880+y),(482+q*46,960+y)],9,SKD,.8)
    Q=shape(c,[(410,300+y),(590,270+y),(765,300+y),(770,405+y),(590,440+y),(405,405+y)],FUR,11)
    with clip(c,Q): poly(c,[(640,200),(900,200),(900,700),(660,700)],(.45,.32,.24),.6); [brush(c,[(420+q*34,310+y),(414+q*36,360+y),(424+q*34,420+y)],8,INK,.4) for q in range(10)]
    grab(c,t,tight,560,840+y)
    Q=shape(c,[(150,930),(360,965),(560,975),(760,965),(980,920),(1010,1500),(960,1960),(560,2060),(180,1960),(130,1500)],mix(RED,(.75,.3,.2),.12),14)
    with clip(c,Q): poly(c,[(800,880),(820,1400),(780,2100),(1100,2100),(1100,880)],RDK,.7); hatch(c,760,980,1000,2000,24,-.8,8,INK,.5,ln=120); [brush(c,[(185+q*62,1012+18*math.sin(q/13*pi)),(222+q*62,1014+18*math.sin((q+.6)/13*pi))],11,FUR,.9,t0=.7,t1=.7) for q in range(13)]
    # knuckles of the thing push the cloth from inside
    for i in range(4): X=350+i*130; Y=1190+18*math.sin(t*3+i*1.7)-50*tight; brush(c,[(X-58,Y+30),(X,Y-34),(X+58,Y+30)],15,INK,.8); brush(c,[(X-46,Y+14),(X-8,Y-30),(X+24,Y-20)],16,RHI,.6)
# ---------- shots
def s_hold(c,t,u,d):
    k=ease(u/.55); cam(c,1.0+.12*ease(u),545,860,t,4+7*(.40<u<.55)); pocketshot(c,t,.42+.58*k,tug=45*ease((u-.42)/.12))
def emptycoat(c,x,y,s,t):
    b=.03*math.sin(t*3.4); c.save(); c.translate(x,y); c.scale(s*(1+b*.6),s*(1+b)); 
    for m in(-1,1): sleeve(c,[(m*330,470),(m*450,740),(m*300,960)],180,130)
    coatbody(c,1180,t); hoodback(c); path(c,wob(spl(opening()),1)); fill(c,(.03,.02,.04)); hoodrim(c,0,t); c.restore()
def steam(c,x,y,t,n=5):
    for i in range(n): q=(t*.45+i/n)%1; X=x+(i-n/2)*70; brush(c,[(X,y-q*260),(X+36*math.sin(t+i),y-90-q*260),(X-20,y-190-q*260)],26,(.95,.95,.88),.5*math.sin(pi*q))
def s_coat(c,t,u,d):
    if u<.60: v=u/.60; cam(c,1.0+.16*ease(v),540,840,t,4); train(c,t); emptycoat(c,540,720,.60,t); steam(c,540,360,t); nite(c,.30)
    else:
        v=(u-.60)/.40; cam(c,1.05+.10*v,540,860,t,4); train(c,t,0); wearer(c,540,770,.86,t,arms=1,look=(.1,-.7*ease((v-.4)/.2)),mouth='soft' if v<.45 else 'worry',brow=.2+.6*ease((v-.4)/.2),pr=24-7*ease((v-.4)/.2)); steam(c,540,300,t); nite(c,.22)
def s_pull(c,t,u,d):
    out=ease(u/.22)*(1-ease((u-.52)/.07)); hit=cl((u-.52)/.05)*(1-ease((u-.62)/.3)); cam(c,1.0+.10*ease((u-.5)/.1),540,860,t,4+22*hit); train(c,t,0); S0=.74; x,y=500,620
    def bk(c): sleeve(c,[(-330,470),(-480,740),(-330,900)],190,140)
    wearer(c,x,y,S0,t,arms=0,back=bk,rot=-.05*out+.08*hit,look=(.8,.6),pr=15,eyes=1.15,brow=1.0,mouth='worry' if u<.5 else 'open',mo=.4)
    c.save(); c.translate(x,y); c.scale(S0,S0); hx,hy=lerp(270,560,out),lerp(960,330,out)
    # pocket, long grey arm out of it, her hand in its hand
    if out>.05:
        w=30*math.sin(t*14)*out; gm=[(245,900),(330+w,760),(400-w,560),(hx-10,hy+70)]; limb(c,[(245,900),(lerp(250,330,out)+w,lerp(930,720,out)),(hx-15,hy+95)],84,66,GRY,10); brush(c,[(262,890),(lerp(262,350,out)+w,lerp(930,720,out)),(hx+4,hy+95)],22,(.30,.38,.37),.7)
        shape(c,[(130,862),(340,842),(352,1092),(240,1132),(138,1102)],mix(RED,INK,.14),10); brush(c,[(130,872),(238,880),(342,852)],15,INK)
    sleeve(c,[(330,480),(lerp(500,640,out),lerp(700,680,out)),(lerp(360,lerp(500,640,out)-10,out),lerp(840,470,out))],185,135)
    if out>.05:
        limb(c,[(lerp(345,625,out),lerp(870,400,out)),(hx+20,hy+30),(hx,hy)],82,84,SK,9); hand(c,hx-6,hy-30,1.15,-.35,skin=SK,spread=.24)
        for i in range(4): gfinger(c,[(hx-60,hy+110-i*6),(hx-86,hy+50-i*36),(hx+6,hy+18-i*36),(hx+84,hy+44-i*34)],36)
    c.restore(); nite(c,.22)
    if hit>.1: speed(c,540,800,760,30,int(t*8))
def s_four(c,t,u,d):
    g=ease((u-.50)/.12); cam(c,1.06-.06*ease(u/.4)+.10*ease((u-.7)/.3),540,820,t,4+8*(.5<u<.66)); train(c,t); h=ease((u-.08)/.3)
    def bk(c):
        for m in(-1,1):
            P0=[(m*300,480),(m*560,720),(m*640,1060)]; P1=[(m*300,440),(m*640,250),(m*(700+20*math.sin(t*3)),-140)]; P=[tuple(lerp(a,b,g) for a,b in zip(p,q)) for p,q in zip(P0,P1)]; sleeve(c,P,185,140,h=g>.02,hs=1.25*ease(g*1.5) if g>.02 else 1,t=t,mir=m,curl=.25*math.sin(t*4))
    lk=(-.9,.5) if u<.22 else (.9,.5) if u<.42 else (0,-.3) if u<.55 else (-.9*math.cos(t*4)/abs(math.cos(t*4)+1e-6),-.4)
    wearer(c,540,640,.60,t,H_=1130,arms=1,back=bk,look=lk,pr=18,eyes=1+.15*g,brow=.6+.5*g,mouth='worry'); nite(c,.25)
def s_train(c,t,u,d):
    cam(c,1.0+.12*ease(u),540,820,t,5); rect(c,-600,-600,2400,3200,TD)
    L,R_,T_,B=270,810,430,1090
    quad(c,[(-500,-300),(1580,-300),(R_,T_),(L,T_)],(.20,.36,.36),8); quad(c,[(-500,2300),(1580,2300),(R_,B),(L,B)],(.15,.13,.14),8)
    for m in(0,1):
        X=lambda x:x if not m else 1080-x
        quad(c,[(X(-500),-300),(X(L),T_),(X(L),B),(X(-500),2300)],TW,8)
        for a,b in((.05,.38),(.45,.68),(.74,.92)):
            f=lambda q,yy:(X(lerp(-500,L,q)),lerp(lerp(-300,2300,yy),lerp(T_,B,yy),q)); quad(c,[f(a,.25),f(b,.25),f(b,.52),f(a,.52)],(.03,.08,.13),9); quad(c,[f(a,.62),f(b,.62),f(b,.80),f(a,.80)],(.17,.36,.42),8)
    for q in(.15,.45,.68,.86): y=lerp(-300,T_,q); w=lerp(520,130,q); quad(c,[(540-w/2,y),(540+w/2,y),(540+w*.42,y+60*(1-q)+16),(540-w*.42,y+60*(1-q)+16)],(1,.90,.58),7)
    quad(c,[(L,T_),(R_,T_),(R_,B),(L,B)],(.24,.42,.40),9); glow(c,540,600,520,(1,.8,.45),.35)
    b=ease(u/.45); r=[('driver',340,650,.30),('guard',545,590,.31),('teen',735,645,.30),('girl',440,760,.33),('kid',650,790,.31),('driver',780,820,.34),('girl',310,850,.35),('teen',545,890,.37),('guard',700,955,.36),('kid',400,980,.34)]
    for i,(k,x,y,s) in enumerate(r):
        z=lerp(1.75,1.0,b); X=540+(x-540)*z*1.0; Y=lerp(y+240,y,b)+7*math.sin(t*9+i*2); S1=s*z; body(c,X,Y+440*S1,S1*.95,[(.24,.42,.44),(.13,.22,.36),(.55,.42,.22),(.42,.30,.40),(.70,.52,.24)][i%5],'jacket',280); face(c,k,X,Y,S1,t=t+i,pr=15,eyes=1.25,brow=1.1,mouth=('open','worry')[i%2],mo=.3,look=(0,.1),lit=1 if x>540 else -1)
    g=ease((u-.25)/.5)
    for m in(-1,1): X=540+m*lerp(900,455,g); sleeve(c,[(540+m*760,2100),(540+m*640,1760),(X,1500)],300,210,h=1,hs=1.45,t=t,mir=m,curl=-m*.0+.2*math.sin(t*3))
    nite(c,.22)
def s_run(c,t,u,d):
    q=ease((u-.30)/.14); cam(c,1.32-.32*q,540,lerp(690,820,q),t,5); rect(c,-700,-700,2500,3500,lin(0,-200,0,1300,(0,(.02,.05,.09)),(.6,(.06,.16,.21)),(1,(.20,.36,.36)))); hatch(c,-500,-500,1600,500,26,-.5,7,INK,.3,ln=600)
    off=(t*520)%720
    for i in range(-2,5):
        x=i*360-off*.5; h=420+130*math.sin(i%2*3+1); 
        quad(c,[(x,1240-h-300),(x+330,1240-h-300),(x+330,1300),(x,1300)],(.09,.17,.21) if i%2 else (.12,.21,.23),10)
        for a in range(2):
            for b in range(3): quad(c,[(x+50+a*140,1300-h-180+b*200),(x+130+a*140,1300-h-180+b*200),(x+130+a*140,1420-h-180+b*200),(x+50+a*140,1420-h-180+b*200)],(.95,.70,.30) if (i*3+a+b)%4==0 else (.05,.10,.14),7)
    rect(c,-700,1230,2500,1500,(.10,.13,.16)); rect(c,-700,1224,2500,14,INK)
    for i in range(-1,4): x=i*720-off*1.0; brush(c,[(x,1230),(x,560),(x+20,330)],30,INK,t0=1,t1=1); glow(c,x+80,340,420,(1,.78,.36),.6); ell(c,x+80,335,62,36,INK); ell(c,x+80,340,48,26,(1,.92,.65))
    for i in range(-2,6): brush(c,[(i*330-off,1400),(i*330-off+100,1402),(i*330-off+190,1400)],20,(.75,.66,.42),.5)
    ph=t*7.5; bob=22*math.sin(ph*2); X,Y,Z=540,570+bob,.44; ell(c,540,1350,330,36,(.01,.02,.03),.6)
    def lg(m,o,far):
        a=math.sin(ph+o); fx=540+m*(300 if far else 440)+(70 if far else 60)*a; fy=1335-110*max(0,math.cos(ph+o)); sx=540+m*120; sy=Y+215; kx=540+m*(430)+70*a; ky=Y-60-40*math.cos(ph+o); sleeve(c,[(sx,sy),(kx,ky),(lerp(kx,fx,.55)+m*40,lerp(ky,fy,.55)),(fx+m*20,fy-150)],84,62,h=1,hs=.62,t=t,mir=m)
    lg(-1,pi,1); lg(1,pi/2,1)
    # dangling feet
    for m in(-1,1): k=.5*math.sin(t*11+m); fx=540+m*62+60*k; limb(c,[(540+m*55,Y+400),(540+m*60+20*k,Y+500),(fx,Y+565)],58,46,(.14,.20,.30),7); shape(c,[(fx-34,Y+550),(fx+30,Y+550),(fx+72,Y+590),(fx+60,Y+612),(fx-40,Y+612)],(.90,.86,.76),7)
    wearer(c,X,Y,Z,t,H_=980,arms=0,rot=.05*math.sin(ph),look=(0,.95 if u>.32 else 0),pr=16,eyes=1.2,brow=1.1,mouth='worry' if u<.4 else 'open',mo=.4)
    lg(-1,pi*1.5,0); lg(1,0,0); nite(c,.28)
def mom(c,x,y,s,t,**k):
    body(c,x,y+440*s,s*.95,(.24,.44,.46),'robe',300); c.save(); c.translate(x,y); c.scale(s,s); ell(c,40,-420,128,112,INK); ell(c,40,-420,114,98,(.17,.09,.08)); [brush(c,[(-50+q*34,-470),(-20+q*34,-420),(-46+q*40,-360)],9,(.36,.20,.16)) for q in range(5)]; c.restore(); face(c,'girl',x,y,s,t=t,**k); c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-1,1):
        for w,cc in((22,INK),(10,(.86,.66,.28))): c.new_path(); c.arc(q*104,22,94,0,2*pi); c.set_line_width(w); c.set_source_rgb(*cc); c.stroke()
        brush(c,[(q*196,14),(q*222,4),(q*240,2)],15)
    brush(c,[(-14,12),(0,2),(14,12)],15,t0=1,t1=1); c.restore()
def s_mom(c,t,u,d):
    cam(c,1.0+.10*ease(u),540,820,t,5); rect(c,-600,-600,2400,3200,(.12,.22,.26)); 
    for i in range(22): brush(c,[(-300,-200+i*110),(540,-196+i*110),(1500,-200+i*110)],10,INK,.55,t0=1,t1=1)
    quad(c,[(190,120),(990,120),(990,2300),(190,2300)],(.40,.24,.15),14); Q=quad(c,[(250,180),(930,180),(930,2300),(250,2300)],lin(0,180,0,1700,(0,(.95,.66,.30)),(1,(.55,.30,.17))),10); o=ease(u/.22)
    with clip(c,Q):
        mom(c,640,700,.82,t,look=(-.5,.35),pr=20,eyes=1+.15*o,brow=.4+.5*o,mouth='worry',lit=1)
        quad(c,[(250+0,150),(lerp(940,300,o),150-60*o),(lerp(940,300,o),2400),(250,2400)],(.30,.17,.12),12)
    # her hood from behind, with one long hand on the door frame
    sleeve(c,[(420,1700),(900,1500),(1010,1130)],210,160,h=1,hs=1.35,t=t)
    Q=shape(c,[(-160,2100),(-120,1400),(-30,1080),(150,930),(320,950),(470,1120),(540,1420),(600,2100)],RED,14)
    with clip(c,Q): brush(c,[(215,930),(235,1400),(220,2100)],14,INK,.7); poly(c,[(-200,2200),(-140,1300),(60,900),(80,1400),(20,2200)],RDK,.75); hatch(c,-120,1050,110,2000,24,.8,8,INK,.5,ln=110); brush(c,[(350,970),(470,1180),(520,1500)],26,(1,.62,.32),.8)
    nite(c,.12)
def s_what(c,t,u,d):
    g=ease((u-.55)/.12); cam(c,1.0+.26*ease(u)+.06*g,540,840,t,4); rect(c,-600,-600,2400,3200,lin(0,0,0,1700,(0,(.80,.52,.24)),(1,(.42,.22,.14)))); hatch(c,-400,-400,1500,2200,34,-.7,7,INK,.2,ln=300)
    quad(c,[(720,200),(980,200),(980,560),(720,560)],(.36,.22,.14),10); quad(c,[(750,230),(950,230),(950,530),(750,530)],(.72,.66,.48),7)
    mom(c,540,820,1.22,t,look=(0,lerp(.25,-.75,ease((u-.12)/.12))),pr=lerp(18,11,g),eyes=1.15+.14*g,brow=1.1,mouth='worry' if not(.62<u<.80) else 'open',mo=.1); full(c,(.80,.90,.92),MUL,.8*ease(u/.35)); gl=ease((u-.50)/.1)
    # its shadow climbs over her: hood, eyes and hands
    k=ease((u-.18)/.62); y=lerp(2100,900,k); c.push_group(); c.save(); c.translate(540,y); poly(c,[(-420,1200),(-430,60),(-380,-260),(-220,-540),(0,-620),(220,-540),(380,-260),(430,60),(420,1200)],INK); 
    for m in(-1,1): limb(c,[(m*380,500),(m*560,100),(m*500,-330)],130,90,INK,0); [limb(c,[(m*500+(i-1.5)*24,-330),(m*500+(i-1.5)*66,-450),(m*500+(i-1.5)*74+20*math.sin(t*4+i),-590)],34,12,INK,0) for i in range(4)]
    c.restore(); g_=c.pop_group(); c.set_source_rgba(.06,.02,.05,.55); c.mask(g_)
    if gl>0:  # what she sees, in her glasses
        z=1.22
        for q in(-1,1):
            for e in(-1,1): X,Y=540+z*(q*104+e*24),820+z*66; ell(c,X,Y,46,46,rad(X,Y,46,(0,(1,.7,.2,.5*gl)),(1,(1,.7,.2,0)))); ell(c,X,Y,15*gl,13*gl,(1,.88,.30)); ell(c,X,Y,5,6,INK)
def hugarms(c,t,g,s=1):
    """the four sleeves close around her"""
    for m in(-1,1): sleeve(c,[(m*400,560),(m*lerp(620,470,g),lerp(900,860,g)),(m*lerp(640,60,g),lerp(1180,925,g)),(-m*lerp(-520,150,g),lerp(1140,880,g))],200,140,h=1,hs=1.25,t=t,mir=m)
    for m in(-1,1): sleeve(c,[(m*430,490),(m*lerp(760,500,g),lerp(860,700,g)),(m*lerp(760,190,g),lerp(900,690,g)),(-m*lerp(-620,30,g),lerp(860,650,g))],190,132,h=1,hs=1.2,t=t,mir=m)
def hallwall(c):
    rect(c,-600,-600,2400,3200,(.13,.26,.28)); 
    for i in range(-6,16): brush(c,[(i*100,-300),(i*100+3,900),(i*100,2300)],22,(.20,.36,.36),.8,t0=1,t1=1); brush(c,[(i*100+50,-300),(i*100+50,900),(i*100+50,2300)],5,INK,.6,t0=1,t1=1)
def s_mirror(c,t,u,d):
    k=ease((u-.40)/.10); fl=.40<u<.47; cam(c,1.0+.10*ease(u/.35)+.22*k,540,lerp(820,760,k),t,4+22*k*(1-ease((u-.5)/.35))); hallwall(c)
    quad(c,[(40,40),(1040,40),(1040,1720),(40,1720)],(.78,.56,.24),16); Q=quad(c,[(110,110),(970,110),(970,1650),(110,1650)],lin(0,110,0,1650,(0,(.24,.40,.40)),(1,(.07,.14,.17))),12)
    with clip(c,Q):
        hatch(c,0,0,1080,1700,40,-.8,8,INK,.3,ln=300)
        if u<.40:
            W0(c,t,u)
        else:
            glow(c,540,560,900,(.9,.25,.12),.55); monster(c,540,820,.86,t,ease((u-.42)/.14),ease((u-.40)/.10),ease((u-.55)/.2),ease((u-.46)/.2))
        for q in range(2): poly(c,[(180+q*110,1650),(250+q*110,1650),(760+q*110,110),(690+q*110,110)],(.8,.95,.95),.07,sp=False)
    if u>.40: speed(c,540,800,900,36,int(t*8))
def W0(c,t,u): wearer(c,540,820,.80,t,look=(0,-.7*ease((u-.22)/.1)),pr=17,brow=.9,mouth='worry')
def monster(c,x,y,s,t,op,ey,btn,hug,**k):
    a=dict(look=(0,-.85),pr=12,brow=1.2,mouth='open',mo=.5); a.update(k); c.save(); c.translate(x,y); c.scale(s,s); 
    c.save(); c.scale(1+.02*math.sin(t*4),1+.02*math.sin(t*4)); wearerm(c,t,op,ey,btn,a); c.restore(); hugarms(c,t,hug); c.restore()
def wearerm(c,t,op,ey,btn,a):
    coatbody(c,1500,t,0,0); hoodback(c,op,ey,t); Q=wob(spl(opening(op)),1); path(c,Q); fill(c,(.10,.02,.04))
    c.save(); path(c,Q); c.clip(); limb(c,[(0,200),(0,330),(0,470)],150,170,mix(SK,SKD,.5),8); c.translate(0,60); face(c,'girl',0,0,.86,t=t,**a); c.restore(); hoodrim(c,op,t)
def s_hug(c,t,u,d):
    k=ease((u-.42)/.2); cam(c,1.0+.20*ease(u),540,lerp(700,860,ease(u)),t,4+6*(.45<u<.65)); rect(c,-600,-600,2400,3200,lin(0,0,0,1700,(0,(.20,.06,.08)),(1,(.05,.04,.07)))); hatch(c,-400,-400,1500,2200,30,.9,9,INK,.5,ln=700); glow(c,540,600,1000,(.9,.25,.12),.5)
    monster(c,540,870,.98,t,1,1-max(0,blink(t,2.4)),0,.55+.45*k,mouth='worry',tears=0,look=(.6*math.sin(t*2.2),-.7 if u<.4 else .6)); 
def s_still(c,t,u,d):
    # same framing as the first shot, so the video loops
    k=ease(u/.35); cam(c,1.12-.12*ease(u),545,860,t,4); pocketshot(c,t,lerp(1,.42,ease((u-.55)/.4)),tug=45*(1-ease((u-.55)/.4))+16*math.sin(t*9)*(u<.4))
LOOP=1
F=dict(hold=s_hold,coat=s_coat,pull=s_pull,four=s_four,train=s_train,run=s_run,mom=s_mom,what=s_what,mirror=s_mirror,hug=s_hug,still=s_still)
