"""Landscape (1920x1080) set library for the long videos. Uses comic/eng.py and comic/common.py."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../comic'))
import eng; eng.W,eng.H=1920,1080
import common; common.W,common.H=1920,1080
from common import *
W,H=1920,1080
WALL=(.15,.27,.29); WOOD=(.34,.19,.13); BR=(.88,.68,.28); RED=(.52,.13,.13); VEST=(.20,.40,.42); HW='Kalam'; TY='Special Elite'
def ident(c): c.identity_matrix(); c.scale(S.get('k',1),S.get('k',1))
def glow(c,x,y,r,col=(1,.80,.42),a=.5): full(c,rad(x,y,r,(0,col+(a,)),(1,col+(0,))),SCR)
def gl(c,x,y,r,col=(1,.80,.42),a=.5): # glow in scene coordinates
    c.save(); c.set_operator(SCR); c.rectangle(x-r,y-r,2*r,2*r); fill(c,rad(x,y,r,(0,col+(a,)),(1,col+(0,)))); c.restore()
def night_mul(c,a=.5,col=(.42,.52,.72)): full(c,col,MUL,a)
def rain(c,t,n=110,a=.32,x0=-300,x1=2300,y0=-200,y1=1300):
    r=np.random.RandomState(1)
    for i in range(n):
        x=r.uniform(x0,x1); y=y0+((r.rand()+t*(.9+.5*r.rand()))%1)*(y1-y0); l=r.uniform(40,90); brush(c,[(x,y),(x-l*.1,y+l*.5),(x-l*.2,y+l)],4,(.75,.88,.92),a,t0=.2,t1=.2)
# ---------- people
def sam(c,x,y,s,t,coat=0,**k):
    body(c,x,y+455*s,s*.95,(.36,.25,.17) if coat else VEST,'jacket' if coat else 'plain',330)
    if not coat:
        c.save(); c.translate(x,y+455*s); c.scale(s*.95,s*.95)
        shape(c,[(-92,-30),(0,56),(92,-30),(150,40),(40,150),(0,120),(-40,150),(-150,40)],(.86,.83,.72),8); shape(c,[(-60,84),(0,112),(60,84),(66,150),(0,126),(-66,150)],(.55,.14,.14),7); shape(c,[(150,240),(270,236),(272,290),(152,294)],BR,6); txt(c,'SAM',211,266,44,INK); c.restore()
    k.setdefault('blink',blink(t)); face(c,'teen',x,y,s,t=t,**k)
def woman(c,x,y,s,t,**k):
    body(c,x,y+440*s,s*.92,(.72,.50,.24),'robe',300); k.setdefault('blink',blink(t,3.1)); face(c,'girl',x,y,s,t=t,**k)
def keyshape(c,x,y,s,col=BR,rot=0,ink=6,bits=0,up=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    shape(c,[(-9,20),(9,20),(8,150),(-8,150)],col,ink,sp=False)
    for q in range(2): shape(c,[(8,104+q*24),(34+(bits+q)%2*8,104+q*24),(34+(bits+q)%2*8,118+q*24),(8,118+q*24)],col,ink*.8,sp=False)
    shape(c,[(math.cos(a)*34,-10+math.sin(a)*34) for a in np.linspace(0,2*pi,11)[:-1]],col,ink); ell(c,0,-10,15,15,INK); c.restore()
def bell_face(c,x,y,s,t=0,open_=1.,rot=0):
    """The Bellhop: smooth face, no eyes, a wide smile of brass keys"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); sk=PALE
    for k in(-1,1): shape(c,[(k*205,-30),(k*250,-50),(k*262,30),(k*236,90),(k*200,80)],mix(sk,INK,.15),9)
    P=[(-210,-60),(-190,-220),(-90,-310),(0,-325),(90,-310),(190,-220),(210,-60),(226,80),(204,220),(120,330),(0,362),(-120,330),(-204,220),(-226,80)]
    Q=shape(c,P,sk,12)
    with clip(c,Q):
        poly(c,[(70,-340),(110,-80),(160,60),(130,200),(60,380),(400,380),(400,-340)],(.22,.30,.34),.65); hatch(c,90,-60,220,330,15,-.9,5,INK,.5,ln=90)
        for k in(-1,1):
            poly(c,[(k*30,-60),(k*90,-96),(k*160,-66),(k*150,-4),(k*90,16),(k*36,-6)],(.40,.44,.42),.75); brush(c,[(k*40,-26),(k*95,-6),(k*152,-34)],7,INK,.55); brush(c,[(k*52,-66),(k*96,-80),(k*146,-60)],5,INK,.4)
        for q in range(5): brush(c,[(-100+q*50,-190),(-94+q*50,-168),(-102+q*50,-146)],4,INK,.35)
    brush(c,[(-14,62),(-10,78),(-16,88)],8); brush(c,[(14,62),(10,78),(16,88)],8)
    g=open_
    if g<.05: brush(c,[(-190,120),(-80,176),(0,186),(80,176),(190,120)],12)
    else:
        Q=shape(c,[(-206,96),(-110,150),(0,166),(110,150),(206,96),(192,150+70*g),(110,196+128*g),(0,206+142*g),(-110,196+128*g),(-192,150+70*g)],(.05,.01,.02),10)
        with clip(c,Q):
            for i in range(-4,5):
                x0=i*47; yt=146-(i/4)**2*46; keyshape(c,x0,yt+30,1.18 if i%2 else 1.26,mix(BR,INK,.14*(i%3)),.03*i,6,i)
        for k in(-1,1): brush(c,[(k*200,66),(k*222,96),(k*204,130)],10); brush(c,[(k*226,60),(k*250,100),(k*224,150)],6,INK,.6)
    # pillbox hat
    shape(c,[(-150,-285),(-158,-400),(0,-432),(158,-400),(150,-285),(0,-262)],RED,11); shape(c,[(-156,-318),(0,-296),(156,-318),(154,-282),(0,-258),(-154,-282)],BR,8); brush(c,[(-120,-380),(-60,-402),(10,-410)],12,(.85,.45,.38),.7)
    brush(c,[(-150,-290),(-196,-60),(-150,200),(-60,350)],6,INK,.7,t0=1,t1=.2); c.restore()
