exec(open('example_episodes.py').read().split('# ---------------- 1 lying')[0])
def F(d,**k): return {**d,**k}
def L(x,y,z,i,**k): return dict(x=x,y=y,z=z,i=i,**k)
import importlib.util
def lines(n):
    m=importlib.util.spec_from_file_location('s','/home/claude/scary-videos/ideas/'+n+'.py');q=importlib.util.module_from_spec(m);m.loader.exec_module(q);return [list(a) for a in q.L]
# ===== 06 the seventh one
cast=dict(me=dict(skin='#c98d63',shirt='#2f4a6d',pants='#1d2433',hair='short',hairColor='#20150f',hat='cap',hatColor='#22324d',badge=True))
cl=['#a8443f','#3f6ea8','#c9a23c','#4f8a5b','#8a5a9a','#c4723c']
for i in range(7): cast[f'm{i}']=dict(skin='#d9d5cb',shirt=cl[i%6],pants='#3b3f4a',hair='none',shoes='#8b8d94',dress=i in(1,4),stripe='#eee' if i==3 else None)
cast['m6'].update(shirt='#1b1c22',pants='#14151a')
row=[A(f'm{i}',-2.6+i*1.04,-4,face='none',anim='still',ry=.1*(i%3-1)) for i in range(6)]
col=[A(f'm{i}',-1.9,2-i*2.2,face='none',anim='still',ry=1.2) for i in range(6)]
desk=[dict(type='desk',x=0,z=.95,color='#3a3f4c'),dict(type='laptop',x=0,y=1.0,z=.95,ry=3.14)]
off=dict(wall='#39414f',window=False,ambI=.8)
sh=[S(0,'mall',C([1.2,2.6,8.5],[0,1.7,-6],[.3,2.0,5.2],[0,1.6,-6]),[A('me',0,1.2,ry=.2,face='happy',talk=1)],lights=[L(1,3.4,4.4,8,color='#ffe6c8'),L(0,4,-5,30,color='#a9c4ff',d=20),L(0,4,-14,30,color='#a9c4ff',d=20)],ambI=2.0,fogD=.025),
S(1,'mall',C([1.6,1.9,4.4],[-.2,1.5,0],[1.1,1.8,3.4],[-.2,1.5,0]),[A('me',-.2,.9,ry=2.7,face='flat',anim='point')],[dict(type='boxes',z=-.4,list=[[0,2,0,5,.2,.2,'#6b7280'],[0,3.6,0,5,.2,.2,'#6b7280'],[-1.2,1.8,0,.12,3.6,.14,'#8b93a3'],[0,1.8,0,.12,3.6,.14,'#8b93a3'],[1.2,1.8,0,.12,3.6,.14,'#8b93a3'],[0,1.6,.12,.5,.36,.12,'#c9a23c']])],hud=[dict(text='RULE 1',x=.5,y=.16,size=110,color='#ffd84d',rot=-.04)],lights=[L(1.5,3,2.8,8,color='#ffe6c8'),L(0,4,-3,18,color='#a9c4ff')],ambI=1.8),
S(2,'mall',C([-2.4,1.8,.6],[-1.8,1.6,-4],[2.4,1.8,.6],[1.8,1.6,-4],lin=1),row,hud=[dict(text='RULE 2',x=.5,y=.16,size=110,color='#ffd84d',rot=-.04)],lights=[L(0,3.8,-1,20,color='#dfe8ff')],ambI=1.7),
S(3,'mall',C([.6,1.9,-1.2],[.5,1.85,-4],[.55,1.9,-2.3],[.5,1.9,-4]),row,hud=[dict(text='RULE 3',x=.5,y=.16,size=110,color='#ff5a4a',rot=-.04)],lights=[L(1.6,2.6,-1.6,7,color='#dfe8ff',flicker=1,keys=[K(0,s=1),K(.72,s=1),K(.75,s=.1),K(.8,s=1),K(.9,s=1),K(.92,s=0)])],ambI=.7),
S(4,'mall',C([1.5,2.0,4.6],[-1.6,1.5,1.5],[1.5,2.0,-6.6],[-1.6,1.5,-9.5],lin=1),col,hud=[dict(text=str(i+1),x=.76,y=.22,size=240,color='#ffd84d',t0=a,t1=b) for i,(a,b) in enumerate([(.42,.52),(.52,.61),(.61,.70),(.70,.78),(.78,.86),(.86,1.01)])],lights=[L(1,3,2,12,color='#e4ebff'),L(1,3,-4,14,color='#e4ebff'),L(1,3,-10,12,color='#e4ebff')],ambI=1.7),
S(5,'mall',C([0,1.9,5.6],[0,1.6,0],[0,1.8,4.4],[0,1.6,0]),[A('me',0,0,face='laugh',anim='walk',keys=[K(0,z=-1.6,lin=1),K(1,z=1,lin=1)])]+[dict(a,z=-7) for a in row],lights=[L(1.2,2.8,3,7,color='#ffe6c8'),L(0,4,-4,22,color='#a9c4ff')],ambI=1.8),
F(S(6,'mall',C([3.6,4.4,1.2],[-.3,.9,-4.2],lin=1),row,cctv='CAM 1  SHOP FLOOR',lights=[L(0,4,-2,30,color='#dfeaff')],ambI=2.0,bloom=.25)),
F(S(7,'room',C([2.7,4.3,3.9],[.25,1.0,-.5],[2.4,4.0,3.3],[.3,1.1,-.6],fov=58),[A('me',0,.2,anim='type',face='flat'),A('m6',.55,-1.1,face='none',anim='still',s=1.08)],desk,**off,cctv='CAM 4  OFFICE',bloom=.25),lights=[L(0,3.2,1.6,22,color='#dfeaff')],ambI=2.0),
S(8,'room',C([-.1,1.75,3.7],[0,1.5,0],[-.05,1.8,2.9],[.05,1.62,0]),[A('me',0,.2,anim='type',face='shock',keys=[K(0,anim='type'),K(.4,anim='sit')]),A('m6',.75,-1.7,face='none',anim='still',s=1.1)],desk[:1],**{**off,'ambI':.55},lights=[L(-.6,1.6,1.9,5,color='#a9d0ff'),L(1.6,2.6,-.6,3,flicker=1)]),
F(S(9,'room',C([0,1.75,2.8],[.05,1.65,0],[.25,1.85,2.25],[.24,1.75,-.3]),[A('me',-.12,.2,anim='sit',face='shock'),A('m6',.62,-.85,face='none',anim='lean',s=1.0,keys=[K(0,z=-1.5,face='none'),K(.42,z=-.62,face='none'),K(.56,face='grin')])],[],**{**off,'ambI':.5}),lights=[L(-.5,1.7,2.0,5,color='#a9d0ff',keys=[K(0,s=1),K(.47,s=1),K(.5,s=.03),K(.55,s=.03),K(.56,s=1.3)]),L(1.0,2.2,1.0,4,keys=[K(0,s=.15),K(.55,s=0),K(.56,s=1.2)])],flash=.57,fadeOut=.93)]
save('06-the-seventh-one',dict(title='Never Count Seven',voice='am_michael',speed=.88,cine=True,ambience='hum',cast=cast,lines=lines('02-the-seventh-one'),shots=sh,sfx=[[1,.55,'lock'],[3,.72,'zap'],[3,.92,'zap'],[4,.44,'pop'],[4,.54,'pop'],[4,.63,'pop'],[4,.72,'pop'],[4,.80,'pop'],[4,.88,'pop'],[5,.1,'steps'],[6,.02,'zap'],[7,.02,'zap'],[7,.45,'boom'],[8,.05,'beat'],[8,.35,'beat'],[8,.65,'beat'],[9,.05,'riser'],[9,.56,'sting']]))
# ===== 07 the desert road
cast=dict(me=dict(skin='#c98d63',shirt='#6d7a4a',pants='#2f3340',hair='short',hairColor='#20150f',beard=True),man=dict(skin='#9aa39a',shirt='#14151b',pants='#14151b',hair='long',hairColor='#0c0c10',shoes='#9aa39a',big=1.22))
def drive(line,x,z0,z1,cz1=-2.0,extra=(),**k):
    kk=dict(keys=[K(0,z=z0,lin=1),K(1,z=z1,lin=1)]); 
    return S(line,'desert',C([-.3,1.75,5],[.2,1.35,-8],[-.3,1.75,cz1],[.2,1.35,-16],lin=1,shake=.012),[A('man',x,z0,**{**dict(ry=3.0,anim='walk',sp=4,face='flat'),**kk})],[dict(type='boxes',list=[[0,0,0,3.4,.5,.5,'#14161d',.15],[-.75,.38,-.1,.7,.12,.1,'#0c0d12',.05]],x=-.3,y=.72,z=4,keys=[K(0,z=3.9,lin=1),K(1,z=cz1-1.1,lin=1)])],lights=[L(-.3,1.6,1,30,d=26,color='#ffe9bf',decay=1.0),L(.3,1.4,-8,30,d=22,color='#ffe9bf',decay=1.1)],ambI=.75,fogD=.03,**k)
