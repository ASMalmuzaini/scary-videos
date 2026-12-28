from common import *
SN=(.74,.83,.86); SD=(.34,.47,.57); CT=(.80,.40,.16); SK=(.84,.62,.47); BR=(.10,.075,.07); BH=(.36,.25,.19)
def sky(c,t,warm=1,hy=900):
    rect(c,-600,-600,2300,3200,lin(0,-300,0,hy,(0,(.03,.09,.14)),(.6,(.09,.25,.31)),(1,(.55,.42,.27) if warm else (.17,.33,.38))))
    hatch(c,-500,-500,1600,420,26,-.5,7,INK,.35,ln=600)
def ground(c,hy=900,col=SN):
    Q=shape(c,[(-700,hy+10),(-200,hy-14),(300,hy+12),(800,hy-12),(1700,hy+10),(1800,2700),(-800,2700)],lin(0,hy,0,2100,(0,mix(col,(.62,.55,.42),.25)),(.5,col),(1,SD)),9)
    r=np.random.RandomState(8)
    for i in range(26): x,y=r.uniform(-300,1400),hy+60+r.uniform(0,1)**1.4*1000; w=40+(y-hy)*.16; brush(c,[(x-w,y),(x,y-8-w*.08),(x+w,y+3)],5+w*.05,SD,.55)
def flakes(c,t,n=60,big=1,seed=2,front=0):
    r=np.random.RandomState(seed)
    for i in range(n):
        x0,y0,v,s=r.uniform(-100,1180),r.uniform(0,2000),r.uniform(90,260),r.uniform(4,11)*big
        if front: s*=2.3; v*=1.7
        x=(x0+t*v*.35+18*math.sin(t*1.4+i)+100)%1280-100; y=(y0+t*v)%2000-40; ell(c,x,y,s,s,(.93,.97,.98),.85 if not front else .5)
def fl(c,t,front=1):
    c.save(); c.identity_matrix(); flakes(c,t); 
    if front: flakes(c,t,14,1,5,1)
    c.restore()
def house(c,x,y,s,lit=1,seed=0):
    c.save(); c.translate(x,y); c.scale(s,s); w=[(.33,.20,.18),(.17,.30,.33),(.36,.28,.17)][seed%3]
    Q=quad(c,[(-300,-380),(300,-380),(300,20),(-300,20)],w,10)
    with clip(c,Q):
        for k in range(8): brush(c,[(-320,-350+k*50),(0,-347+k*50),(320,-350+k*50)],5,INK,.55,t0=1,t1=1)
        rect(c,120,-400,300,500,(.03,.06,.12),.45)
    shape(c,[(-370,-370),(-20,-640),(20,-640),(370,-370),(340,-350),(0,-400),(-340,-350)],SN,10,n=5)
    for k in(-170,170): quad(c,[(k-62,-290),(k+62,-290),(k+62,-150),(k-62,-150)],(.98,.75,.34) if lit else (.07,.13,.17),8); brush(c,[(k,-290),(k,-150)],8,t0=1,t1=1); brush(c,[(k-62,-220),(k+62,-220)],8,t0=1,t1=1)
    quad(c,[(-52,-210),(52,-210),(52,20),(-52,20)],(.42,.16,.12),8); ell(c,32,-95,8,8,(.9,.72,.3))
    c.restore()
def puff(c,x,y,s,t,off=0,p=1.75,d=1,a=.8):
    # one slow breath of white vapour
    for m in(0,1):
        k=((t+off)/p+m*.5)%1
        if k>.8: continue
        k/=.8; al=a*math.sin(pi*min(1,k*1.15+.12))**.8; r=np.random.RandomState(7+m)
        for i in range(8):
            q=k*(.45+.08*i); X,Y,z=x+d*s*(30+q*330)+s*r.uniform(-26,26),y+s*(14+q*10-q*q*190)+s*r.uniform(-24,24)*(1+k),s*(26+q*100); ell(c,X,Y,z,z*.85,rad(X,Y,z,(0,(.95,.98,.98,al*.75)),(.55,(.95,.98,.98,al*.45)),(1,(.95,.98,.98,0))))