def bellhop(c,x,y,s,t=0,face_=0,walk=0,arm=None,bend=0,lean=0):
    """y = feet; about 1500 units tall. face_=0: turned away"""
    c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(t*3.2)*walk; sk=PALE; pn=(.10,.10,.15)
    for k in(-1,1):
        limb(c,[(k*60,-640),(k*66+a*k*30,-330),(k*70+a*k*60,-30)],104,70,pn,10); shape(c,[(k*70+a*k*60-52,-36),(k*70+a*k*60+40,-36),(k*70+a*k*60+62,6),(k*70+a*k*60-56,6)],INK,8)
    c.save(); c.translate(0,-640); c.rotate(bend); c.translate(0,640)
    for k in(-1,1):
        if arm and arm[0]==k: P=[(k*190,-1130),(k*330,-960+arm[2]*.3),(arm[1],arm[2])]
        else: P=[(k*190,-1130),(k*270,-780),(k*236-a*k*40,-330)]
        limb(c,P,104,68,RED,11); X,Y=P[-1]; an=math.atan2(P[-1][0]-P[-2][0],-(P[-1][1]-P[-2][1])); shape(c,[(X-40,Y-30),(X+40,Y-30),(X+42,Y+10),(X-42,Y+10)] if not(arm and arm[0]==k) else [(X-36,Y-36),(X+36,Y-36),(X+36,Y+36),(X-36,Y+36)],BR,8); hand(c,X+math.sin(an)*60,Y-math.cos(an)*60,1.0,an,fl=1.9,skin=sk,mir=-k,ink=9,spread=.14)
    Q=shape(c,[(-90,-1210),(90,-1210),(230,-1150),(240,-900),(190,-690),(200,-560),(0,-520),(-200,-560),(-190,-690),(-240,-900),(-230,-1150)],RED,12)
    with clip(c,Q):
        poly(c,[(60,-1250),(100,-900),(80,-500),(400,-500),(400,-1250)],(.08,.03,.08),.55); hatch(c,60,-1150,170,-560,20,-.8,7,INK,.5,ln=110); brush(c,[(-214,-1130),(-222,-900),(-180,-700)],16,(1,.62,.45),.6)
        if face_:
            for q in range(6):
                for k in(-1,1): ell(c,k*66,-1120+q*92,19,19,INK); ell(c,k*66,-1122+q*92,14,14,BR)
                brush(c,[(-66,-1120+q*92),(0,-1112+q*92),(66,-1120+q*92)],7,BR,.8)
        else: brush(c,[(0,-1200),(5,-900),(0,-540)],9)
        brush(c,[(-240,-690),(0,-668),(240,-690)],26,BR,pw=.05)
    for k in(-1,1): shape(c,[(k*150,-1186),(k*262,-1150),(k*268,-1096),(k*150,-1130)],BR,8)
    shape(c,[(-84,-1250),(84,-1250),(92,-1180),(0,-1160),(-92,-1180)],BR,8)
    if face_: bell_face(c,0,-1420,.62,t,face_)
    else:
        c.save(); c.translate(0,-1420); c.scale(.62,.62)
        for k in(-1,1): shape(c,[(k*200,-20),(k*250,-40),(k*258,40),(k*230,96),(k*196,84)],mix(sk,INK,.2),10)
        Q=shape(c,[(-205,-60),(-180,-230),(0,-320),(180,-230),(205,-60),(200,110),(130,260),(0,300),(-130,260),(-200,110)],mix(sk,INK,.12),12)
        with clip(c,Q):
            for i in range(-7,8): brush(c,[(i*14,-300),(i*28,-60),(i*25,140+20*(i%3))],7,INK,.55)
            poly(c,[(70,-340),(110,0),(60,320),(400,320),(400,-340)],(.12,.16,.2),.55)
        shape(c,[(-150,-265),(-158,-400),(0,-432),(158,-400),(150,-265),(0,-240)],RED,11); shape(c,[(-156,-300),(0,-276),(156,-300),(154,-262),(0,-238),(-154,-262)],BR,8); c.restore()
    c.restore(); c.restore()
