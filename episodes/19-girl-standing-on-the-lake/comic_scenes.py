from common import *
GLOW=(1,.86,.45); DEEP=(.03,.09,.12); WAT=(.09,.23,.27); FOG=(.62,.74,.70); LSK=(.86,.84,.68); LSD=(.42,.44,.38); GOWN=(.90,.86,.66); GDK=(.46,.45,.38)
FISH=(.17,.30,.31); FDK=(.05,.10,.13); FHI=(.36,.54,.50); STK=(.40,.42,.36); NEED=(.88,.88,.70); VEST=(.86,.42,.14); HOOD=(.20,.42,.44); WOOD=(.46,.29,.17); SK=(.84,.62,.47)
def glow(c,x,y,r,col=GLOW,a=.6): ell(c,x,y,r,r,rad(x,y,r,(0,(*col,a)),(1,(*col,0))))
def nite(c,a=.4): full(c,(.45,.62,.70),MUL,a)
def fog(c,y,t,a=.25,n=5,h=70,seed=0):
    r=np.random.RandomState(seed)
    for i in range(n):
        x=((r.uniform(-400,1500)+t*(18+14*i)*(1 if i%2 else -1))+500)%2100-500; w=r.uniform(380,720); yy=y+r.uniform(-h,h)
        c.save(); c.translate(x,yy); c.scale(w,h*r.uniform(.7,1.3)); c.new_path(); c.arc(0,0,1,0,2*pi); g=C.RadialGradient(0,0,0,0,0,1); g.add_color_stop_rgba(0,*FOG,a); g.add_color_stop_rgba(1,*FOG,0); c.set_source(g); c.fill(); c.restore()
def lake(c,t,hz=900,moon=1,trees=1):
    rect(c,-700,-700,2500,hz+720,lin(0,-200,0,hz,(0,(.03,.09,.14)),(.55,(.10,.25,.29)),(1,(.36,.50,.46)))); hatch(c,-500,-500,1600,hz-350,28,-.5,7,INK,.28,ln=500)
    if trees:
        for L,(col,b,st,sd) in enumerate([((.16,.31,.33),150,95,1),((.07,.17,.20),95,120,2)]):
            r=np.random.RandomState(sd); P=[(-700,hz+10)]
            for x in range(-650,1800,st//2): P.append((x+r.uniform(-12,12),hz-b*r.uniform(.25,.5) if (x//(st//2))%2 else hz-b*r.uniform(.9,1.7)))
            P.append((1800,hz+10)); poly(c,P,col,sp=False,w=1.5)
    fog(c,hz-30,t,.30,6,60,3)
    rect(c,-700,hz,2500,2400,lin(0,hz,0,hz+1000,(0,(.30,.45,.43)),(.18,WAT),(1,DEEP))); brush(c,[(-700,hz),(540,hz-2),(1800,hz)],8,INK,.7,t0=1,t1=1)
    r=np.random.RandomState(7)
    for i in range(46):
        q=(i/46)**1.5; y=hz+14+q*980; w=lerp(60,360,q)*r.uniform(.6,1.2); x=r.uniform(-300,1380)+16*math.sin(t*1.3+i); lt=i%3==0
        brush(c,[(x-w/2,y),(x-w*.1,y-5-6*q*math.sin(t*2+i)),(x+w*.2,y+4),(x+w/2,y)],lerp(4,15,q),(.52,.68,.60) if lt else INK,.45 if lt else .5)
def rings(c,x,y,t,s=1,n=3,col=(.75,.86,.74)):
    for i in range(n):
        q=(t*.55+i/n)%1; R=(70+330*q)*s
        for o,cc,w in((5,INK,11),(0,col,7)): c.save(); c.translate(x,y+o); c.scale(1,.24); c.new_path(); c.arc(0,0,R,0,2*pi); c.restore(); c.set_line_width(w*s*(1-q)+1); c.set_source_rgba(*cc,.8*(1-q)); c.stroke()
def stalk(c,P,w0,w1,t=0,vein=1):
    limb(c,P,w0,w1,STK,8); brush(c,[(p[0]+w0*.22,p[1]+w0*.12) for p in P],w0*.42,(.17,.21,.22),.75,t0=.6,t1=.5)
    if vein:
        Q=spl(P,False,8); n=len(Q)
        for i in range(2,n-2,3):
            d=Q[i+1]-Q[i-1]; d=d/(np.hypot(*d)+1e-6); m=np.array([-d[1],d[0]]); w=lerp(w0,w1,i/n)*.44; brush(c,[tuple(Q[i]-m*w),tuple(Q[i]+d*w*.35),tuple(Q[i]+m*w)],max(3,w0*.07),INK,.6)
def tinted(c,f,col,a):
    c.push_group(); f(); g=c.pop_group(); c.set_source(g); c.paint(); c.save(); c.set_operator(MUL); c.set_source_rgba(*col,a); c.mask(g); c.restore()
def noodle(c,P,w0,w1,sp=1,s=1.,lng=1.):
    """limp boneless arm along P ending in a soft hand with fingers like wet string"""
    d=np.array(P[-1],float)-np.array(P[-2],float); a=math.atan2(d[1],d[0])-pi/2; x,y=P[-1]
    limb(c,P,w0,w1,LSK,8); c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s)
    F=[[(k*17,20),(k*(24+6*sp),70*lng),(k*(20+11*sp)+14*math.sin(k*2+1),(128-abs(k)*9)*lng),(k*(26+9*sp)-10*math.sin(k+2),(178-abs(k)*14)*lng)] for k in(-1.5,-.5,.5,1.5)]+[[(-34,8),(-58,46),(-52,96)]]
    for f in F: limb(c,f,24,13,LSK,7)
    shape(c,[(-36,-14),(0,-22),(36,-14),(42,30),(20,54),(-20,54),(-42,30)],LSK,7)
    for f in F: limb(c,f,22,12,LSK,0)
    c.restore()
    brush(c,[(p[0]+w0*.22,p[1]+4) for p in P],w0*.36,LSD,.6)