cab=lambda line,cam,acts,props=(),**k:S(line,'desert',cam,acts,[dict(type='cabin')]+list(props),**{**dict(ambI=.7,fogD=.03),**k})
me=lambda **k:A('me',-.68,-.12,**{**dict(y=.12),**dict(anim='drive',face='flat'),**k})
sh=[S(0,'desert',C([2.6,4.6,12],[0,1,-4],[1.6,3.2,5],[0,1,-12],lin=1),[],[dict(type='carb',keys=[K(0,z=2,lin=1),K(1,z=-5,lin=1)])],ambI=1.2,lights=[L(0,1.5,-9,24,d=20,color='#ffe2a8')],fogD=.018),
drive(1,2.7,-13,-14.5,-4),
cab(2,C([-1.9,1.75,2.5],[-.4,1.65,-.4],[-1.7,1.75,2.2],[-.3,1.65,-.4]),[me(face='worry'),A('man',2.6,-1.5,ry=-1.4,anim='still',face='flat',keys=[K(0,z=3.5,lin=1),K(1,z=-6.5,lin=1)])],lights=[L(-1.0,1.9,2.1,7,color='#d5e4ff'),L(2.4,2.3,.6,9,d=6)]),
drive(3,2.3,-12,-13,-4.2,hud=[dict(text='2:17 AM',x=.5,y=.17,size=110,color='#ff6a5a')]),
F(drive(4,2.1,-11,-11.6,-3.6),to=.60),
F(S(4,'void',C([0,1.4,3.7],[0,1.4,0],[0,1.4,3.2],[0,1.4,0],shake=.01),[],[dict(type='gauge',y=1.5),dict(type='needle',y=1.5,z=.05,keys=[K(0,rz=1.6),K(1,rz=-.45)])],bg=['#05060a','#0b0d14'],ambI=.8,floor='#05060a'),**{'from':.60}),
S(5,'desert',C([-.1,1.75,6],[.05,1.5,-8],[-.1,1.8,-7.2],[.05,1.9,-12],shake=.014),[A('man',.05,-11,anim='still',face='flat',keys=[K(0,face='void'),K(.55,face='void')])],lights=[L(0,1.6,1,26,d=24,color='#ffe9bf',decay=1),L(0,1.6,-7,22,d=16,color='#ffe9bf',decay=1.2)],ambI=.7,fogD=.03,flash=.97),
cab(6,C([.7,1.8,2.5],[-.6,1.65,-.2],[.4,1.8,2.1],[-.6,1.7,-.2]),[me(anim='phone',face='worry',talk=1)],[dict(type='boxes',x=-.12,y=1.78,z=.12,list=[[0,0,0,.09,.4,.24,'#0d0e12',.03]])],lights=[L(.4,1.9,1.9,7,color='#d5e4ff')]),
S(7,'void',C([0,1.6,2.9],[0,1.6,0],[0,1.6,2.3],[0,1.6,0]),[],[dict(type='boxes',y=1.6,list=[[0,0,-.06,1.25,2.3,.1,'#1b1d25',.12]]),dict(type='sign',text='DAD',w=1.0,h=.5,y=2.15,z=.02,bg='#101725',bd='#101725',color='#ffffff'),dict(type='sign',text='00:47',w=.8,h=.3,y=1.72,z=.02,bg='#101725',bd='#101725',color='#8fd0ff'),dict(type='ball',r=.17,color='#e0402f',y=.95,z=.02)],lights=[L(0,2,2,6)],bg=['#05060a','#0b0d14'],floor='#05060a',ambI=1.4),
cab(8,C([-.55,1.75,2.1],[-.66,1.75,-.2],[-.6,1.78,1.55],[-.67,1.8,-.2]),[me(face='worry',keys=[K(0,face='worry'),K(.62,face='shock')])],lights=[L(.1,2.0,1.9,6,color='#d5e4ff')],ambI=.55),
S(9,'void',C([0,1.7,2.3],[0,1.7,0],[0,1.7,1.5],[0,1.7,0]),[],[dict(type='boxes',y=1.7,list=[[0,0,-.08,1.7,.72,.1,'#5a5f70',.1],[0,0,-.02,1.56,.58,.02,'#18233d',.05],[0,.6,-.1,.1,.6,.08,'#5a5f70']])]+[dict(type='glow',color='#e8efff',r=.2,a=1,x=x,y=1.72,z=.05,keys=[K(0,vis=0),K(.62,vis=1)]) for x in(-.16,.16)],lights=[L(.6,2.2,2,4,color='#8fb8ff')],bg=['#05060a','#0b0d14'],floor='#05060a',ambI=1.2),
cab(10,C([-.05,1.95,2.7],[-.2,1.75,-.6],[.0,2.0,2.1],[-.1,1.85,-.9]),[me(face='shock',anim='drive',rx=0),A('man',.12,-1.7,y=.12,anim='still',face='grin',s=.92,keys=[K(0,z=-2.0,face='void'),K(.16,z=-1.75,face='grin'),K(.8,z=-.95)])],lights=[L(-.2,2.0,2.0,7,color='#d5e4ff'),L(.5,2.5,.7,7,color='#ffd9b8',keys=[K(0,s=.1),K(.14,s=.1),K(.18,s=1),K(.8,s=1),K(.84,s=.05),K(.87,s=1.3)])],ambI=.55,fadeOut=.93)]
save('07-the-desert-road',dict(title='Never Stop on the Desert Road',voice='am_fenrir',speed=.90,cine=True,ambience='road',cast=cast,lines=lines('03-the-desert-road'),shots=sh,sfx=[[1,.4,'boom'],[2,.45,'swoosh'],[3,.75,'swoosh'],[4,.55,'riser'],[5,.5,'boom'],[5,.85,'swoosh'],[6,.05,'phone'],[7,.1,'whisper'],[8,.6,'beat'],[8,.8,'beat'],[9,.58,'sting'],[10,.12,'boom'],[10,.82,'zap'],[10,.86,'sting']]))
# ===== 08 five seconds late
cast=dict(me=dict(skin='#d9a074',shirt='#c9b8e0',pants='#6f6390',hair='long',hairColor='#2a1a16'))
R=lambda **k:A('me',.25,.35,id='real',**{**dict(ry=3.14),**k})
V=lambda **k:A('me',k.pop('x',.25),-3.2,id='ref',ph=k.pop('ph',.9),**k)
ov=lambda a=[2.3,2.35,3.5],b=[2.0,2.25,2.9]:C(a,[-.05,1.75,-1.6],b,[-.1,1.8,-1.8])
br=dict(ambI=1.0); lt=[L(1.6,2.7,2.6,6,color='#ffe3b8'),L(-.6,3.0,-.3,8,color='#ffe3b8'),L(0,2.9,-2.0,6,color='#cfeaf2')]
dim=[L(.4,2.4,-1.9,3.4,color='#9fd4e6')]
sh=[S(0,'bath',ov(),[R(face='flat',anim='idle',keys=[K(0,anim='idle'),K(.25,anim='wave'),K(.62,anim='idle')]),V(face='flat',keys=[K(0,anim='idle'),K(.55,anim='wave')])],lights=lt,**br),
F(S(1,'bath',C([0,1.9,3.2],[0,1.8,.35],[0,1.9,2.7],[0,1.85,.35]),[A('me',0,.35,id='real',face='flat',ph=1.5,keys=[K(0,face='flat'),K(.66,face='sleep'),K(.82,face='flat')])],lights=[L(.6,2.4,2.2,6,color='#ffe3b8')],**br),to=.56),
F(S(1,'bath',C([0,1.95,1.2],[0,1.85,-2.6],[0,1.95,.5],[0,1.88,-2.6]),[V(x=0,face='flat',ph=1.6,keys=[K(0,face='flat'),K(.60,face='sleep'),K(.78,face='worry')])],lights=lt,**br),**{'from':.56}),
S(2,'bath',ov([2.4,2.6,3.2],[2.0,2.4,2.7]),[R(face='worry',keys=[K(0,anim='idle'),K(.1,anim='wave'),K(.35,anim='idle')]),V(face='flat',keys=[K(0,anim='idle'),K(.82,anim='wave')])],hud=[dict(text='1 SEC',x=.5,y=.16,size=110,color='#8fe0ff',t0=.44,t1=.70),dict(text='2 SEC',x=.5,y=.16,size=120,color='#ffd84d',t0=.70,t1=.80),dict(text='5 SEC',x=.5,y=.16,size=140,color='#ff5a4a',t0=.80)],lights=lt,**br),
F(S(3,'bath',ov(),[R(face='flat',anim='brush'),V(face='flat',anim='brush')],lights=lt,**br),to=.44),
F(S(3,'bath',C([.9,2.2,3.7],[-.1,1.75,-1.8],[.3,2.0,2.4],[0,1.8,-2.4]),[R(face='flat',anim='idle',keys=[K(0,anim='idle',ry=3.14),K(.42,ry=3.14,anim='walk'),K(.55,ry=1.57,x=0,lin=1),K(.95,x=3.4,ry=1.57,lin=1)]),V(face='flat',anim='brush')],lights=[L(0,3.0,-.3,9,color='#ffe3b8',keys=[K(0,s=1),K(.28,s=1),K(.30,s=0)]),L(.4,2.4,-1.9,3.2,color='#9fd4e6')],ambI=.7),**{'from':.44}),
S(4,'hallway',C([0,1.9,5.2],[0,1.6,0],[0,1.9,3.8],[0,1.7,0]),[A('me',0,0,face='flat',keys=[K(0,z=-4,anim='walk',face='flat',lin=1),K(.42,z=.2,anim='idle',face='shock',lin=1),K(.72,face='worry')])],lights=[L(.8,2.6,3.0,5,color='#fff0dc'),L(0,2,-10,12,color='#9fd4e6')],ambI=1.5),
S(5,'hallway',C([0,2,0],[0,1.6,-12],[0,1.9,-8.6],[0,1.6,-12],shake=.006),[],doorLit=False,lights=[L(0,2.8,-6,12,flicker=1,color='#cfe0ff',d=16)],ambI=2.2),
S(6,'bath',C([0,2.1,3.0],[0,1.85,-2.6],[0,2.0,.9],[0,1.88,-2.9]),[V(face='void',anim='still',ph=50,x=0)],lights=dim,ambI=.6,glass='#5a90a8'),
S(7,'bath',C([0,2.0,.4],[0,1.86,-2.9],[0,1.96,-.55],[0,1.9,-3.0]),[V(face='void',anim='still',ph=50,x=0,keys=[K(0,face='void'),K(.24,face='grin')])],hud=[dict(text=str(5-i),x=.5,y=.17,size=190,color='#ff5a4a',t0=.42+i*.115,t1=.42+(i+1)*.115) for i in range(5)],lights=[L(.5,2.3,-1.6,4,color='#9fd4e6')],ambI=.55),
S(8,'bath',C([0,1.9,2.6],[0,1.84,.35],[0,1.92,1.75],[0,1.88,.35],shake=.004),[A('me',0,.35,id='real',face='shock',anim='shiver',ph=50,keys=[K(0,face='shock'),K(.10,face='crysmile')])],lights=[L(-.5,2.2,2.0,4.5,color='#9fd4e6'),L(.9,1.5,1.4,2,color='#ff8a70')],ambI=.5,fadeOut=.93)]
save('08-five-seconds-late',dict(title='My Reflection Is Late',voice='af_heart',speed=.86,cine=True,ambience='drip',cast=cast,lines=lines('04-five-seconds-late'),shots=sh,sfx=[[1,.36,'pop'],[1,.82,'pop'],[2,.44,'pop'],[2,.7,'pop'],[2,.8,'boom'],[3,.02,'brush'],[3,.60,'lock'],[4,.4,'beat'],[5,.05,'steps'],[6,.05,'beat'],[6,.4,'beat'],[6,.75,'boom'],[7,.22,'whisper'],[7,.42,'tick'],[8,.08,'sting']]))