# ---------- lobby
def elevator(c,x,y,w,h,op=0,needle=1.,inside=None,t=0,wall=0):
    """x,y = top left of the doorway"""
    if wall: return
    shape(c,[(x-46,y-40),(x+w+46,y-40),(x+w+46,y+h+6),(x-46,y+h+6)],BR,12,sp=False); shape(c,[(x-30,y-24),(x+w+30,y-24),(x+w+30,y+h+6),(x-30,y+h+6)],mix(BR,INK,.45),8,sp=False)
    Q=quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(.10,.07,.06),10)
    with clip(c,Q):
        if op>0:
            rect(c,x,y,w,h,lin(0,y,0,y+h,(0,(.78,.62,.36)),(1,(.34,.22,.14)))); 
            for q in range(5): brush(c,[(x+w*(q+.5)/5,y),(x+w*(q+.5)/5+2,y+h/2),(x+w*(q+.5)/5,y+h)],5,INK,.5,t0=1,t1=1)
            brush(c,[(x,y+h*.62),(x+w/2,y+h*.625),(x+w,y+h*.62)],16,BR,pw=.05,t0=1,t1=1); poly(c,[(x,y+h),(x+w,y+h),(x+w-30,y+h-70),(x+30,y+h-70)],(.16,.10,.09),sp=False)
            if inside: inside()
        g=op*w*.5
        for k in(0,1):
            X=x-g if k==0 else x+w/2+g; R_=quad(c,[(X,y),(X+w/2,y),(X+w/2,y+h),(X,y+h)],(.50,.36,.20),9)
            for q in range(3): brush(c,[(X+w*.12+q*w*.13,y+30),(X+w*.12+q*w*.13+1,y+h/2),(X+w*.12+q*w*.13,y+h-30)],7,mix(BR,INK,.25),.9)
            shape(c,[(X+w*.25,y+h*.30),(X+w*.42,y+h*.42),(X+w*.25,y+h*.54),(X+w*.08,y+h*.42)],BR,7,sp=False)
    # dial
    cx,cy=x+w/2,y-56; Q=shape(c,[(cx+math.cos(a)*150,cy-math.sin(a)*150) for a in np.linspace(0,pi,13)],(.90,.85,.66),11)
    for i in range(3): a=pi*(.80-.25*i); txt(c,str(i+1),cx+math.cos(a)*112,cy-math.sin(a)*112,46,INK)
    a=pi*(.80-.25*(needle-1)); brush(c,[(cx,cy),(cx+math.cos(a)*50,cy-math.sin(a)*50),(cx+math.cos(a)*100,cy-math.sin(a)*100)],16,(.75,.12,.10),t0=1,t1=.1); ell(c,cx,cy,15,15,INK)