def lure(c,x,y,s,t,rot=0,face_=1,mouth='worry',look=(0,.1),tears=1,pr=24,brow=1.,void=0,mo=0,arms=((-1,0),(1,0)),st=1,eyes=1.,blinkk=0,stp=None,reach=None,boy=0,hatk=1):
    """the girl: (x,y) = middle of the face. She stands upright; the soles are at y+1470*s"""
    c.save(); c.translate(x,y); c.scale(s,s); c.translate(0,1470); c.rotate(rot+.012*math.sin(t*1.5)); c.translate(0,-1470)
    sw=math.sin(t*1.5-.8)*10
    # straight legs, flat feet
    lc=LSK if not boy else (.14,.20,.30)
    for m in(-1,1):
        limb(c,[(m*66,1010),(m*66,1200),(m*64,1400)],66,48,lc,8); brush(c,[(m*66+16,1010),(m*66+16,1200),(m*64+14,1390)],20,LSD if not boy else INK,.6)
        shape(c,[(m*64-26,1385),(m*64+26,1385),(m*64+40+m*8,1440),(m*64+34+m*10,1470),(m*64+m*6,1477),(m*64-34+m*10,1470),(m*64-40+m*8,1440)],LSK if not boy else (.90,.86,.76),8)
        if not boy: [brush(c,[(m*64+m*8-24+q*12,1452),(m*64+m*8-24+q*12,1474)],4,INK,.7) for q in range(5)]
    for m in(-1,1):
        P=[(m*165,410),(m*250,640),(m*(240+sw*.3),850),(m*(236)+sw,1010)]
        if reach and m==reach[0]: P=reach[1]
        if boy: limb(c,P[:4],92,74,HOOD,8); brush(c,[(p[0]+20,p[1]) for p in P],28,INK,.4); hand(c,P[-1][0],P[-1][1]+50,.72,pi,skin=SK,mir=m,spread=.08,fl=1.05)
        else: noodle(c,P,58,44,.6)
    if boy:
        body(c,0,352,.80,HOOD,'x',250); c.save(); c.rectangle(-300,820,600,400); c.restore()
        shape(c,[(-215,960),(0,985),(215,960),(200,1070),(20,1060),(0,1030),(-20,1060),(-200,1070)],(.14,.20,.30),8); vest(c,0,352,.80)
    else:
        limb(c,[(0,240),(0,370)],110,120,LSD,8)
        Q=shape(c,[(-90,350),(0,385),(90,350),(200,385),(215,520),(250,800),(300+sw,1090),(180+sw,1070),(90+sw,1115),(-10+sw,1075),(-110+sw,1120),(-200+sw,1070),(-300+sw,1100),(-250,800),(-215,520),(-200,385)],GOWN,10)
        with clip(c,Q):
            poly(c,[(60,340),(110,700),(90,1200),(500,1200),(500,340)],GDK,.7); hatch(c,60,430,260,1100,20,-.8,6,INK,.45,ln=90)
            for k in(-150,-60,40,130): brush(c,[(k*.6,560),(k,820),(k*1.25+sw,1090)],8,INK,.5)
            brush(c,[(-195,420),(-215,700),(-260,1050)],16,(1,.97,.80),.8)
        shape(c,[(-105,345),(0,405),(105,345),(135,395),(0,470),(-135,395)],(.98,.94,.76),7)
        for m in(-1,1): Q=shape(c,[(m*120,372),(m*205,380),(m*262,480),(m*250,560),(m*150,540)],GOWN,8)
    if face_:
        def f(): face(c,'teen' if boy else 'girl',0,0,.98,t=t,mouth=mouth,look=look,tears=tears,pr=pr,brow=brow,void=void,mo=mo,eyes=eyes,blink=blinkk)
        if boy: tinted(c,f,(.70,.86,.80),.55)
        else: tinted(c,f,(.80,.94,.76),.75)
    c.restore()
def legs(c,x,y,s,L,t,w1=120,a=1,sw=40):
    """what her legs become under the water: two shins that melt into one long stalk; (x,y) = the soles"""
    c.push_group(); c.save(); c.translate(x,y); c.scale(s,s)
    P=[(0,250),(sw*math.sin(t*1.2),250+L*.3),(-sw*1.4*math.sin(t*1.2+.8),250+L*.65),(0,250+L)]
    for ink in(1,0):
        for m in(-1,1): limb(c,[(m*64,0),(m*62,110),(m*34,210),(0,330)],50,74,LSK if not ink else INK,0 if not ink else 8)
        if ink: stalk(c,P,88,w1,t)
        else:
            stalk(c,P,86,w1-2,t)
            for m in(-1,1): limb(c,[(m*64,-4),(m*62,110),(m*34,210),(0,330)],50,74,mix(LSK,STK,.35),0)
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
def vest(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s)
    for m in(-1,1):
        Q=shape(c,[(m*118,20),(m*225,45),(m*285,220),(m*300,720),(m*20,740),(m*22,300)],VEST,10)
        with clip(c,Q):
            if m>0: poly(c,[(150,0),(190,300),(160,800),(500,800),(500,0)],(.40,.14,.10),.6)
            for y0 in(330,540): brush(c,[(m*-10,y0),(m*160,y0+8),(m*330,y0)],12,INK,.8,t0=1,t1=1)
            brush(c,[(m*60,190),(m*160,200),(m*300,190)],30,(.95,.90,.70),t0=1,t1=1)
    for y0 in(420,630): shape(c,[(-52,y0-20),(52,y0-20),(52,y0+20),(-52,y0+20)],(.12,.12,.14),6,sp=False)
    c.restore()