def ball(c,x,y,rx,ry,seed=0):
    P=[(x+rx*math.cos(a)*(1+.03*math.sin(a*3+seed)),y+ry*math.sin(a)*(1+.03*math.cos(a*4+seed))) for a in np.linspace(0,2*pi,15)[:-1]]
    Q=shape(c,P,SN,12)
    with clip(c,Q):
        poly(c,[(x+rx*.28,y-ry*1.2),(x+rx*.55,y-ry*.2),(x+rx*.35,y+ry*.45),(x-rx*.35,y+ry*.8),(x-rx*1.1,y+ry*1.2),(x+rx*1.4,y+ry*1.4),(x+rx*1.4,y-ry*1.2)],SD,.75)
        hatch(c,x+rx*.2,y-ry*.2,x+rx*1.05,y+ry*1.05,17,-.9,5,INK,.5,ln=rx*.7,seed=seed+1); brush(c,[(x-rx*.85,y-ry*.1),(x-rx*.66,y-ry*.62),(x-rx*.2,y-ry*.86)],rx*.10,(1,.93,.76),.9)
        r=np.random.RandomState(seed)
        for i in range(5): a,b=x+rx*r.uniform(-.7,.3),y+ry*r.uniform(-.4,.7); brush(c,[(a-rx*.12,b),(a,b+ry*.06),(a+rx*.12,b-ry*.01)],5,SD,.8)
    return Q
def beanie(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); Q=shape(c,[(-232,-150),(-225,-300),(-120,-425),(0,-455),(120,-425),(225,-300),(232,-150),(0,-185)],(.74,.20,.14),11)
    with clip(c,Q):
        for k in range(-5,6): brush(c,[(k*14,-460),(k*40,-320),(k*46,-150)],8,INK,.55)
        poly(c,[(90,-460),(150,-300),(130,-100),(400,-100),(400,-460)],(.10,.05,.12),.45)
    shape(c,[(-250,-165),(0,-215),(250,-165),(256,-92),(0,-138),(-256,-92)],(.93,.86,.70),10)
    for k in range(-5,6): brush(c,[(k*45,-196+abs(k)*6),(k*46,-130+abs(k)*5)],7,INK,.5)
    ell(c,0,-468,58,52,INK); ell(c,0,-470,48,42,(.93,.86,.70)); c.restore()
def crackl(c,x,y,s,k,seed=3):
    r=np.random.RandomState(seed)
    for i in range(7):
        a=i/7*2*pi+r.uniform(-.2,.2); L=s*r.uniform(.7,1.25)*k; P=[(x+math.cos(a+r.uniform(-.25,.25))*L*q,y+math.sin(a+r.uniform(-.25,.25))*L*q) for q in(.25,.5,.75,1)]; brush(c,P,s*.06,INK,1,t0=1,wb=.4)