def clock(c,x,y,r=86,h=3,m=7,t=0):
    ell(c,x,y,r+14,r+14,INK); ell(c,x,y,r+6,r+6,WOOD); ell(c,x,y,r-6,r-6,(.92,.88,.72))
    for i in range(12): a=i/12*2*pi; brush(c,[(x+math.cos(a)*r*.72,y+math.sin(a)*r*.72),(x+math.cos(a)*r*.78,y+math.sin(a)*r*.78),(x+math.cos(a)*r*.86,y+math.sin(a)*r*.86)],6,INK,t0=1,t1=1)
    for A,l,w in((2*pi*((h%12)/12+m/720)-pi/2,.45,11),(2*pi*m/60-pi/2,.70,8)): brush(c,[(x,y),(x+math.cos(A)*r*l*.5,y+math.sin(A)*r*l*.5),(x+math.cos(A)*r*l,y+math.sin(A)*r*l)],w,INK,t0=1)
    ell(c,x,y,8,8,(.7,.1,.1))
def keyboard(c,x,y,w,h,k412=0,t=0):
    shape(c,[(x-20,y-20),(x+w+20,y-20),(x+w+20,y+h+20),(x-20,y+h+20)],WOOD,12,sp=False); Q=quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(.24,.12,.09),7)
    for j in range(3):
        for i in range(12):
            X=x+w*(i+.5)/12; Y=y+h*(j+.12)/3.6; ell(c,X,Y,5,5,BR)
            if (i*5+j*7)%9: keyshape(c,X,Y+12,.42,mix(BR,INK,.15*((i+j)%3)),.05*math.sin(i*3+j),4)
    X=x+w*.5; Y=y+h*.86
    if k412: ell(c,X,Y-6,5,5,BR); keyshape(c,X,Y+5,.42,(1,.55,.25),.12*math.sin(t*3)*(k412<1.01),4); gl(c,X,Y+30,90,(1,.5,.2),.6)
def phone(c,x,y,s,up=0,ring=0,t=0):
    c.save(); c.translate(x+(math.sin(t*60)*3 if ring else 0),y); c.scale(s,s); co=(.13,.13,.17)
    shape(c,[(-150,0),(-120,-92),(-70,-120),(70,-120),(120,-92),(150,0),(160,26),(-160,26)],co,11); brush(c,[(-128,-10),(-104,-80),(-60,-108)],9,(.45,.5,.58),.8)
    ell(c,0,-44,58,52,INK); ell(c,0,-46,50,45,(.80,.76,.60)); ell(c,0,-46,18,17,co)
    for i in range(10): a=i/10*2*pi; ell(c,math.cos(a)*35,-46+math.sin(a)*31,7,7,INK)
    if not up:
        q=-6*abs(math.sin(t*50)) if ring else 0
        shape(c,[(-178,-150+q),(-150,-196+q),(0,-206+q),(150,-196+q),(178,-150+q),(170,-106+q),(108,-108+q),(96,-150+q),(-96,-150+q),(-108,-108+q),(-170,-106+q)],co,11); brush(c,[(-140,-180+q),(0,-194+q),(110,-186+q)],9,(.45,.5,.58),.8)
    c.restore()
def lamp(c,x,y,s=1,on=1):
    c.save(); c.translate(x,y); c.scale(s,s); shape(c,[(-60,0),(60,0),(40,-22),(-40,-22)],BR,9); limb(c,[(0,-20),(4,-90),(0,-170)],16,16,BR,7); shape(c,[(-120,-150),(-70,-240),(70,-240),(120,-150),(0,-136)],(.20,.52,.36) if on else (.10,.22,.18),11); brush(c,[(-86,-170),(-52,-222),(0,-228)],10,(.6,.9,.6),.7); c.restore()
    if on: gl(c,x,y-110*s,430*s,(1,.80,.40),.55)