def lantern(c,x,y,s,t):
    glow(c,x,y,(520+18*math.sin(t*9))*s,(1,.72,.30),.75); c.save(); c.translate(x,y); c.scale(s,s)
    brush(c,[(-50,-70),(0,-125),(50,-70)],12,t0=1,t1=1); shape(c,[(-52,-70),(52,-70),(62,70),(-62,70)],(1,.84,.45),9,sp=False); shape(c,[(-18,50),(-22,0),(0,-46),(22,0),(18,50)],(1,.97,.80),0)
    for k in(-1,1): brush(c,[(k*24,-70),(k*30,70)],7,t0=1,t1=1)
    quad(c,[(-66,-86),(66,-86),(66,-62),(-66,-62)],(.30,.22,.16),7); quad(c,[(-74,66),(74,66),(74,96),(-74,96)],(.30,.22,.16),7); c.restore()
def hull(c,x,y,s):
    """front of the boat, coming at us"""
    c.save(); c.translate(x,y); c.scale(s,s)
    Q=shape(c,[(-470,-70),(-240,-20),(0,-10),(240,-20),(470,-70),(420,150),(250,330),(0,400),(-250,330),(-420,150)],WOOD,13)
    with clip(c,Q):
        poly(c,[(60,-60),(90,400),(600,400),(600,-100)],(.18,.10,.10),.6)
        for k in range(1,4): brush(c,[(-460+k*20,-60+k*95),(0,0+k*105),(460-k*20,-60+k*95)],12,INK,.85,t0=.6,t1=.6)
        brush(c,[(0,-20),(4,200),(0,410)],22,INK); hatch(c,120,20,440,330,24,-.8,7,INK,.5,ln=100)
    brush(c,[(-478,-74),(-240,-26),(0,-14),(240,-26),(478,-74)],30,INK,t0=.8,t1=.8); brush(c,[(-470,-78),(-240,-32),(0,-20),(240,-32),(470,-78)],17,(.74,.50,.28),t0=.8,t1=.8); c.restore()
def wake(c,x,y,s,t):
    for k in(-1,1):
        for q in range(3): brush(c,[(x+k*80*s,y),(x+k*(330+q*70)*s,y+(22+q*34)*s+6*math.sin(t*5+q)),(x+k*(640+q*60)*s,y+(20+q*46)*s)],(20-q*4)*s,(.72,.84,.74),.75)
def rower(c,x,y,s,t,oars=1,**k):
    c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(t*3.2)
    body(c,0,330,.92,HOOD,'x'); vest(c,0,330,.92)
    if oars:
        for m in(-1,1):
            hx,hy=m*(250+20*a),760+46*a; ox,oy=m*820,980-150*a
            limb(c,[(m*300,470),(m*(420),660+20*a),(hx,hy)],150,104,HOOD,9); brush(c,[(m*330,480),(m*440,680+20*a)],36,INK,.4)
            limb(c,[(m*150,hy-20),(m*480,(hy+oy)/2-10),(ox,oy)],36,34,(.66,.45,.25),9); shape(c,[(ox-m*20,oy-34),(ox+m*150,oy+14),(ox+m*170,oy+74),(ox-m*10,oy+40)],(.66,.45,.25),9)
            for q in range(4): limb(c,[(hx+m*(q*27-44),hy-52),(hx+m*(q*27-44),hy-12),(hx+m*(q*27-44),hy+28)],30,28,SK,6)
    face(c,'teen',0,0,1,t=t,**k); c.restore()
def boatfront(c,x,y,s,t,oars=1,lamp=1,**k):
    c.save(); c.translate(x,y+10*math.sin(t*2.2)); c.scale(s,s); c.rotate(.02*math.sin(t*1.7)); rower(c,0,-700,.80,t,oars,**k); hull(c,0,20,1);
    if lamp: brush(c,[(-300,-30),(-310,-200),(-300,-330)],22,INK,t0=1,t1=1); brush(c,[(-300,-330),(-270,-370),(-235,-340)],14,t0=1,t1=1); lantern(c,-235,-225,.75,t)
    c.restore(); wake(c,x,y+330*s,s,t)