def head(c,x,y,s,t,ey=0,look=(0,0),hat=0,br=1,off=0,pr=20,blink_=0,mouth=0,rot=0):
    """snowman head, radius 150; ey 0-1: the right coal has fallen out and a person's eye looks through"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); ball(c,0,0,152,142,3)
    for k in(-1,1):
        ex,e=k*54,-26
        if k>0 and ey>0:
            crackl(c,ex,e,96,min(1,ey*2)); 
            if ey>.35:
                q=ease((ey-.35)/.3); shape(c,[(ex+math.cos(a)*(56 if i%2 else 45)*q,e+math.sin(a)*(50 if i%2 else 42)*q) for i,a in enumerate(np.linspace(0,2*pi,12)[:-1])],(.05,.05,.08),6,sp=False)
                if ey>.6: c.save(); c.translate(ex,e); c.scale(.62,.62); eye(c,0,0,58,50,look,pr,blink=blink_,glow=(.95,.92,.82)); c.restore()
        else: shape(c,[(ex+math.cos(a)*22*(1+.12*math.sin(a*5)),e+math.sin(a)*24) for a in np.linspace(0,2*pi,9)[:-1]],(.05,.06,.08),5); ell(c,ex-7,e-8,5,6,(.75,.85,.88))
    if mouth>0: shape(c,[(-52,64),(0,58),(52,62),(44,80+24*mouth),(0,86+30*mouth),(-44,80+24*mouth)],(.03,.03,.05),6)
    else:
        for i in range(6): u=i/5*2-1; ell(c,u*70,74-u*u*18+6,11,11,INK)
    shape(c,[(6,-6),(20,14),(8,36),(-24,42),(-84,46),(-138,44),(-86,28),(-30,4)],(.87,.45,.15),7); 
    for q in(-80,-50,-22): brush(c,[(q,31-(q+80)*.35),(q+5,41-(q+80)*.12)],4,INK,.7)
    if hat: beanie(c,0,8,.66)
    else:
        shape(c,[(-108,-100),(108,-100),(128,-78),(-128,-78)],(.13,.13,.17),8,sp=False); Q=quad(c,[(-82,-240),(82,-240),(86,-96),(-86,-96)],(.15,.15,.20),9)
        with clip(c,Q): rect(c,30,-260,100,200,INK,.5); rect(c,-100,-134,220,26,(.62,.18,.13))
    c.restore()
    if br: puff(c,x-s*20,y+s*78,s*1.1,t,off,d=-1)
def twig(c,P,w): 
    limb(c,P,w,w*.35,BR,5); brush(c,[(p[0]-w*.12,p[1]-w*.2) for p in P],w*.24,BH,.9)
def boots(c,x,y,s,t,tw=0):
    for k in(-1,1):
        c.save(); c.translate(x+k*115*s,y); c.scale(s*k,s); c.rotate(-.10*tw*(k>0)); shape(c,[(-52,-120),(46,-120),(52,-20),(120,2),(150,44),(140,72),(-58,72),(-62,0)],(.44,.25,.13),10); poly(c,[(-46,-20),(40,-20),(110,12),(130,60),(-46,60)],INK,.28)
        shape(c,[(-68,58),(152,58),(152,86),(-68,86)],(.09,.08,.09),6,sp=False); shape(c,[(-64,-146),(58,-146),(60,-104),(-62,-104)],(.85,.72,.50),8)
        for i in range(4): brush(c,[(0,-84+i*24),(28,-76+i*24),(54,-84+i*26)],7,(.93,.78,.36))
        c.restore()
def snowman(c,x,y,s,t,off=0,ey=0,hat=0,boot=0,look=(0,0),br=1,arms=1,**k):
    """base at y; heaves as it breathes"""
    h=math.sin((t+off)/1.75*2*pi); c.save(); c.translate(x,y); c.scale(s,s)
    ell(c,30,8,300,44,(.12,.22,.32),.5)
    if boot: boots(c,0,-8,.8,t)
    b=-70 if boot else 0
    if arms: twig(c,[(-120,-520+b),(-260,-580+b),(-340,-690+b)],26); twig(c,[(-300,-630+b),(-370,-640+b)],15); twig(c,[(120,-520+b),(270,-560+b),(350,-660+b)],26); twig(c,[(310,-610+b),(385,-600+b)],15)
    ball(c,0,-185+b,232,192,1); ball(c,0,-455+b-4*h,180*(1+.035*h),156*(1+.03*h),2)
    for q in(-510,-450,-390): ell(c,-16,q+b,13,13,INK)
    c.restore(); head(c,x,y+s*(b-690-9*h),s,t,ey=ey,hat=hat,look=look,br=br,off=off,**k)
def sam(c,x,y,s,t,b=1,**k):
    if b:
        body(c,x,y+440*s,s*.95,(.20,.36,.30),'jacket',320); shape(c,[(x+s*a,y+s*q) for a,q in[(-190,300),(0,350),(190,300),(205,390),(0,450),(-205,390)]],(.86,.60,.22),10)
        for i in range(-4,5): brush(c,[(x+s*i*42,y+s*(346-abs(i)*9)),(x+s*i*43,y+s*(432-abs(i)*9))],8,INK,.5)
    face(c,'teen',x,y,s,t=t,**k); beanie(c,x,y,s,k.get('rot',0))
def twhand(c,x,y,s,rot=0,mir=1,cu=.25):
    """long branch hand, fingers to -y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*mir,s)
    twig(c,[(0,1300),(10,700),(8,250),(0,20)],64)
    for i,(a,L) in enumerate([(-.62,250),(-.24,330),(.10,345),(.44,280)]):
        x1,y1=math.sin(a)*L*.5,-math.cos(a)*L*.5; a2=a+cu*(1 if a<0 else -1)*1.6; x2,y2=x1+math.sin(a2)*L*.55,y1-math.cos(a2)*L*.55
        twig(c,[(a*30,20),(x1*.55,y1*.5),(x1,y1),(x2,y2)],34); ell(c,x1,y1,19,17,INK); ell(c,x1-3,y1-3,11,9,BH); twig(c,[(x1,y1),(x1+34*(1 if i%2 else -1),y1-44)],9)
    twig(c,[(-10,60),(-110,0),(-150,-110)],32); c.restore()