def plant(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i in range(9): a=-1.2+i*.3; L=230+40*(i%3); brush(c,[(0,-90),(math.sin(a)*L*.5,-90-math.cos(a)*L*.7),(math.sin(a+.1*math.sin(t+i)*.3)*L,-90-math.cos(a)*L)],46,INK,t0=.2,pw=.7); brush(c,[(0,-90),(math.sin(a)*L*.5,-90-math.cos(a)*L*.7),(math.sin(a+.1*math.sin(t+i)*.3)*L*.96,-90-math.cos(a)*L*.96)],30,(.20,.44,.30) if i%2 else (.14,.34,.27),t0=.2,pw=.7)
    shape(c,[(-80,-110),(80,-110),(58,20),(-58,20)],(.62,.30,.18),11); c.restore()
def desk(c,x=820,y=720,w=960):
    Q=shape(c,[(x,y),(x+w,y),(x+w-24,y+460),(x+24,y+460)],(.38,.21,.14),13,sp=False)
    with clip(c,Q):
        for i in range(6): quad(c,[(x+50+i*w/6.2,y+70),(x+w/6.2+20+i*w/6.2,y+70),(x+w/6.2+20+i*w/6.2,y+330),(x+50+i*w/6.2,y+330)],(.30,.16,.11),8)
        poly(c,[(x+w*.6,y),(x+w,y),(x+w,y+500),(x+w*.7,y+500)],INK,.35)
    shape(c,[(x-34,y-34),(x+w+34,y-34),(x+w+34,y+22),(x-34,y+22)],(.52,.31,.18),12,sp=False); brush(c,[(x,y-22),(x+w/2,y-20),(x+w,y-22)],8,(.95,.72,.42),.7)
def front(c,x,y,w,h,t,void=0):
    shape(c,[(x-30,y-30),(x+w+30,y-30),(x+w+30,y+h),(x-30,y+h)],WOOD,12,sp=False)
    for k in(0,1):
        X=x+k*w/2; Q=quad(c,[(X+14,y+10),(X+w/2-14,y+10),(X+w/2-14,y+h*.72),(X+14,y+h*.72)],(.02,.03,.05) if void else lin(0,y,0,y+h,(0,(.05,.11,.18)),(1,(.16,.28,.32))),9)
        with clip(c,Q):
            if not void: ell(c,x+w*.3,y+h*.3,60,60,(1,.85,.5),.35)
            rain(c,t,26,.5,x-20,x+w+40,y-40,y+h)
        ell(c,x+w/2+(k*2-1)*20,y+h*.5,9,20,BR)
def lobby(c,t,ele=0,needle=1.,inside=None,nodoor=0,k412=0,h=3,m=7,up=0,ring=0,person=None,front_=None,coffee=1,book=0,coat=0,dim=0):
    rect(c,-1300,-300,4000,1500,lin(0,-100,0,900,(0,mix(WALL,INK,.35)),(.6,WALL),(1,mix(WALL,INK,.2))))
    for i in range(-17,34): brush(c,[(i*74,-200),(i*74+2,300),(i*74,760)],14 if i%2 else 5,mix(WALL,INK,.25) if i%2 else (.45,.50,.38),.55,t0=1,t1=1)
    rect(c,-1300,-300,4000,330,mix(WALL,INK,.6),.6)
    shape(c,[(-1300,690),(2500,690),(2500,900),(-1300,900)],(.26,.14,.11),11,sp=False)
    for i in range(-9,18): quad(c,[(i*140+16,720),(i*140+124,720),(i*140+124,850),(i*140+16,850)],(.32,.18,.13),6)
    Q=quad(c,[(-1300,880),(2500,880),(2500,1500),(-1300,1500)],(.17,.13,.13),10)
    with clip(c,Q):
        for j in range(5):
            y0,y1=880+j**1.5*46,880+(j+1)**1.5*46
            for i in range(-22,18):
                if (i+j)%2: f=lambda x,y:(960+(x)*(1+(y-880)/420),y); poly(c,[f(i*110,y0),f(i*110+110,y0),f(i*110+110,y1),f(i*110,y1)],(.52,.42,.28),.75,sp=False)
    if nodoor: pass
    else: elevator(c,190,300,330,590,ele,needle,inside,t); front(c,-420,300,440,590,t)
    clock(c,690,250,88,h,m)
    keyboard(c,960,140,640,280,k412,t)
    if coat: limb(c,[(1690,330),(1700,480),(1690,700)],16,16,WOOD,8); shape(c,[(1620,350),(1690,330),(1760,350),(1790,640),(1730,700),(1640,696),(1590,640)],(.30,.24,.18),11); brush(c,[(1690,350),(1694,520),(1688,690)],8)
    plant(c,1900,900,1.0,t)
    if person: person()
    desk(c); phone(c,1010,690,.72,up,ring,t); lamp(c,1640,690,.95)
    if coffee: 
        shape(c,[(1180,640),(1250,640),(1244,692),(1186,692)],(.86,.82,.70),8); c.new_path(); c.arc(1256,664,17,-1.4,1.5); c.set_line_width(9); c.set_source_rgb(*INK); c.stroke()
        for q in range(2): brush(c,[(1204+q*22,628),(1212+q*22+math.sin(t*2+q)*8,596),(1202+q*22,560)],7,(.9,.9,.85),.45)
    if book: shape(c,[(1300,690),(1410,672),(1520,690),(1514,664),(1410,646),(1306,664)],(.90,.84,.66),9); brush(c,[(1410,648),(1412,660),(1410,674)],7)
    if front_: front_()
    if dim: night_mul(c,dim)
# ---------- outside
def hotel(c,t,lit4=0,sign=1,void=0,count=0,flick=1):
    if void: rect(c,-500,-400,3000,2000,(.015,.02,.035))
    else:
        rect(c,-500,-400,3000,2000,lin(0,-100,0,900,(0,(.03,.07,.13)),(1,(.16,.30,.34)))); ell(c,1580,190,420,420,rad(1580,190,420,(0,(1,.95,.65,.45)),(1,(1,.95,.65,0)))); ell(c,1580,190,92,92,(.96,.90,.66)); ell(c,1550,206,18,15,(.80,.74,.52)); ell(c,1612,168,12,10,(.80,.74,.52))
        for i in range(5): ell(c,-200+((i*560+t*14)%2500),120+i*70,330,30,(.05,.12,.17),.7)
        r=np.random.RandomState(5)
        for i in range(9): x=-260+i*290; h=r.uniform(220,420); shape(c,[(x,900-h),(x+240,900-h+r.uniform(-20,20)),(x+240,1100),(x,1100)],(.07,.14,.18),8,sp=False)
        quad(c,[(-500,930),(2500,930),(2500,1500),(-500,1500)],(.10,.13,.16),9)
        for i in range(8): brush(c,[(-300+i*330,980+20*(i%3)),(-180+i*330,984+20*(i%3)),(-60+i*330,980+20*(i%3))],8,(.45,.50,.45),.4)
    B=(.33,.20,.17) if not void else (.07,.05,.06)
    if lit4:
        q=lit4; c.save(); c.push_group(); quad(c,[(560,40),(1360,40),(1360,230),(560,230)],mix(B,INK,.35),12)
        for i in range(6): win(c,626+i*118,84,76,104,1 if i==4 else 0,t)
        c.pop_group_to_source(); c.paint_with_alpha(q); c.restore()
    if not void:
        shape(c,[(560,230),(1360,230),(1360,960),(560,960)],B,14,sp=False)
        for j in range(16):
            for i in range(9): 
                if (i*7+j*3)%5==0: x=570+i*90+(j%2)*40; brush(c,[(x,250+j*44),(x+26,251+j*44),(x+54,250+j*44)],7,INK,.45)
        shape(c,[(530,196),(1390,196),(1374,246),(546,246)],(.44,.28,.20),12,sp=False)
        for j in range(3):
            for i in range(6): win(c,626+i*118,286+j*158,76,108,((i*3+j*5)%7)<2,t)
        shape(c,[(860,770),(1060,770),(1060,960),(860,960)],(.90,.66,.32),12,sp=False); brush(c,[(960,772),(962,860),(960,958)],9,t0=1,t1=1); shape(c,[(820,756),(1100,756),(1130,796),(790,796)],RED,11,sp=False); gl(c,960,870,300,(1,.75,.35),.5)
    # sign
    on=sign and not(flick and math.sin(t*9)*math.sin(t*2.3)>.72)
    shape(c,[(1392,300),(1500,300),(1500,740),(1392,740)],(.12,.07,.09),12,sp=False)
    for i,q in enumerate('HOTEL'): txt(c,q,1446,352+i*84,80,(1,.36,.26) if on else (.35,.12,.12))
    if on: gl(c,1446,520,420,(1,.25,.16),.5)
def win(c,x,y,w,h,on,t):
    quad(c,[(x-8,y-8),(x+w+8,y-8),(x+w+8,y+h+8),(x-8,y+h+8)],(.55,.42,.28),7); quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(1,.80,.40) if on else (.10,.17,.22),7); brush(c,[(x+w/2,y),(x+w/2+1,y+h/2),(x+w/2,y+h)],6,t0=1,t1=1); brush(c,[(x,y+h*.45),(x+w/2,y+h*.45+1),(x+w,y+h*.45)],6,t0=1,t1=1)
    if on: gl(c,x+w/2,y+h/2,120,(1,.75,.35),.4)