def boatside(c,x,y,s,t,fear=0,lk=0.):
    """small boat from the side; he sits in it"""
    c.save(); c.translate(x,y+6*math.sin(t*2)); c.scale(s,s); c.rotate(.02*math.sin(t*1.6))
    body(c,0,-330,.62,HOOD,'x'); vest(c,0,-330,.62); face(c,'teen',0,-540,.66,rot=-.06*fear,t=t,look=(lk,-.8*fear),pr=26-10*fear,eyes=1+.15*fear,brow=.3+.8*fear,mouth='worry' if fear<.8 else 'open',mo=.3)
    Q=shape(c,[(-640,-120),(-300,-60),(0,-50),(300,-60),(640,-120),(540,60),(360,130),(-360,130),(-540,60)],WOOD,12)
    with clip(c,Q): poly(c,[(-700,60),(700,40),(700,200),(-700,200)],(.18,.10,.10),.6); brush(c,[(-640,-40),(0,20),(640,-40)],11); hatch(c,100,-60,560,120,22,-.8,6,INK,.5,ln=80)
    brush(c,[(-650,-126),(0,-60),(650,-126)],26,INK,t0=.7,t1=.7); brush(c,[(-642,-130),(0,-66),(642,-130)],14,(.74,.50,.28),t0=.7,t1=.7)
    brush(c,[(480,-120),(486,-260),(480,-380)],18,INK,t0=1,t1=1); lantern(c,480,-300,.62,t); c.restore()
    for q in range(3): brush(c,[(x-(700-q*90)*s,y+(130+q*30)*s),(x,y+(142+q*32)*s+5*math.sin(t*3+q)),(x+(700-q*90)*s,y+(130+q*30)*s)],16*s,(.72,.84,.74),.7)
# ---------- shots
def standing(c,t,x,y,s,under=0,**k):
    """she (or he) stands on the water, with a ring under the feet and a shine in the water; under = show what is below"""
    fy=y+1470*s; glow(c,x,y+250*s,900*s,GLOW,.42)
    if under: legs(c,x,fy,s*.95,900,t+x,120,.42*under)
    else:
        for i in range(9): q=i/8; w=(190-90*q)*s*(1+.25*math.sin(t*3+i*2)); brush(c,[(x-w,fy+30+q*420*s),(x,fy+24+q*420*s),(x+w,fy+30+q*420*s)],30*s,GLOW,.42*(1-q))
    rings(c,x,fy,t,s*1.2); lure(c,x,y,s,t,**k)
def s_stand(c,t,u,d):
    cam(c,1.0+.13*ease(u),540,760,t,4); lake(c,t,930); standing(c,t,540,560,.60,look=(0,.05)); fog(c,1330,t,.28,5,90,9); nite(c,.20)
def s_toes(c,t,u,d):
    cam(c,1.0+.14*ease(u),540,900,t,4); lake(c,t,420,trees=0); glow(c,540,500,1000,GLOW,.40)
    for i in range(9): q=i/8; w=(330-150*q)*(1+.2*math.sin(t*3+i*2)); brush(c,[(540-w,1170+q*560),(540,1160+q*560),(540+w,1170+q*560)],46,GLOW,.40*(1-q))
    dip=0; rings(c,540,1135,t,1.7,4); c.save(); c.translate(0,dip); lure(c,540,-1150,1.55,t,face_=0,st=0); c.restore()
    fog(c,1500,t,.26,5,90,4); nite(c,.22)
def s_cry(c,t,u,d):
    if u<.50: v=u/.50; cam(c,1.0+.10*ease(v),540,800,t,3); lake(c,t,1150); glow(c,540,760,1000,GLOW,.45); lure(c,540,760,1.22,t,mouth='worry' if math.sin(t*9)>-.2 else 'open',mo=-.6,look=(.0,.15)); fog(c,1500,t,.25,5,120,2); nite(c,.12)
    else: v=(u-.50)/.50; cam(c,1.0+.12*ease(v),540,860,t,6); lake(c,t,820); boatfront(c,540,1330,.86,t,look=(0,-.1),mouth='worry',brow=.5,pr=22); fog(c,1450,t,.22,5,90,5); nite(c,.18)
def s_slide(c,t,u,d):
    cam(c,1.06-.04*u,540,900,t,8); lake(c,t,760); k=ease((u-.42)/.5); s=lerp(.40,.20,k); fy=lerp(1120,880,k); X=540+lerp(0,120,k)+10*math.sin(t*3)
    if k>.02: [brush(c,[(X+q*60*s*4,fy+40+30*q),(lerp(540,X,.4)+q*150,lerp(1300,fy,.4)),(540+q*260,1330)],22,(.80,.90,.76),.55*math.sin(pi*min(1,k*1.2))**.6) for q in(-1,0,1)]
    standing(c,t,X,fy-1470*s,s,rot=.05*math.sin(pi*k),look=(0,.1))
    fog(c,1010,t,.22,5,60,6)
    # his back, oars and the bow in front of him
    a=math.sin(t*3.6); Q=shape(c,[(330,1230),(540,1120),(750,1230),(900,1500),(960,2100),(120,2100),(180,1500)],WOOD,13)
    with clip(c,Q): brush(c,[(540,1120),(540,1600),(540,2100)],14); poly(c,[(400,1320),(680,1320),(790,2100),(290,2100)],(.20,.12,.10),.85); brush(c,[(340,1260),(540,1160),(740,1260)],14,(.74,.50,.28))
    lantern(c,540,1140,.55,t)
    for m in(-1,1): limb(c,[(540+m*190,1640+30*a),(540+m*400,1500),(540+m*640,1400-90*a)],30,28,(.66,.45,.25),9)
    c.save(); c.translate(540,1560+14*a); c.scale(.62,.62); body(c,0,300,1.0,VEST,'x'); brush(c,[(-330,480),(0,500),(330,480)],44,(.95,.90,.70),t0=1,t1=1)
    for m in(-1,1): limb(c,[(m*330,430),(m*440,560+20*a),(m*330,700+30*a)],150,110,HOOD,9)
    r=[(-250,-40),(-262,-170),(-300,-215),(-240,-262),(-262,-345),(-170,-338),(-140,-425),(-60,-372),(10,-440),(60,-378),(150,-418),(165,-335),(262,-330),(240,-245),(300,-190),(258,-140),(250,40),(200,190),(120,260),(60,215),(0,275),(-60,215),(-120,260),(-200,190),(-250,40)]
    for m in(-1,1): shape(c,[(m*225,-10),(m*280,-20),(m*285,60),(m*240,110)],SK,8)
    shape(c,r,(.10,.10,.14),8,sp=False,wb=2); [brush(c,[(x0*.7,-330),(x0,-120),(x0*.9,110)],14,(.24,.34,.40)) for x0 in(-180,-90,10,100,185)]; c.restore(); nite(c,.20)