def packer(c,x,y,s,t,op=1.):
    """what builds them: a bent tree-thing with a packed-snow head and icicle teeth"""
    c.save(); c.translate(x,y); c.scale(s,s); r=np.random.RandomState(5)
    for i in range(13): u=(i-6)/6; twig(c,[(u*90,250),(u*330+r.uniform(-30,30),420+abs(u)*60),(u*380+r.uniform(-40,40),800),(u*300+r.uniform(-60,60),1500)],r.uniform(50,86))
    for i in range(9): u=(i-4)/4; twig(c,[(u*250,470),(u*420,300-r.uniform(0,60)),(u*560+r.uniform(-30,30),120-r.uniform(0,220))],30)
    for i in range(8): yy=520+i*95; brush(c,[(-330+i*10,yy+30),(0,yy-26),(330-i*10,yy+24)],22,BR); brush(c,[(-300+i*10,yy+22),(0,yy-32),(300-i*10,yy+16)],6,BH,.8)
    for k in(-1,1): shape(c,[(k*110,330),(k*250,300),(k*430,390),(k*470,470),(k*330,452),(k*220,470),(k*120,430)],SN,10)
    # head
    Q=ball(c,0,0,300,316,9)
    with clip(c,Q):
        for a in[(-190,-200),(120,-240),(200,60),(-230,120)]: brush(c,[(a[0]-50,a[1]-14),(a[0],a[1]+14),(a[0]+54,a[1]-6)],11,SD)
    for k in(-1,1):
        ex=k*118; shape(c,[(ex-74,-70),(ex-20*k,-128),(ex+66,-86),(ex+72,-6),(ex+6,42),(ex-66,8)],(.02,.025,.04),12); ell(c,ex,-36,62,62,rad(ex,-36,62,(0,(1,.80,.38,.7)),(1,(1,.7,.2,0)))); ell(c,ex,-36,13,13,(1,.95,.74))
        for q in range(3): brush(c,[(ex-30+q*30,46+q*4),(ex-28+q*30,92),(ex-34+q*32,138)],8,SD)
    H_=130*op; M=[(-238,70),(-150,120),(0,140),(150,120),(238,70),(196,150+H_*.8),(80,196+H_),(-80,196+H_),(-196,150+H_*.8)]; Q=shape(c,M,(.07,.012,.03),12)
    with clip(c,Q):
        for i in range(-7,8):
            u=i/7; X=i*32; y0=128-u*u*60; L=(96 if i%2 else 64)*(.6+.4*op); shape(c,[(X-17,y0-26),(X+17,y0-26),(X+4,y0+L*.6),(X,y0+L),(X-4,y0+L*.6)],(.70,.88,.92),5,sp=False,wb=.6); brush(c,[(X-7,y0),(X-2,y0+L*.6)],5,(1,1,1),.8)
        for i in range(-6,7):
            u=i/6; X=i*32+14; y1=210+H_-u*u*70; L=(70 if i%2 else 46)*(.5+.5*op); shape(c,[(X-15,y1+30),(X+15,y1+30),(X,y1-L)],(.58,.78,.84),5,sp=False,wb=.6)
    for i,(a,L) in enumerate([(-.75,250),(-.4,330),(-.1,280),(.25,350),(.62,270)]): twig(c,[(math.sin(a)*250,-math.cos(a)*270),(math.sin(a)*(270+L*.5)+14,-math.cos(a)*(270+L*.5)),(math.sin(a*1.25)*(280+L),-math.cos(a*1.25)*(270+L))],30); X,Y=math.sin(a)*(270+L*.5)+10,-math.cos(a)*(270+L*.5); twig(c,[(X,Y),(X+60*(1 if i%2 else -1),Y-90)],15)
    c.restore()