# ---------- close shots
def deskclose(c,t):
    rect(c,-300,-300,2600,700,mix(WALL,INK,.45)); 
    for i in range(-3,28): brush(c,[(i*90,-200),(i*90,100),(i*90,380)],12,mix(WALL,INK,.65),.6,t0=1,t1=1)
    quad(c,[(-400,370),(2400,370),(2400,1500),(-400,1500)],(.42,.24,.15),13); r=np.random.RandomState(3)
    for i in range(26): x,y=r.uniform(-200,1900),r.uniform(400,1100); l=r.uniform(100,420); brush(c,[(x,y),(x+l/2,y+r.uniform(-6,6)),(x+l,y)],6,(.26,.13,.09),.8)
def board(c,t,n=37,blinkk=1,pencil=1,single=None,x=300,y=70,w=1320,h=700):
    shape(c,[(x-40,y-40),(x+w+40,y-40),(x+w+40,y+h+40),(x-40,y+h+40)],WOOD,14,sp=False); Q=quad(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(.13,.14,.17),9)
    if single:
        o=math.sin(t*7)>-.3; ell(c,x+w/2,y+h*.42,60,60,INK); ell(c,x+w/2,y+h*.42,48,48,(1,.78,.30) if o else (.45,.30,.14)); 
        if o: gl(c,x+w/2,y+h*.42,420,(1,.7,.25),.6)
        quad(c,[(x+w/2-250,y+h*.62),(x+w/2+250,y+h*.62),(x+w/2+250,y+h*.62+110),(x+w/2-250,y+h*.62+110)],(.90,.85,.68),8); txt(c,single,x+w/2,y+h*.62+58,70,INK,TY); return
    for j in range(3):
        for i in range(12):
            X=x+w*(i+.5)/12; Y=y+h*(.14+.235*j); ell(c,X,Y,25,25,INK); ell(c,X,Y,18,18,(.42,.36,.26)); quad(c,[(X-38,Y+38),(X+38,Y+38),(X+38,Y+76),(X-38,Y+76)],(.88,.83,.66),5); txt(c,f'{j+1}{i+1:02d}',X,Y+59,32,INK,TY)
    if n>36:
        X,Y=x+w*.5,y+h*.845; o=blinkk and math.sin(t*7)>-.3; ell(c,X,Y,29,29,INK); ell(c,X,Y,21,21,(1,.45,.20) if o else (.45,.20,.14))
        if o: gl(c,X,Y,300,(1,.4,.15),.7)
        if pencil: txt(c,'412',X+100,Y+6,66,(.80,.80,.74),HW,rot=-.06)