def s_step(c,t,u,d):
    cam(c,1.02,540,820,t,5); c.save(); c.translate(-240*u,0); lake(c,t,900); c.restore(); X=lerp(380,690,ease(u));
    for q in range(4): brush(c,[(X-40,1400+q*20),(X-330,1410+q*34+8*math.sin(t*6+q)),(X-760,1400+q*52)],26-q*4,(.80,.90,.76),.7)
    standing(c,t,X,575,.55,rot=-.09+.02*math.sin(t*3),look=(-.5,.1),mouth='flat',brow=.2,tears=0,pr=26,st=0)
    fog(c,1330,t,.28,5,80,8); speed_h(c,t); nite(c,.22)
def speed_h(c,t):
    r=np.random.RandomState(int(t*10))
    for i in range(9): y=r.uniform(150,1300); x=r.uniform(-200,700); brush(c,[(x,y),(x+230,y+2),(x+480,y)],8,(.85,.94,.86),.35)
def s_hand(c,t,u,d):
    g=ease((u-.42)/.16); cam(c,1.0+.12*ease(u),540,860,t,4+10*(.42<u<.6)); lake(c,t,560,trees=0); glow(c,760,420,900,GLOW,.45)
    # her arm comes from the right, sags in his fist like wet rope
    w=26*math.sin(t*6)*g; P=[(1250,430),(980,lerp(560,520,g)),(760,lerp(690,900,g)+w),(560,lerp(780,770,g))]
    P2=[(560,lerp(780,770,g)),(440,lerp(800,840,g)),(lerp(330,350,g),lerp(800,1060,g)+w*.5)]
    limb(c,[(1300,370),(1120,470),(1010,535)],300,200,GOWN,12); brush(c,[(1300,440),(1140,540),(1040,590)],70,GDK,.7)
    limb(c,P,120,104,LSK,11); brush(c,[(p[0]+6,p[1]+30) for p in P],44,LSD,.65);
    noodle(c,P2,104,84,.3+1.2*g,1.9,1+.45*g)
    if g>.2:
        for i in range(3): brush(c,[(690+i*70,860-i*60+w),(712+i*70,905-i*60+w),(700+i*70,950-i*60+w)],9,INK,.7*g)
    # his hand
    limb(c,[(180,2050),(330,1600),(520,1080)],330,220,HOOD,13); brush(c,[(300,2050),(430,1600),(590,1120)],90,INK,.4); shape(c,[(400,1130),(520,1050),(650,1130),(640,1220),(520,1180),(395,1230)],mix(HOOD,(1,1,1),.15),10)
    shape(c,[(430,1080),(425,900),(470,800),(590,790),(655,880),(640,1080)],SK,11)
    for i in range(4): x=455+i*62; limb(c,[(x+8,870),(x,770),(x-4,690+8*i),(x+8,660+8*i)],58,48,SK,9); brush(c,[(x-20,790),(x,782),(x+20,790)],6,SKD,.8)
    limb(c,[(640,1000),(700,900),(650,820)],60,48,SK,9); nite(c,.16)
def s_feet(c,t,u,d):
    # looking down over the side of the boat: feet on the water, and what is under them
    k=ease((u-.30)/.55); cam(c,1.06,540,lerp(700,1190,k),t,4); lake(c,t,330,trees=0); glow(c,540,560,1000,GLOW,.40); q=ease((u-.42)/.3)
    rect(c,-700,1000,2500,1600,lin(0,1000,0,2100,(0,(.05,.14,.17,0)),(1,(.02,.05,.08,1))))
    legs(c,540,1000,1.5,900,t,130,.35+.6*q,sw=60)
    r=np.random.RandomState(4)
    for i in range(16): x,y=r.uniform(0,1080),r.uniform(1080,2050); w=r.uniform(60,170); brush(c,[(x-w,y),(x-w*.2,y-9-6*math.sin(t*2+i)),(x+w,y+4)],9,(.62,.80,.72),.32)
    rings(c,540,1000,t,1.7,4); lure(c,540,1000-1470*1.55,1.55,t,face_=0); nite(c,.16)