def yard(c,t,lit=1,warm=1,dy=0):
    if dy: c.save(); c.translate(0,dy); yard(c,t,lit,warm); c.restore(); return
    sky(c,t,warm); house(c,640,960,1.15,lit,0); house(c,-60,930,.62,0,1); house(c,1230,930,.62,0,2); ground(c)
def s_breath(c,t,u,d):
    cam(c,1.0+.10*ease(u),500,840,t); yard(c,t,dy=360); h=math.sin(t/1.75*2*pi)
    ball(c,560,1560-8*h,520*(1+.02*h),440,2); ell(c,520,1420,32,32,INK); ell(c,514,1640,32,32,INK)
    head(c,570,850-14*h,2.6,t,off=.55); full(c,rad(120,1000,900,(0,(.40,.32,.18,.35)),(1,(0,0,0,0))),SCR); fl(c,t)
def s_nobody(c,t,u,d):
    if u<.42:
        cam(c,1.0+.12*u,540,1000,t); yard(c,t); snowman(c,480,1430,.92,t,boot=1); fl(c,t)
    else:
        v=(u-.42)/.58; cam(c,1.04+.08*v,540,860,t); rect(c,-300,-300,1700,2700,(.28,.15,.13)); hatch(c,-300,-300,1400,2400,24,.9,9,INK,.4,ln=900)
        Q=quad(c,[(80,200),(1000,200),(1000,1450),(80,1450)],lin(0,200,0,1450,(0,(.42,.28,.15)),(1,(.70,.46,.20))),16)
        with clip(c,Q): sam(c,540,900,1.15,t,look=(-.75*ease((v-.1)/.15),.2),mouth='worry' if v>.3 else 'flat',brow=.6*ease((v-.2)/.2),blink=blink(t,2.6,.4),pr=24); puff(c,560,1150,1.0,t,.2,d=-1,a=.35)
        for P in([(80,200),(1000,200)],[(80,1450),(1000,1450)],[(80,200),(80,1450)],[(1000,200),(1000,1450)]): limb(c,[P[0],((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2),P[1]],46,46,(.86,.80,.66),9)
        shape(c,[(40,1420),(300,1396),(540,1412),(800,1392),(1040,1420),(1040,1476),(40,1476)],SN,9); poly(c,[(180,220),(330,220),(190,1430),(100,1430),(100,900)],(.85,1,1),.13,sp=False); fl(c,t)
def s_boots(c,t,u,d):
    k=ease(u/.5); cam(c,1.0,540,lerp(300,1040,k),t); sky(c,t,1,700); ground(c,760); h=math.sin(t/1.75*2*pi)
    tw=1 if .74<u<.80 or .86<u<.92 else 0
    ell(c,560,1440,520,60,(.12,.22,.32),.5); boots(c,540,1310,2.0,t,tw); ball(c,540,640-6*h,560,470,1); ball(c,540,-60,420,360,2); fl(c,t)
def s_warm(c,t,u,d):
    cam(c,1.0+.10*u,540,850,t); yard(c,t,dy=360); h=math.sin(t/1.75*2*pi); ball(c,520,1580,500,430,2); w=ease((u-.55)/.15)
    head(c,470,850-10*h,2.55,t,off=.5)
    r=np.random.RandomState(3)
    if w>0:
        for i in range(5): x=640+i*46; y=930+((t*150+i*70)%300); shape(c,[(x,y-26),(x+13,y+6),(x,y+20),(x-13,y+6)],(.70,.88,.95),5)
        for i in range(5): q=(t*.6+i*.2)%1; ell(c,700+i*40+20*math.sin(t*2+i),800-q*420,40+60*q,30+50*q,(1,.93,.80),.22*w*(1-q))
    a=ease(u/.3); X=lerp(1300,770,a); Y=lerp(1400,960,a)
    limb(c,[(X+520,Y+640),(X+250,Y+330),(X+58,Y+110)],210,150,(.20,.36,.30),11); hand(c,X,Y,1.9,-.55,fl=1.0,skin=SK,mir=-1,ink=8,spread=.17)
    full(c,rad(720,880,560,(0,(.75,.32,.10,.45*w)),(1,(0,0,0,0))),SCR); fl(c,t)
def s_eye(c,t,u,d):
    k=cl((u-.18)/.38); j=6 if .18<u<.26 else 0; cam(c,1.0+.5*ease((u-.45)/.45),640,790,t,3+j); yard(c,t,dy=300); ball(c,540,1690,540,460,2)
    lk=(0,0) if u>.80 else (math.sin(t*9)*.8,.1); bl=1-ease((u-.52)/.07)
    head(c,500,860,3.0,t,ey=k,look=lk,blink_=bl,pr=15,br=0)
    if u>.2:
        r=np.random.RandomState(6); q=(u-.2)*d
        for i in range(9): A=r.uniform(0,2*pi); x=660+math.cos(A)*(60+300*q*r.uniform(.4,1)); y=790+math.sin(A)*70-260*q*r.uniform(.2,1)+900*q*q; w=r.uniform(16,46); shape(c,[(x-w,y),(x-w*.4,y-w*.8),(x+w*.6,y-w*.7),(x+w,y+w*.2),(x+w*.1,y+w*.8)],SN if i else INK,7,n=4)
    fl(c,t)
def s_run(c,t,u,d):
    if u<.50:
        cam(c,1.25+.12*u,560,900,t,5); yard(c,t,dy=300); ball(c,540,1690,540,460,2); m=.5+.5*abs(math.sin(t*11)); head(c,500,860,3.0,t,ey=1,look=(math.sin(t*3)*.3,-.1),pr=13,mouth=m,br=1,off=.4); fl(c,t)
    else:
        v=(u-.5)/.5; cam(c,1.0+.08*v,540,860,t,4); sky(c,t,0,1000); house(c,120,1000,.8,0,1); ground(c,1000); sam(c,540,860,1.12,t,look=(0,-.05-.5*ease((v-.5)/.2)),pr=17,eyes=1.18,brow=1,mouth='worry'); puff(c,560,1090,1.1,t,.2,p=1.0,d=-1,a=.5)
        # the shadow of a branch hand slides over him
        x=lerp(1500,770,ease(v/.8)); c.push_group(); twhand(c,x,1000,2.1,-.62,1,.3); g=c.pop_group(); c.set_source_rgba(.02,.04,.09,.74); c.mask(g); fl(c,t)
def s_others(c,t,u,d):
    k=ease(u); cam(c,1.0+.22*k,540,900,t); sky(c,t,0,880); ground(c,860); vx,vy=540,860
    quad(c,[(470,872),(610,872),(1150,2400),(-70,2400)],lin(0,860,0,1900,(0,(.44,.57,.63)),(1,(.22,.34,.43))),0)
    for z,sd in((.22,1),(.34,2),(.52,0),(.80,1)):
        for s in(-1,1):
            house(c,vx+s*1050*z,vy+150*z,z*1.25,0,sd+(s>0))
    n=0
    for z in(.22,.34,.52,.80):
        for s in(-1,1):
            n+=1; a=.36+.05*n
            snowman(c,vx+s*460*z**.9,vy+560*z,z*.72,t,off=n*.37,br=u>a,arms=z>.3,hat=0,ey=cl((u-.60-.02*n)/.08),pr=17,blink_=1-ease((u-.66-.02*n)/.04))
    full(c,rad(540,860,900,(0,(.12,.30,.34,.4)),(1,(0,0,0,0))),SCR); fl(c,t)
def s_pat(c,t,u,d):
    P=[.58,.70,.82]; hit=max([0]+[1-abs(u-p-.02)/.045 for p in P if abs(u-p-.02)<.045]); cam(c,1.0+.08*ease(u)+.03*hit,540,880,t,3+9*hit); sky(c,t,0,1000); house(c,980,1010,.7,0,1); ground(c,1000)
    g=ease((u-.30)/.2); r_=.8-.28*ease((u-.4)/.5)
    # behind him: a new base, and hands packing it
    ball(c,540,470,lerp(150,350,ease((u-.2)/.65)),lerp(130,300,ease((u-.2)/.65)),4)
    for k in(-1,1): twhand(c,540+k*(560-150*hit-40*g),500+(1-g)*900,1.35,k*-.85,k,.42)
    sam(c,540,960,1.0,t,look=(.85*math.sin(t*2.2) if u<.5 else (.9 if int(t*2)%2 else -.9),-.1),pr=15,eyes=1.2,brow=1.1,mouth='worry'); puff(c,560,1170,1.0,t,.2,p=.9,d=-1,a=.5)
    for i,p in enumerate(P):
        if p<=u<p+.11: k=ease((u-p)/.03); c.save(); c.identity_matrix(); txt(c,'PAT',[250,810,540][i],[330,300,220][i],150*(1.4-.4*k),(1,.36,.26),edge=34,rot=[-.12,.1,0][i]); c.restore()
    fl(c,t)
def s_turn(c,t,u,d):
    m=ease((u-.30)/.06)
    if u<.30:
        cam(c,1.1+.5*u,540,860,t,5); sky(c,t,0,1000); ground(c,1000); x=540
        sam(c,540,880,1.25,t,look=(lerp(-.9,0,ease(u/.2)),-.6*ease(u/.25)),pr=12,eyes=1.28,brow=1.2,mouth='open',mo=.3)
    else:
        v=(u-.30)/.70; j=(1-ease(v/.5))*14+3; cam(c,1.0+.30*ease(v),540,760,t+math.sin(t*50)*.002,j); sky(c,t,0,1100); hatch(c,-300,-300,1400,2000,26,.9,9,INK,.55,ln=900); house(c,60,1130,.55,0,1); house(c,1020,1130,.55,0,2); ground(c,1130)
        packer(c,540,700+(1-ease(v/.12))*-300,1.0,t,op=.45+.55*ease(v/.3)); 
        g=ease((v-.12)/.3)
        for k in(-1,1): twhand(c,540+k*lerp(700,400,g),1330-60*g,1.25,k*-.22,k,.20+.1*math.sin(t*6))
        speed(c,540,760,860,34,int(t*8)); full(c,rad(540,700,800,(0,(.34,.17,.08,.45)),(1,(0,0,0,0))),SCR)
    fl(c,t)
def s_sister(c,t,u,d):
    cam(c,1.0+.10*ease(u),540,860,t); rect(c,-300,-300,1700,2700,(.40,.24,.17)); hatch(c,-300,-300,1400,2400,24,.9,9,INK,.35,ln=900)
    for x in range(-240,1400,120): brush(c,[(x,-300),(x+3,900),(x,2400)],12,(.52,.34,.20),.7,t0=1,t1=1)
    Q=quad(c,[(130,200),(950,200),(950,1240),(130,1240)],INK,16)
    with clip(c,Q):
        sky(c,t,1,760); g=ease((u-.58)/.3)
        if g>0: packer(c,540+130,lerp(1000,440,g),.36,t,op=.5+.5*g)
        house(c,840,790,.42,0,1); house(c,240,790,.42,0,2); ground(c,770)
        snowman(c,330,1130,.62,t,boot=1); snowman(c,750,1130,.62,t,hat=1,off=.8); flakes(c,t,40,.8)
    for P in([(130,200),(950,200)],[(130,1240),(950,1240)],[(130,200),(130,1240)],[(950,200),(950,1240)],[(540,200),(540,1240)]): limb(c,[P[0],((P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2),P[1]],40,40,(.86,.80,.66),9)
    for k in(-1,1):
        Q=shape(c,[(540+k*560,120),(540+k*330,120),(540+k*370,600),(540+k*450,1000),(540+k*420,1420),(540+k*600,1420)],(.60,.20,.15),11)
        with clip(c,Q):
            for i in range(5): brush(c,[(540+k*(360+i*46),120),(540+k*(400+i*40),800),(540+k*(440+i*34),1430)],10,INK,.55)
    b=abs(math.sin(t*7))*26*(u>.55); y=1330-b
    torso(c,540,y+215,.95,'kid',250,t,back=1); poly(c,[(540+a*1.05,y+q*1.0) for a,q in[(-215,-60),(-190,-230),(0,-330),(190,-230),(215,-60),(180,120),(0,190),(-180,120)]],INK); c.save(); c.translate(540,y); c.scale(1.05,1.05); r=np.random.RandomState(2)
    curls(c,[(r.uniform(-190,190),r.uniform(-250,60),r.uniform(52,72)) for i in range(30)]+CURL); c.restore()
    for k in(-1,1): hand(c,540+k*330,1190+10*math.sin(t*3),1.0,k*.08,skin=SKIN,mir=-k)
    full(c,rad(540,700,900,(0,(.30,.30,.24,.35)),(1,(0,0,0,0))),SCR)
def s_two(c,t,u,d):
    # ends on the framing of the first shot, now with his hat and his eye
    z=ease(u/.40); k=cl((u-.46)/.16); cam(c,1.0+.10*ease((u-.5)/.5),500,840,t,3+(8 if .46<u<.54 else 0)); yard(c,t,dy=360*z); h=math.sin(t/1.75*2*pi)
    s=lerp(.95,2.6,z); X=lerp(740,570,z); Y=lerp(720,900,z)
    if z<.98: snowman(c,lerp(300,-700,z),lerp(1420,1900,z),lerp(.95,2.2,z),t,boot=1)
    if z<.98: ball(c,X,Y+s*520,s*240,s*200,1)
    ball(c,X,Y+s*270,s*200,s*170,2)
    head(c,X,Y-10*h,s,t,ey=k,hat=1,look=(math.sin(t*10)*.8,0) if u<.72 else (0,0),pr=12,blink_=1-ease((u-.55)/.05),off=.55,br=1); full(c,rad(120,1000,900,(0,(.40,.32,.18,.35)),(1,(0,0,0,0))),SCR); fl(c,t)
F=dict(breath=s_breath,nobody=s_nobody,boots=s_boots,warm=s_warm,eye=s_eye,run=s_run,others=s_others,pat=s_pat,turn=s_turn,sister=s_sister,two=s_two)