def paper(c,x,y,w,h,rot=0,col=(.90,.84,.66)):
    c.save(); c.translate(x,y); c.rotate(rot); Q=shape(c,[(-w/2,-h/2),(0,-h/2+6),(w/2,-h/2),(w/2+4,0),(w/2,h/2),(0,h/2-5),(-w/2,h/2),(-w/2-4,0)],col,11,n=5)
    with clip(c,Q): poly(c,[(-w,h*.3),(w,-h*.1),(w,h),(-w,h)],(.70,.58,.38),.28); brush(c,[(-w/2,4),(0,-6),(w/2,3)],5,(.62,.52,.36),.8,t0=1,t1=1)
    c.restore()
def write(c,lines,u0,u,size,x,y,lh,col=(.10,.11,.20)):
    """handwriting that appears as u goes 0..1"""
    n=sum(len(l) for l in lines); k=int(n*cl(u)); c.select_font_face(HW); c.set_font_size(size); c.set_source_rgb(*col)
    for i,l in enumerate(lines):
        if k<=0: break
        c.move_to(x,y+i*lh); c.show_text(l[:k]); k-=len(l)
def hall(c,t,phones=0,lit=1):
    rect(c,-600,-400,3200,2000,(.08,.09,.13)); vx,vy=960,470; G=lambda x,y,k:(vx+(x-vx)*k,vy+(y-vy)*k)
    poly(c,[(-900,1700),(2820,1700),G(2820,1700,.12),G(-900,1700,.12)],(.36,.12,.12),sp=False); poly(c,[(-900,-700),(2820,-700),G(2820,-700,.12),G(-900,-700,.12)],(.13,.13,.17),sp=False)
    for i in range(1,13): k=1.05*.80**i; p,q=G(-500,1700,k),G(2420,1700,k); 
    for i in range(12):
        k=1.0*.78**i; k2=k*.90
        for s_ in(-3,-1,1,3): X=960+s_*330; a,b,d=G(X,1700,k),G(X+130,1700,(k+k2)/2),G(X,1700,k2); e=G(X-130,1700,(k+k2)/2); poly(c,[a,b,d,e],(.86,.62,.28),.55,sp=False)
    ks=[1.5*.72**i for i in range(9)]
    for i in range(8):
        a,b=ks[i],ks[i+1]
        for s_ in(-1,1):
            xo=960+s_*1150; quad(c,[G(xo,-700,a),G(xo,-700,b),G(xo,1700,b),G(xo,1700,a)],mix(WALL,INK,.12+.07*i),max(2,9*a)); q=lambda u,y:G(xo,y,a+(b-a)*u)
            quad(c,[q(0,1100),q(1,1100),q(1,1700),q(0,1700)],mix((.30,.16,.12),INK,.06*i),max(2,7*a))
            quad(c,[q(.22,40),q(.72,40),q(.72,1700),q(.22,1700)],mix(BR,INK,.35+.05*i),max(2,8*a),); quad(c,[q(.27,90),q(.67,90),q(.67,1700),q(.27,1700)],mix((.44,.22,.14),INK,.05*i),max(2,7*a)); p=q(.60,900); ell(c,p[0],p[1],20*a,24*a,BR)
            p=q(.47,330); 
            if a>.25: txt(c,f'4{i*2+(1 if s_<0 else 2):02d}',p[0],p[1],78*a,BR,TY)
            p=q(.90,330); fl=lit*(.85+.15*math.sin(t*13+i*2+s_)); ell(c,p[0],p[1],34*a,46*a,INK); ell(c,p[0],p[1],27*a,38*a,(1,.82,.45)); gl(c,p[0],p[1],420*a,(1,.72,.32),.42*fl)
            if phones: p=q(.47,1500); gl(c,p[0],p[1],300*a,(1,.5,.2),.5*(math.sin(t*20+i*2+s_)>.0))
    k=ks[8]; quad(c,[G(-190,-700,k*1.0),G(2110,-700,k),G(2110,1700,k),G(-190,1700,k)],mix(WALL,INK,.55),5)
    return G,ks