def s_down(c,t,u,d):
    # the lake cut open: small people on top, the long way down
    k=ease((u-.12)/.75); cam(c,1.0,540,lerp(760,1560,k),t,4); lake(c,t,420); X,s=745,.25; Y=520-1470*s
    rect(c,-700,520,2500,3000,lin(0,520,0,2500,(0,(.16,.38,.40)),(.35,(.07,.20,.25)),(1,(.01,.03,.05))))
    for i in range(5): poly(c,[(140+i*210,520),(230+i*210,520),(120+i*240,1500),(-60+i*240,1500)],lin(0,520,0,1480,(0,(.65,.85,.75,.09)),(1,(.65,.85,.75,0))),sp=False)
    # the size of the thing at the bottom
    P=[(X,590),(X+40+20*math.sin(t),850),(X-70+26*math.sin(t+1),1180),(X-190+20*math.sin(t+2),1550),(560,2000)]
    stalk(c,P,24,74,t); legs(c,X,520,s,120,t,90,1,sw=0)
    g=1; poly(c,[(-700,2500),(-420,2120),(0,1960),(540,1900),(1080,1960),(1500,2120),(1800,2500),(1800,3000),(-700,3000)],(.03,.08,.10),g); brush(c,[(-420,2120),(0,1965),(540,1905),(1080,1965),(1500,2120)],14,(.24,.42,.40),.7*ease((u-.4)/.3))
    Q=spl(P,False,12); i=int(cl(u*1.02)*.96*(len(Q)-1)); glow(c,*Q[i],170,GLOW,.9); ell(c,*Q[i],20,20,(1,.97,.75))
    r=np.random.RandomState(9)
    for i in range(30): x=r.uniform(-20,1100); y=2300-((r.uniform(0,1800)+t*110)%1750); R=r.uniform(4,13); ell(c,x,y,R+3,R+3,INK,.6); ell(c,x,y,R,R,(.55,.78,.72),.8)
    for i in range(3): x=(200+i*300+t*(60+20*i))%1400-150; y=900+i*230; shape(c,[(x,y),(x+36,y-14),(x+66,y),(x+92,y-16),(x+90,y+16),(x+66,y+2),(x+36,y+14)],(.30,.50,.48),5)
    glow(c,X,Y+90,330,GLOW,.42); lure(c,X,Y,s,t,tears=0,mouth='flat',brow=.1); boatside(c,360,478,.40,t,fear=ease((u-.05)/.2),lk=.7)
    brush(c,[(-700,522),(200,516),(540,525),(900,517),(1800,522)],16,(.80,.90,.76),.9,t0=1,t1=1); nite(c,.14)
def feye(c,x,y,rx,ry,op,look=(0,0),t=0,pr=.20):
    """huge milky fish eye; op opens the lids"""
    ell(c,x,y,rx*1.30,ry*1.30,FDK,.8); Q=shape(c,[(x+rx*math.cos(a),y+ry*max(.04,op)*math.sin(a)) for a in np.linspace(0,2*pi,13)[:-1]],rad(x-rx*.2,y-ry*.2,rx*1.15,(0,(1,.98,.72)),(.6,(.93,.84,.36)),(1,(.52,.42,.12))),12)
    with clip(c,Q):
        px,py=x+look[0]*rx*.5,y+look[1]*ry*.5
        for i in range(18): a=i/18*2*pi; brush(c,[(px+rx*.26*math.cos(a),py+rx*.26*math.sin(a)),(px+rx*.52*math.cos(a+.1),py+rx*.52*math.sin(a+.1)),(px+rx*.80*math.cos(a),py+rx*.80*math.sin(a))],rx*.045,(.45,.26,.08),.7)
        ell(c,px,py,rx*pr*1.35,rx*pr*1.35,(.35,.18,.06)); ell(c,px,py,rx*pr,rx*pr,(.01,.01,.02)); ell(c,px-rx*.28,py-rx*.32,rx*.13,rx*.10,(1,1,.95),.9)
def s_eyes(c,t,u,d):
    # straight down: the boat is small, and the eyes are not
    o=ease((u-.44)/.16); cam(c,1.22-.22*ease(u/.7),540,lerp(900,860,u),t,4+10*(.44<u<.62)); rect(c,-700,-700,2500,3400,rad(540,850,1500,(0,(.12,.28,.31)),(.5,(.05,.15,.19)),(1,(.02,.05,.08))))
    b=ease((u-.25)/.35)
    poly(c,[(-420,900),(-300,420),(60,150),(540,60),(1020,150),(1380,420),(1500,900),(1380,1500),(1000,1960),(540,2060),(80,1960),(-300,1500)],(.02,.06,.08),.85*b)
    brush(c,[(-150,1330),(200,1560),(540,1610),(880,1560),(1230,1330)],46,INK,b); [brush(c,[(540+k*104,1590-abs(k)**1.6*20),(540+k*106,1510-abs(k)**1.6*20),(540+k*108,1420-abs(k)**1.7*20)],26,(.40,.52,.46),.75*b,t0=.9) for k in range(-6,7)]
    for m in(-1,1): glow(c,540+m*330,820,430,(.95,.85,.35),.45*o); feye(c,540+m*330,820,205,185,o,(-m*.35*ease((u-.62)/.1),.18*ease((u-.62)/.1)),t,.22) if o>.02 else brush(c,[(540+m*330-190,820),(540+m*330,850),(540+m*330+190,820)],18,INK,b)
    rect(c,-700,-700,2500,3400,(.10,.30,.33),.22)
    r=np.random.RandomState(5)
    for i in range(34): x,y=r.uniform(-100,1180),r.uniform(-50,1900); w=r.uniform(60,190); brush(c,[(x-w,y),(x-w*.3,y-12-8*math.sin(t*2+i)),(x+w*.3,y+10),(x+w,y-2)],9,(.62,.80,.72) if i%2 else INK,.38)
    # her, from above, and the string that comes out of the dark
    stalk(c,[(540,640),(610,480),(600,330),(545,235)],44,24,t); glow(c,540,210,300,GLOW,.7); shape(c,[(440,210),(470,150),(540,130),(610,150),(640,210),(610,280),(540,300),(470,280)],GOWN,8); ell(c,540,205,66,66,INK); ell(c,540,205,58,58,(.17,.09,.08)); brush(c,[(540,150),(543,205),(540,262)],7,(.36,.20,.16)); ell(c,540,205,15,15,INK); ell(c,540,205,10,10,STK)
    # boat from above
    c.save(); c.translate(540,850+8*math.sin(t*2)); c.rotate(.05*math.sin(t*1.4)); c.scale(.92,.92); glow(c,0,-110,360,(1,.72,.30),.6)
    Q=shape(c,[(0,-260),(86,-150),(112,10),(96,170),(70,235),(-70,235),(-96,170),(-112,10),(-86,-150)],WOOD,11)
    with clip(c,Q): poly(c,[(0,-215),(62,-130),(84,10),(70,205),(-70,205),(-84,10),(-62,-130)],(.20,.12,.10)); [quad(c,[(-120,y0),(120,y0),(120,y0+36),(-120,y0+36)],(.60,.39,.22),7) for y0 in(-60,120)]
    for m in(-1,1): limb(c,[(m*50,10),(m*125,-15),(m*178,-36+14*math.sin(t*3))],15,14,(.66,.45,.25),6); limb(c,[(m*52,40),(m*78,18),(m*66,-4)],34,26,HOOD,6)
    shape(c,[(-74,38),(0,8),(74,38),(66,100),(0,118),(-66,100)],VEST,8); shape(c,[(-50,40),(-62,0),(-34,-18),(-26,-46),(0,-28),(26,-46),(34,-18),(62,0),(50,40),(28,72),(0,62),(-28,72)],(.10,.10,.14),7,sp=False); [brush(c,[(0,14),(k*20,30),(k*34,50)],6,(.24,.34,.40)) for k in(-1,1)]
    lantern(c,0,-150,.36,t); c.restore(); nite(c,.12)
