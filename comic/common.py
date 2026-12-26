from eng import *
def cam(c,z=1,x=W/2,y=H/2,t=0,sh=3,rot=0):
    c.translate(W/2+sh*math.sin(t*1.9)+sh*.6*math.sin(t*3.3+1),H/2+sh*math.sin(t*2.3+2)); c.rotate(rot+sh*.0004*math.sin(t*1.3)); c.scale(z,z); c.translate(-x,-y)
def rect(c,x,y,w,h,col,a=1): c.rectangle(x,y,w,h); fill(c,col,a)
def quad(c,P,col,w=8): return shape(c,P,col,w,sp=False)
def txt(c,s,x,y,size,col,font='Archivo Black',edge=0,rot=0,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.select_font_face(font); c.set_font_size(size); w=c.text_extents(s)[4]; c.move_to(-w/2,size*.36); c.text_path(s)
    if edge: c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(edge); c.set_source_rgb(*INK); c.stroke_preserve()
    fill(c,col,a); c.restore()
def blink(t,p=2.6,o=1.1): return max(0,1-abs((t+o)%p-1.0)/.09)
def speed(c,x,y,R0,n=46,seed=0):
    r=np.random.RandomState(seed)
    for i in range(n):
        a=i/n*2*pi+r.uniform(-.05,.05); R=r.uniform(R0,R0*1.3); brush(c,[(x+math.cos(a)*1600,y+math.sin(a)*1600),(x+math.cos(a)*1100,y+math.sin(a)*1100),(x+math.cos(a)*R,y+math.sin(a)*R)],36,INK,.85,t0=1)
def body(c,x,y,s,col,style='jacket',w=330):
    c.save(); c.translate(x,y); c.scale(s,s); dk=mix(col,INK,.55)
    shape(c,[(-80,-90),(80,-90),(90,60),(-90,60)],mix(SKIN,SKD,.6),8)
    Q=shape(c,[(-90,-6),(0,60),(90,-6),(w*.85,50),(w*1.05,170),(w*1.15,900),(-w*1.15,900),(-w*1.05,170),(-w*.85,50)],col,10)
    with clip(c,Q):
        poly(c,[(70,-20),(120,200),(90,1000),(600,1000),(600,-20)],(.04,.05,.12),.5); hatch(c,60,80,170,800,20,-.8,6,INK,.5,ln=100)
        for k in(-1,1): brush(c,[(k*205,130),(k*155,260),(k*195,420)],9)
        brush(c,[(0,60),(4,400),(0,900)],8)
        if style=='uniform':
            shape(c,[(-26,60),(26,60),(40,330),(0,380),(-40,330)],(.06,.08,.14),6); shape(c,[(110,200),(168,190),(190,240),(150,300),(106,250)],(.90,.72,.28),7); brush(c,[(-210,215),(-150,205),(-90,212)],16,(.88,.85,.74),pw=.1)
        if style=='robe':
            for k in(-1,1): brush(c,[(k*80,0),(k*30,200),(0,420)],26,dk,pw=.2)
            brush(c,[(-400,470),(0,490),(400,470)],50,dk,pw=.05)
        if style=='jacket':
            for k in(-1,1): shape(c,[(k*150,430),(k*280,420),(k*285,560),(k*155,570)],mix(col,INK,.18),7)
    if style in('uniform','jacket'):
        for k in(-1,1): shape(c,[(k*88,-20),(0,62),(k*44,112),(k*150,36)],mix(col,(1,1,1),.12),8)
    c.restore()
def ghoul(c,x,y,s,rot=0,t=0,grin=1.,hair='lank',sk=PALE,look=(0,0),shut=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); r=np.random.RandomState(3)
    if hair: poly(c,[(-205,-140),(-150,-320),(0,-375),(150,-320),(205,-140),(235,330),(170,470),(-170,470),(-235,330)],INK)
    Q=shape(c,[(-165,-140),(-120,-270),(0,-310),(120,-270),(165,-140),(172,20),(140,190),(70,320),(0,350),(-70,320),(-140,190),(-172,20)],sk,11)
    with clip(c,Q):
        poly(c,[(50,-320),(80,-60),(120,60),(80,200),(40,380),(300,380),(300,-320)],(.22,.30,.34),.7); hatch(c,60,40,150,340,14,-.9,5,INK,.6,ln=80)
        for k in(-1,1): poly(c,[(k*165,90),(k*105,130),(k*88,215),(k*130,260),(k*180,200)],(.20,.25,.28),.65)
        for k in range(5): brush(c,[(-90+k*45,-190+abs(k-2)*8),(-84+k*45,-165),(-94+k*45,-140)],4,INK,.4)
    for k in(-1,1):
        poly(c,[(k*28,-40),(k*80,-92),(k*142,-50),(k*138,46),(k*80,84),(k*34,40)],(.13,.14,.18)); ell(c,k*84,2,50,60,(.01,.01,.02)); ex,ey=k*84+look[0]*20,6+look[1]*20; ell(c,ex,ey,46,46,rad(ex,ey,46,(0,(1,.9,.5,.45)),(1,(1,.9,.5,0)))); ell(c,ex,ey,12,12,(1,.95,.72))
        for q in range(3): brush(c,[(k*(60+q*20),78+q*4),(k*(62+q*21),130+q*10),(k*(58+q*22),170+q*22)],6,INK,.65)
    brush(c,[(-16,108),(-10,122),(-14,130)],9); brush(c,[(16,108),(10,122),(14,130)],9)
    if grin<=.05: brush(c,[(-72,214),(0,208),(72,216)],11); brush(c,[(-30,240),(0,244),(30,240)],5,INK,.5)
    else:
        g=grin; Q=shape(c,[(-135*g,150-24*g),(-70,186),(0,196),(70,186),(135*g,150-24*g),(92,232+20*g),(0,262+26*g),(-92,232+20*g)],(.05,.01,.02),8)
        with clip(c,Q):
            for k in range(-8,9):
                x0=k*17; yy=196-(k/8)**2*46*g; shape(c,[(x0-8,yy-22),(x0+8,yy-22),(x0+6,yy+30),(x0-6,yy+30)],(.84,.80,.60),3,sp=False,wb=.5); shape(c,[(x0-7,yy+38),(x0+7,yy+38),(x0+8,yy+110),(x0-8,yy+110)],(.72,.68,.50),3,sp=False,wb=.5)
        for k in(-1,1): brush(c,[(k*142*g,104),(k*158*g,130),(k*140*g,162)],8)
    if hair:
        for i in range(34):
            u=r.uniform(-1,1); sg=1 if u>0 else -1; x0=sg*(95+abs(u)*110); sw=math.sin(t*1.2+i)*12; brush(c,[(u*90,-330),(x0,-170+r.uniform(-20,40)),(x0*1.08+sw*.4,120),(x0*1.02+sw,r.uniform(330,560))],r.uniform(12,30),INK if i%4 else (.17,.24,.28),pw=.4)
    c.restore()