def cab(c,t,floor=1.,person=None,lit=4):
    """inside the elevator"""
    rect(c,-400,-300,2800,1700,lin(0,0,0,1080,(0,(.70,.52,.30)),(1,(.30,.18,.12))))
    for i in range(-2,17): brush(c,[(i*130,-200),(i*130+2,500),(i*130,1300)],9,INK,.55,t0=1,t1=1)
    for i in range(-2,16): shape(c,[(i*130+65,250),(i*130+105,330),(i*130+65,410),(i*130+25,330)],mix(BR,INK,.15),7,sp=False)
    brush(c,[(-300,700),(960,706),(2200,700)],34,INK,t0=1,t1=1,pw=.05); brush(c,[(-300,698),(960,704),(2200,698)],22,BR,t0=1,t1=1,pw=.05)
    if person: person()
def panel(c,x,y,s,glow4=0,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); Q=shape(c,[(-130,-330),(130,-330),(130,330),(-130,330)],(.72,.54,.24),13,sp=False); brush(c,[(-108,-310),(-112,0),(-108,310)],10,(1,.88,.55),.7)
    for q in((-105,-305),(105,-305),(-105,305),(105,305)): ell(c,*q,10,10,INK)
    for i in range(4):
        Y=220-i*146; n=i+1; ell(c,0,Y,62,62,INK); on=n==4 and glow4; ell(c,0,Y,51,51,(1,.62,.25) if on else (.88,.84,.70) if n<4 else (.72,.62,.42))
        if n<4: txt(c,str(n),0,Y,66,INK,TY)
        else: ell(c,3,Y+3,32,30,(.60,.50,.32),.7); txt(c,'4',0,Y,66,INK,TY,a=.32); 
    if glow4: 
        gl(c,0,220-3*146,260,(1,.55,.2),.7*glow4)
    c.restore()