def needle(c,x,y,L,w,a,col=NEED):
    c.save(); c.translate(x,y); c.rotate(a); shape(c,[(-w,-10),(-w*.7,L*.4),(w*.10,L),(w*.75,L*.4),(w,-10)],col,7,n=5); brush(c,[(-w*.35,6),(-w*.25,L*.4),(0,L*.8)],w*.34,(1,1,.92),.8); poly(c,[(w*.2,0),(w*.4,L*.4),(w*.12,L*.9),(w*.9,L*.3),(w,-4)],(.38,.40,.30),.6); c.restore()
def angler(c,x,y,s,t,op=1.,rise=1.):
    """front of the thing in the lake; op = how wide the mouth is"""
    c.save(); c.translate(x,y); c.scale(s,s); jaw=lerp(-250,60,op)+10*math.sin(t*3)
    for m in(-1,1): # fins
        Q=shape(c,[(m*520,-40),(m*760,-330),(m*820,-120),(m*930,40),(m*820,180),(m*860,380),(m*560,330)],FDK,11); [brush(c,[(m*540,120),(m*690,120-60*q),(m*(880-20*abs(q)),110-150*q)],12,INK,.9) for q in(-1,0,1,2)]
    H_=[(-600,330),(-640,20),(-560,-290),(-350,-490),(-120,-560),(120,-560),(350,-490),(560,-290),(640,20),(600,330),(640,640+jaw),(470,900+jaw),(0,1010+jaw),(-470,900+jaw),(-640,640+jaw)]
    Q=shape(c,H_,FISH,16)
    with clip(c,Q):
        poly(c,[(150,-600),(330,-200),(420,300),(380,1200),(900,1200),(900,-600)],FDK,.75); hatch(c,250,-420,640,900,26,-.8,9,INK,.5,ln=130); brush(c,[(-540,-240),(-340,-440),(-110,-515)],34,FHI,.8)
        r=np.random.RandomState(8)
        for i in range(46): a,b=r.uniform(-600,600),r.uniform(-540,-20); R=r.uniform(8,26); ell(c,a,b,R+5,R*.8+5,INK,.7); ell(c,a,b,R,R*.8,FHI if i%3 else FDK,.9)
        for k in range(-2,3): brush(c,[(k*70-40,-330+abs(k)*20),(k*74,-300+abs(k)*20),(k*70+40,-330+abs(k)*20)],10,INK,.8)
    M=[(-560,330),(-420,110),(-210,-10),(0,-45),(210,-10),(420,110),(560,330),(520,560+jaw),(330,745+jaw),(0,810+jaw),(-330,745+jaw),(-520,560+jaw)]
    Q=shape(c,M,rad(0,380,640,(0,(.02,.0,.02)),(.55,(.17,.03,.06)),(1,(.46,.12,.13))),14)
    with clip(c,Q):
        for k in range(1,5): brush(c,[(-520+k*70,300+jaw*.4),(-300+k*40,120+k*45),(0,70+k*50),(300-k*40,120+k*45),(520-k*70,300+jaw*.4)],16,(.10,.01,.03),.8)
    ut=lambda q:(560*q,-45+375*abs(q)**1.55)
    for i in range(-7,8):
        q=(i+.0)/7.6; px,py=ut(q); L=(230 if i%2 else 150)*(1-.35*abs(q))*(1+.03*math.sin(t*3+i)); needle(c,px,py,L,25 if i%2 else 20,-q*.42)
    for m in(-1,1): feye(c,m*335,-215,150,150,1,(-m*.35,.55),t,.20); brush(c,[(m*170,-330),(m*330,-415),(m*500,-330)],34,FDK,t0=.3,t1=.3)
    c.restore(); return jaw
def lowjaw(c,x,y,s,t,jaw):
    c.save(); c.translate(x,y); c.scale(s,s); lt=lambda q:(540*q,800+jaw-330*abs(q)**2.0)
    for i in range(-6,7):
        q=i/6.6; px,py=lt(q); L=(330 if i%2==0 else 210)*(1-.30*abs(q)); needle(c,px,py,L,28 if i%2==0 else 22,pi+q*.30)
    Q=shape(c,[lt(-1.06),lt(-.8),lt(-.4),lt(0),lt(.4),lt(.8),lt(1.06),(640,760+jaw),(440,960+jaw),(0,1040+jaw),(-440,960+jaw),(-640,760+jaw)],FISH,13)
    with clip(c,Q): poly(c,[(150,500),(250,1200),(900,1200),(900,300)],FDK,.7); hatch(c,120,560,620,1100,24,-.8,8,INK,.5,ln=90); brush(c,[(-520,640+jaw),(-280,810+jaw),(0,850+jaw)],24,FHI,.7)
    c.restore()
def s_bait(c,t,u,d):
    if u<.28:
        v=u/.28; cam(c,1.0+.22*ease(v),540,760,t,3); lake(c,t,1150); glow(c,540,760,1000,GLOW,.45); k=ease((v-.45)/.4)
        lure(c,540,760,1.25,t,mouth='flat' if v<.5 else 'smile',mo=k,look=(0,.0),tears=0,brow=.1,pr=26,void=0 if v<.5 else k); nite(c,.16)
    else:
        v=(u-.28)/.72; r=ease(v/.16); cam(c,1.0+.06*ease(v),540,lerp(900,830,ease(v)),t,4+26*(1-ease((v-.1)/.35))); lake(c,t,900); glow(c,540,600,1100,(.75,.85,.45),.30)
        y0=lerp(1600,860,r); jaw=angler(c,540,y0,.74,t,lerp(.1,1,ease((v-.05)/.25)))
        # the stalk from its forehead, and the girl who stands on the end of it
        gs=.17; gx=566+14*math.sin(t*1.5); gy=y0-468-1470*gs
        glow(c,gx,gy+110,330,GLOW,.7); stalk(c,[(530,y0-340),(536,y0-395),(gx-10,y0-428),(gx,y0-466)],58,32,t); lure(c,gx,gy,gs,t,mouth='smile',void=1,tears=0,brow=0,mo=.6)
        c.save(); c.translate(540,y0+400+jaw*.5); boatside(c,0,0,.30,t,fear=1,lk=.1); c.restore(); lowjaw(c,540,y0,.74,t,jaw)
        # water it throws up
        wy=y0+690; rect(c,-700,wy+40,2500,1500,lin(0,wy,0,wy+500,(0,WAT),(1,DEEP)))
        for i in range(15): X=-120+i*95; h=(70+60*math.sin(i*2.1+t*5))*(1.6-.9*ease(v)); shape(c,[(X-70,wy+70),(X-30,wy-h*.4),(X+8,wy-h),(X+36,wy-h*.3),(X+80,wy+70)],(.62,.78,.70) if i%2 else (.34,.54,.52),8)
        rect(c,-700,wy+58,2500,60,(.34,.54,.52)); [brush(c,[(-200,wy+90+q*60),(540,wy+80+q*62+10*math.sin(t*4+q)),(1280,wy+90+q*60)],18,(.62,.78,.70) if q%2==0 else INK,.6) for q in range(5)]
        rr=np.random.RandomState(3)
        for i in range(26): a=rr.uniform(-1.3,1.3); q=(t*.9+rr.rand())%1; X=540+a*560*(1+q*.3); Y=wy-rr.uniform(200,620)*math.sin(pi*q)*(1.3-.8*ease(v)); R=rr.uniform(6,17); ell(c,X,Y,R+4,R*1.3+4,INK); ell(c,X,Y,R,R*1.3,(.75,.88,.80))
        if v<.4: speed(c,540,760,820,34,int(t*8))
        nite(c,.12)
def s_two(c,t,u,d):
    # starts on her alone, like the first picture; then he slides in
    k=ease((u-.02)/.34); cam(c,1.06-.06*ease(u/.4),540,780,t,4); lake(c,t,930); standing(c,t,lerp(540,285,k),580,lerp(.60,.55,k),look=(0,.05),under=k); standing(c,t+.9,lerp(1500,795,k),580,.55,boy=1,look=(0,.05),mouth='worry',tears=1,brow=1,rot=-.12*(1-k),under=k); fog(c,1330,t,.28,5,90,9); nite(c,.20)
def s_come(c,t,u,d):
    # both smile, then only she is left in the middle, so the end runs into the first shot
    g=cl((u-.12)/.1); cam(c,1.0+.12*ease(u),540,760,t,4); lake(c,t,930);
    a=dict(under=1,look=(0,.05),mouth='worry' if g<.5 else 'smile',mo=g,void=g if g>.5 else 0,tears=g<.5,brow=1-g)
    standing(c,t,285,580,.55,**a); standing(c,t+.9,795,580,.55,boy=1,**a); fog(c,1330,t,.28,5,90,9); nite(c,.20)
LOOP=1
F=dict(stand=s_stand,toes=s_toes,cry=s_cry,slide=s_slide,step=s_step,hand=s_hand,feet=s_feet,down=s_down,eyes=s_eyes,bait=s_bait,two=s_two,come=s_come)
