import json
def save(d,e): json.dump(e,open(f'/home/claude/scary-videos/episodes/{d}/episode.json','w'),indent=1,ensure_ascii=False)
def A(who,x=0,z=0,**k): return dict(who=who,x=x,z=z,**k)
def K(t,**k): return dict(t=t,**k)
def S(line,set,cam,actors=(),props=(),**k): return dict(line=line,set=set,cam=cam,actors=list(actors),props=list(props),**k)
def C(p,l,p2=None,l2=None,**k):
    d=dict(p=p,l=l,**k)
    if p2:d['p2']=p2
    if l2:d['l2']=l2
    return d
# ---------------- 1 lying
cast=dict(me=dict(skin='#b97a50',shirt='#2ec4b6',stripe='#ffffff',pants='#33415c',hair='spiky',hairColor='#2b1d18'),
 kid=dict(skin='#e8b48c',shirt='#ff9f1c',pants='#5a4a78',hair='bob',hairColor='#7a3b1d'),
 mom=dict(skin='#b97a50',shirt='#e76f9b',pants='#6a4c93',hair='bun',hairColor='#2b1d18',dress=True),
 man=dict(skin='#8d5a3b',shirt='#f4d35e',pants='#264653',hair='afro',hairColor='#1f1512'),
 old=dict(skin='#e8b48c',shirt='#6d9f71',pants='#7a5c3e',hair='bald',hairColor='#dddddd',mustache=True,glasses=True),
 mayor=dict(skin='#eebf9a',shirt='#2b2d42',pants='#2b2d42',hair='bald',hairColor='#8a8a8a',mustache=True,hat='tophat',sash='#d62839',tie='#d62839'))
crowd=[A('kid',-2.4,1.5,ry=3.1,id='c1'),A('old',-1.1,1.9,ry=3.14,id='c2'),A('man',1.2,1.7,ry=3.2,id='c3'),A('mom',2.5,1.4,ry=3.1,id='c4')]
def cr(f,an='idle',**k): return [dict(a,face=f,anim=an,ph=i*.7,**k) for i,a in enumerate(crowd)]
lines=[['a',"I live in a town where every lie makes you float.",.30],
['b',"Small lie? Your feet leave the ground.",.25],
['c',"Big lie? You hit the ceiling.",.40],
['d',"So here, everybody tells the truth.",.25],
['e',"Except the mayor. He never floats. Not even once.",.35],
['f',"People say he's the most honest man alive.",.35],
['g',"But I noticed something. His boots are made of iron.",.45],
['h',"So before his big speech, I untied them.",.45],
['i',"He smiled and said: I have never stolen a single dollar.",.80],
['j',"That was three weeks ago.",.35],
['k',"Sometimes, the pilots wave at him.",1.5]]
sh=[S(0,'street',C([0,2.2,8.2],[0,1.5,0],[0,1.9,6],[0,1.5,0]),[A('me',0,2,face='happy',anim='talk',talk=1,ry=.1),A('man',-2.6,.6,face='worry',anim='float',keys=[K(0,y=.2),K(1,y=2.6)],ry=.5),A('kid',2.6,.4,face='shock',anim='float',keys=[K(.2,y=0),K(1,y=1.6)],ry=-.5,ph=1)]),
S(1,'room',C([0,1.7,5.4],[0,1.25,0],[.2,.9,4.6],[0,.8,0]),[A('kid',-.75,0,ry=.7,face='smile',keys=[K(0,y=0,face='smile'),K(.4,y=0,face='shock',anim='float'),K(.75,y=.45)]),A('mom',.95,0,ry=-.7,face='flat')],
 [dict(type='bubble',text='I ate my\nbroccoli.',w=1.8,h=.9,x=-.7,y=2.95,z=.3,keys=[K(0,s=.01),K(.08,s=1),K(.4,s=1),K(.45,s=.01)])],wall='#9ad1c5'),
S(2,'room',C([0,1.6,6.6],[0,1.9,0],[0,1.2,6.2],[0,2.6,0]),[A('man',0,0,face='smug',keys=[K(0,y=0,face='smug',anim='talk'),K(.38,y=0,face='shock',anim='panic'),K(.62,y=2.75),K(1,y=2.7)]),A('mom',-2,-.6,ry=.8,face='shock'),A('old',2,-.6,ry=-.8,face='shock')],
 [dict(type='bubble',text='I read the\nterms & conditions.',w=2.7,h=1,x=.2,y=3.1,z=.6,keys=[K(0,s=1),K(.38,s=1),K(.45,s=.01)])],wall='#f2a07b',hud=[dict(text='BONK!',x=.5,y=.17,size=150,color='#ffd84d',t0=.62,rot=-.1)]),
S(3,'street',C([-1.5,1.9,7.4],[0,1.4,0],[1.5,1.9,7.2],[0,1.4,0]),[A('old',-1.3,1.6,ry=.8,face='flat',anim='talk'),A('mom',.9,1.6,ry=-.8,face='angry')],
 [dict(type='bubble',text='Your baby\nis ugly.',w=2,h=.95,x=-1.1,y=3,z=1.7),dict(type='bubble',text='I know.',w=1.4,h=.6,x=1,y=3,z=1.7,keys=[K(0,s=.01),K(.5,s=.01),K(.58,s=1),K(1,s=1)])]),
S(4,'plaza',C([0,2.8,8.6],[0,2,-3],[0,2.7,5.5],[0,2.1,-3]),[A('mayor',0,-3.2,y=.7,face='smug',anim='wave',talk=1)]+cr('happy','cheer'),shadowSize=11),
S(5,'plaza',C([-1.6,2.6,.6],[0,2.1,-3.2],[1.2,2.5,.2],[0,2.1,-3.2]),[A('mayor',0,-3.2,y=.7,face='smug',anim='idle')],hud=[dict(text='MOST HONEST\nMAN ALIVE',x=.5,y=.17,size=92,color='#ffd84d',bg='#8c1c2c',t0=.3,rot=-.05)]),
S(6,'plaza',C([0,2.4,1.4],[0,2,-3.2],[.6,1.35,-.9],[0,1,-3.1]),[A('mayor',0,-3.2,y=.7,face='smug'),A('me',2.2,.2,ry=2.6,face='bored')],[dict(type='boots',x=0,y=.7,z=-3.2),dict(type='label',text='500 KG',x=0,y=1.02,z=-2.7,w=.62,h=.2,color='#ffd84d')],hud=[dict(text='?!',x=.78,y=.2,size=170,color='#ffd84d',t0=.62)]),
S(7,'plaza',C([1.6,1.8,.2],[.2,1.2,-3.2],[1,1.5,-.6],[.1,1,-3.1]),[A('mayor',0,-3.2,y=.7,face='happy',anim='wave'),A('me',.95,-2.6,y=.7,ry=-2.0,face='smug',anim='crouch')],[dict(type='boots',x=0,y=.7,z=-3.2)]),
{**S(8,'plaza',C([0,2.3,1.6],[0,2.1,-3.2],[0,2.2,.4],[0,2.2,-3.2]),[A('mayor',0,-3.4,y=.7,face='smug',anim='talk',talk=1)],[dict(type='podium',x=0,y=.7,z=-2.7)]),'to':.70},
{**S(8,'plaza',C([0,1.9,6.4],[0,2.6,-3],[0,1.3,7],[0,8.4,-3],shake=.012),[A('mayor',0,-3.2,y=.7,face='shock',anim='panic',keys=[K(0,y=.7),K(.18,y=1.1),K(1,y=12)])]+cr('shock'),[dict(type='boots',x=0,y=.7,z=-3.2)],shadowSize=12),'from':.70},
S(9,'sky',C([0,.4,9],[0,0,0],[0,.6,7],[0,.2,0]),[A('mayor',0,0,y=-1,face='cry',anim='float',keys=[K(0,x=-.5,rz=.1),K(1,x=.5,rz=-.15)])],hud=[dict(text='3 WEEKS LATER',x=.5,y=.16,size=92,bg='#ffd84d',color='#1d1a24')]),
S(10,'sky',C([0,.5,9],[0,.2,0],[0,.4,7.6],[0,.2,0]),[A('mayor',1.1,0,y=-1.9,face='bored',anim='float',keys=[K(0,anim='float',face='cry'),K(.45,anim='wave',face='bored')])],[dict(type='plane',y=1.7,z=-1,keys=[K(0,x=-6,lin=1),K(1,x=3.2,lin=1)])])]
save('02-lying-makes-you-float',dict(sfx=[[0,.5,'up'],[1,.4,'boing'],[2,.38,'up'],[2,.62,'bonk'],[3,.5,'ding'],[4,.15,'cheer'],[5,.3,'ding'],[6,.55,'clang'],[7,.45,'sneak'],[8,.70,'up'],[8,.74,'gasp'],[9,.05,'ding'],[10,.05,'plane'],[10,.72,'end']],title='In This Town, Lies Make You Float',voice='am_puck',speed=.98,mood='bouncy',cast=cast,lines=lines,shots=sh))
# ---------------- 2 shadow
cast=dict(me=dict(skin='#d9a074',shirt='#ff6b6b',pants='#3d5a80',hair='short',hairColor='#5b3218'),sh=dict(shadow=True,shirt='#000',hair='short'),
 shg=dict(shadow=True,hair='bun',dress=True),teach=dict(skin='#8d5a3b',shirt='#457b9d',pants='#1d3557',hair='bob',hairColor='#1b1412',glasses=True),
 k1=dict(shadow=True,hair='afro'),k2=dict(shadow=True,hair='spiky'),boss=dict(skin='#eebf9a',shirt='#fff',tie='#d62839',pants='#444',hair='bald',hairColor='#888',mustache=True))
lines=[['a',"I live in a town where your shadow goes to school for you.",.30],
['b',"You sleep all day. Your shadow does the homework.",.30],
['c',"Mine was really smart. It got straight A's.",.30],
['d',"Then it got a job. Then a car. Then a house.",.35],
['e',"Then it got a girlfriend.",.35],
['f',"And me? I was still in bed.",.50],
['g',"So one day, I knocked on its door. I said: I want my life back.",.45],
['h',"My shadow looked at me. Then it looked up at the sun.",.45],
['i',"It put on my shirt, and pointed at the floor.",.55],
['j',"Lie down, it said. It's sunny today.",.45,.9],
['k',"And I need a shadow.",1.6,.85]]
des=lambda x,z:dict(type='desk',x=x,z=z)
sh=[S(0,'street',C([0,2.3,8],[0,1.4,0],[-.6,2,6.2],[-.4,1.3,0]),[A('me',-1.5,2,face='sleep',anim='idle',ry=.2),A('sh',.6,1.8,face='happy',anim='walk',keys=[K(0,x=-.7,ry=1.3,lin=1),K(1,x=1.5,ry=1.3,lin=1)])],[dict(type='boxes',list=[[0,.0,0,.42,.5,.22,'#e63946',.1],[0,-.05,-.13,.3,.26,.1,'#b22d3a',.05]],y=1.0,z=1.8,ry=1.3,keys=[K(0,x=-.98,lin=1),K(1,x=1.22,lin=1)])]),
{**S(1,'room',C([2.6,3,4.4],[0,.6,0],[2.2,2.7,3.8],[0,.6,0]),[A('me',0,-.55,y=.45,face='sleep',anim='sleep',s=.95)],[dict(type='bed',color='#4d7ea8'),dict(type='blanket',color='#4d7ea8')],wall='#8fb8de',hud=[dict(text='Zzz',x=.62,y=.25,size=130,color='#fff',rot=-.15)]),'to':.42},
{**S(1,'room',C([-1.6,2.2,4],[0,1.2,0],[-1.2,2,3.3],[0,1.2,0]),[A('sh',0,-.55,face='angry',anim='type')],[dict(type='desk',z=.15,color='#c98b5a'),dict(type='book',x=-.45,y=1.06,z=.2,ry=.2),dict(type='book',x=.5,y=1.06,z=.2,color='#2a9d8f'),dict(type='book',x=.5,y=1.17,z=.18,ry=.3,color='#f4a261')],wall='#d8b4e2',night=0),'from':.42},
S(2,'classroom',C([0,2.1,6],[0,1.6,0],[0,1.9,4.4],[0,1.7,0]),[A('teach',-1.5,-1.4,ry=.6,face='laugh',anim='cheer'),A('sh',.5,-.6,face='happy',anim='wave'),A('k1',-1.4,2.0,ry=3.14,s=.8),A('k2',1.6,2.0,ry=3.14,s=.8)],[dict(type='sign',text='A+',w=.8,h=.8,color='#d62839',x=.0,y=2.75,z=-.3,keys=[K(0,s=.01),K(.45,s=.01),K(.55,s=1.2),K(1,s=1.2)])],board='E = MC²'),
{**S(3,'room',C([1.4,2,4.6],[0,1.3,0]),[A('sh',0,-.5,face='smug',anim='type'),A('boss',-1.7,-.8,ry=.9,face='happy',anim='cheer')],[dict(type='desk',z=.2),dict(type='laptop',y=1,z=.25,ry=3.14)],wall='#cfd8dc',rug='#90a4ae'),'to':.37},
{**S(3,'street',C([0,1.7,8.4],[0,1,3],[0,1.6,8],[0,1,3]),[A('sh',-.1,3.1,y=.55,ry=1.57,face='happy',anim='sit',keys=[K(0,x=-4,lin=1),K(1,x=1.2,lin=1)])],[dict(type='boxes',z=3.1,list=[[0,.6,0,2.8,.55,1.4,'#e63946',.15],[.75,1.0,0,.1,.5,1.2,'#bfe6f5'],[-.9,.28,.62,.5,.5,.2,'#222',.2],[.9,.28,.62,.5,.5,.2,'#222',.2],[1.35,.7,.45,.1,.18,.24,'#fff6c2'],[-.2,.9,-.62,1.5,.2,.1,'#b22d3a']],keys=[K(0,x=-3.8,lin=1),K(1,x=1.4,lin=1)])]),'from':.37,'to':.67},
{**S(3,'plaza',C([0,2.2,9.5],[0,2.3,0],[0,1.9,8],[0,2.2,0]),[A('sh',0,3,face='smug',anim='cheer')],[dict(type='house',color='#f4d35e',big=1.35,x=0,z=-1),dict(type='sign',text='SOLD',bg='#d62839',color='#fff',bd='#fff',w=1.3,h=.6,post=1.1,x=2.1,y=1.4,z=2.8)]),'from':.67},
S(4,'street',C([0,2,7],[0,1.4,1],[0,1.8,5],[0,1.5,1]),[A('sh',-.65,1.6,ry=.5,face='love',anim='idle'),A('shg',.65,1.6,ry=-.5,face='love',anim='idle')],[dict(type='heart',y=3.1,z=1.6,s=.8,bob=.12,spin=1.5)],time='sunset'),
S(5,'room',C([0,4.7,1.5],[0,.5,-.25],[0,3.6,1.0],[0,.6,-.6]),[A('me',0,-.55,y=.45,face='bored',anim='sleep',s=.95)],[dict(type='bed',color='#7d8597'),dict(type='blanket',color='#7d8597'),dict(type='boxes',x=1.6,z=.8,list=[[0,.06,0,.7,.08,.7,'#e9c46a'],[.1,.12,0,.5,.05,.4,'#d62839'],[-.5,.15,.7,.24,.3,.24,'#2a9d8f'],[.4,.15,.9,.24,.3,.24,'#e76f51']]),dict(type='boxes',x=-1.7,z=.6,ry=.5,list=[[0,.06,0,.7,.08,.7,'#e9c46a'],[.3,.15,.8,.24,.3,.24,'#e76f51'],[0,.1,1.5,.6,.16,.5,'#ff6b6b',.07]])],wall='#7d8597',rug='#6b705c'),
{**S(6,'void',C([-2.6,2,4.4],[.3,1.4,0],[-2.1,1.9,3.8],[.3,1.4,0]),[A('me',0,.95,ry=3.14,face='angry',anim='knock')],[dict(type='wall',color='#f4d35e',z=-.1),dict(type='door',z=.05)],floor='#86c06c'),'to':.46},
{**S(6,'void',C([1.0,2,4.9],[0,1.45,0],[.7,1.9,4.2],[0,1.5,0]),[A('me',-.75,1,ry=1.1,face='angry',anim='talk',talk=1),A('sh',.75,.6,ry=-.7,face='smug')],[dict(type='wall',color='#f4d35e',z=-.6),dict(type='boxes',list=[[0,1.4,-.47,1.5,2.8,.05,'#3a2d1c']])],floor='#86c06c'),'from':.46},
{**S(7,'street',C([-.9,2.2,4.6],[.5,1.6,1],[-.5,2.1,4],[.6,1.7,1]),[A('me',-.8,2,ry=1.2,face='worry'),A('sh',.7,1.4,ry=-.7,face='flat')]),'to':.45},
{**S(7,'sky',C([0,0,8],[0,3,0],[0,0,8],[0,3.4,0]),[],[dict(type='ball',r=1.5,color='#ffe45c',y=3.6,z=-1,spin=.2),dict(type='ball',r=1.7,color='#ffd23f',y=3.6,z=-1.4)]),'from':.45},
S(8,'street',C([0,2.1,5.6],[0,1.4,1.4],[0,2,4.7],[0,1.3,1.4]),[A('sh',.7,1.6,ry=-.4,face='smug',look=dict(shadow=True,hair='short'),anim='pointdown'),A('me',-.9,1.8,ry=.7,face='shock',look=dict(shirt='#f1f1f1'))],[dict(type='boxes',x=.7,y=.62,z=1.6,ry=-.4,list=[[0,.37,0,.8,.72,.5,'#ff6b6b',.1]])]),
S(9,'street',C([0,2.6,5.4],[0,1.2,1.6],[0,3.2,4.8],[0,.9,1.8]),[A('sh',.5,1.6,ry=0,face='happy',talk=1,anim='pointdown'),A('me',-.9,2,ry=.5,face='cry',look=dict(shirt='#f1f1f1'),keys=[K(0,anim='idle',face='worry'),K(.55,anim='sad',face='cry')])],[dict(type='boxes',x=.5,y=.62,z=1.6,list=[[0,.37,0,.8,.72,.5,'#ff6b6b',.1]])]),
S(10,'street',C([0,2.2,8.6],[0,1.1,3],[.4,3.1,6.6],[.2,.7,2.6]),[A('sh',0,0,face='happy',anim='walk',keys=[K(0,x=-1.4,z=1.8,ry=.9,lin=1),K(1,x=.7,z=3,ry=.9,lin=1)]),A('me',0,0,face='cry',anim='shadowlie',y=.06,look=dict(shirt='#f1f1f1'),keys=[K(0,x=-2.0,z=2.2,ry=-2.2,lin=1),K(1,x=.1,z=3.4,ry=-2.2,lin=1)])],[dict(type='boxes',y=.62,ry=.9,list=[[0,.37,0,.8,.72,.5,'#ff6b6b',.1]],keys=[K(0,x=-1.4,z=1.8,lin=1),K(1,x=.7,z=3,lin=1)])])]
save('03-my-shadow-goes-to-school',dict(sfx=[[0,.2,'pop'],[2,.5,'ding'],[3,.05,'pop'],[3,.37,'car'],[3,.67,'ding'],[4,.1,'heart'],[5,.1,'sad'],[6,.12,'knock'],[7,.45,'heart'],[8,.3,'sneak'],[9,.55,'sad'],[10,.62,'end']],title='In This Town, Your Shadow Goes to School',voice='am_michael',speed=1.0,mood='sneaky',cast=cast,lines=lines,shots=sh))
# ---------------- 3 words cost
cast=dict(me=dict(skin='#c98d63',shirt='#8ac926',pants='#6b4226',hair='short',hairColor='#2b1d18'),girl=dict(skin='#8d5a3b',shirt='#ffca3a',pants='#1982c4',hair='long',hairColor='#241612',dress=True),
 rich=dict(skin='#eebf9a',shirt='#6a4c93',pants='#2b2d42',hair='bald',hairColor='#999',hat='tophat',hatBand='#ffd23f',mustache=True,tie='#ffd23f'),
 lady=dict(skin='#e8b48c',shirt='#ff595e',pants='#333',hair='bun',hairColor='#8a4b2a',dress=True),old=dict(skin='#b97a50',shirt='#a5a58d',pants='#6b705c',hair='bald',hairColor='#ddd',beard=True))
meter=lambda t,t0=0,t1=1.01,c='#ffd84d':dict(text=t,x=.5,y=.17,size=130,bg='#1d3b2a',color=c,t0=t0,t1=t1)
lines=[['a',"I live in a town where every word costs one dollar.",.30],
['b',"The rich talk all day long.",.25],
['c',"The rest of us just nod.",.45],
['d',"There's a girl next door. I've never said a word to her.",.35],
['e',"So I saved for one whole year.",.30],
['f',"Three dollars. Enough for: I love you.",.50,.92],
['g',"I ran to her house. I knocked. She opened the door.",.40],
['h',"I took a deep breath. And I sneezed.",.60],
['i',"The machine counted it. Three dollars. Gone.",.65],
['j',"She looked at me. Then she opened her little jar.",.45,.92],
['k',"Bless you, she said.",.55,.85],
['l',"Two dollars. It was all she had.",1.8,.85]]
porch=[dict(type='wall',color='#9ad1c5',z=-.7),dict(type='boxes',list=[[0,1.4,-.56,1.5,2.8,.05,'#4a3423']]),dict(type='boxes',list=[[-1.6,1.9,-.55,1.1,1.1,.08,'#fff'],[-1.6,1.9,-.5,.95,.95,.06,'#ffe6a0']])]
sh=[S(0,'street',C([0,2.2,8.2],[0,1.5,0],[0,1.9,6],[0,1.5,0]),[A('me',0,2,face='worry',anim='idle'),A('lady',-2.4,.6,ry=.6,face='flat',anim='idle'),A('old',2.5,.6,ry=-.6,face='flat',anim='idle')],[dict(type='sign',text='1 WORD = $1',bg='#1d3b2a',bd='#ffd84d',color='#ffd84d',w=2.4,h=.75,x=0,y=3.35,z=.6)]),
S(1,'plaza',C([1.6,1.9,7],[0,1.6,1],[-.8,1.9,5.6],[0,1.7,1]),[A('rich',-.9,1.4,ry=.6,face='laugh',anim='talk',talk=1),A('lady',1,1.4,ry=-.6,face='laugh',anim='talk',look=dict(shirt='#ffca3a',hat='crown'))],[dict(type='bubble',text='BLAH BLAH BLAH\nBLAH BLAH BLAH',w=3,h=1,x=-.7,y=3.7,z=1.2,shake=.02),dict(type='bubble',text='HA HA HA HA!',w=2,h=.6,x=1.2,y=2.95,z=1.0)],hud=[dict(meter('-$6',0,.3),y=.3,x=.5),dict(meter('-$14',.3,.6),y=.3),dict(meter('-$38',.6),y=.3)]),
S(2,'street',C([0,1.8,5.6],[0,1.4,1.5],[0,1.8,5],[0,1.4,1.5]),[A('me',-.8,1.7,ry=.8,face='flat',keys=[K(0,rx=0),K(.3,rx=.16),K(.5,rx=0),K(.75,rx=.16),K(1,rx=0)]),A('old',.8,1.7,ry=-.8,face='flat',keys=[K(0,rx=0),K(.15,rx=0),K(.45,rx=.16),K(.65,rx=0),K(.9,rx=.16)])],hud=[meter('$0')]),
S(3,'street',C([-1.2,2,7],[0,1.4,1],[.6,1.9,5.6],[.4,1.4,1]),[A('girl',1.0,1.3,ry=-.3,face='smile',anim='wave'),A('me',-.8,2.0,ry=1.0,face='love',keys=[K(0,face='love',anim='idle'),K(.55,face='worry',anim='sad')])],time='sunset'),
S(4,'room',C([1.4,2,4.4],[0,1.2,0],[.5,1.7,2.9],[0,1.2,0]),[A('me',-.05,-.7,face='happy',anim='idle')],[dict(type='desk',z=.35),dict(type='jar',n=1,s=.62,y=1,z=.5,x=.1,keys=[K(0,vis=1),K(.33,vis=0,hold=1)]),dict(type='jar',n=2,s=.62,y=1,z=.5,x=.1,vis=0,keys=[K(0,vis=0),K(.33,vis=1),K(.66,vis=0)]),dict(type='jar',n=3,s=.62,y=1,z=.5,x=.1,vis=0,keys=[K(0,vis=0),K(.66,vis=1)])],wall='#c9ada7',night=1,hud=[meter('DAY 1',0,.33),meter('DAY 180',.33,.66),meter('DAY 365',.66)]),
S(5,'room',C([0,1.8,3.8],[0,1.7,0],[0,1.8,3],[0,1.8,0]),[A('me',0,-.2,face='love',anim='hold',talk=1)],[dict(type='bills',n=3,y=1.2,z=.72,s=.8)],wall='#c9ada7',hud=[dict(text='I',x=.24,y=.2,size=130,t0=.55,color='#ff8fab'),dict(text='LOVE',x=.5,y=.2,size=130,t0=.68,color='#ff8fab'),dict(text='YOU',x=.8,y=.2,size=130,t0=.82,color='#ff8fab')]),
{**S(6,'street',C([0,1.8,7.4],[0,1.3,2],[1,1.8,7],[1,1.3,2]),[A('me',0,2.4,ry=1.57,face='happy',anim='run',keys=[K(0,x=-3,lin=1),K(1,x=3,lin=1)])]),'to':.37},
{**S(6,'void',C([-2.4,2,4.6],[0,1.4,0],[-2,1.9,4],[0,1.4,0]),[A('me',0,1.1,ry=3.14,face='worry',anim='knock')],[dict(type='wall',color='#9ad1c5',z=-.1),dict(type='door',z=.05,color='#bc4b51')],floor='#86c06c'),'from':.37,'to':.60},
{**S(6,'void',C([.6,1.9,5.4],[0,1.4,.3],[.3,1.9,4.7],[0,1.45,.3]),[A('me',-.95,1.2,ry=1.0,face='love',anim='shiver'),A('girl',.65,.2,ry=-.6,face='smile')],porch,floor='#86c06c'),'from':.60},
{**S(7,'void',C([-.3,1.9,4],[-.5,1.7,1],[-.5,1.9,2.9],[-.7,1.8,1]),[A('me',-.75,.9,ry=.25,face='happy',keys=[K(0,face='happy'),K(1,face='shock',rx=-.12)])],porch,floor='#86c06c'),'to':.55},
{**S(7,'void',C([.2,1.9,5],[0,1.5,.5],[.2,1.9,4.4],[0,1.5,.5],shake=.03),[A('me',-.95,1.2,ry=1.0,face='shock',keys=[K(0,rx=-.25,face='shock'),K(.35,rx=.55,face='sleep'),K(.7,rx=.1,face='shock'),K(1,rx=0)]),A('girl',.65,.2,ry=-.6,face='shock')],porch,floor='#86c06c',hud=[dict(text='ACHOO!',x=.5,y=.2,size=170,color='#ffd84d',t0=.3,rot=-.08)]),'from':.55},
S(8,'void',C([-.4,1.9,4.2],[-.7,1.6,1],[-.6,1.9,3],[-.75,1.75,1]),[A('me',-.75,1,ry=.2,face='shock',keys=[K(0,face='shock'),K(.6,face='cry',anim='sad')])],porch+[dict(type='bills',n=3,x=.35,y=1.5,z=1.2,s=.8,keys=[K(0,y=1.5),K(.35,y=1.5),K(1,y=5,rz=1.5)])],floor='#86c06c',hud=[meter('$3',0,.4),meter('$2',.4,.52),meter('$1',.52,.64),meter('$0',.64,1.01,'#ff6b6b')]),
S(9,'void',C([1.2,1.9,4.4],[.5,1.5,.3],[.9,1.8,3],[.6,1.5,.2]),[A('girl',.6,.2,ry=.1,face='worry',keys=[K(0,face='worry'),K(.5,face='smile',anim='hold')])],porch+[dict(type='jar',n=2,x=.62,y=.92,z=.95,s=.01,keys=[K(0,s=.01),K(.5,s=.01),K(.62,s=.55),K(1,s=.55)])],floor='#86c06c'),
S(10,'void',C([.5,1.9,3.4],[.6,1.75,.2],[.55,1.9,2.6],[.62,1.8,.2]),[A('girl',.6,.2,ry=-.1,face='love',talk=1,anim='idle')],porch,floor='#86c06c',hud=[meter('$2',0,.3),meter('$1',.3,.62),meter('$0',.62)]),
S(11,'street',C([0,1.9,5.6],[0,1.5,1.5],[0,2.6,8.4],[0,1.9,1]),[A('me',-.62,1.7,ry=.45,face='love',keys=[K(0,face='shock'),K(.4,face='love')]),A('girl',.62,1.7,ry=-.45,face='love')],[dict(type='heart',y=3.2,z=1.6,s=.01,bob=.1,spin=1.2,keys=[K(0,s=.01),K(.45,s=.01),K(.6,s=.8),K(1,s=.8)]),dict(type='jar',n=0,x=0,y=.05,z=2.5,s=.6)],time='sunset')]
save('04-every-word-costs-a-dollar',dict(sfx=[[0,.6,'coin'],[1,.05,'coin'],[1,.3,'coin'],[1,.6,'coin'],[4,.02,'coin'],[4,.33,'coin'],[4,.66,'coin'],[5,.55,'pop'],[5,.68,'pop'],[5,.82,'pop'],[6,.42,'knock'],[7,.70,'sneeze'],[8,.40,'coin'],[8,.52,'coin'],[8,.64,'sad'],[9,.55,'pop'],[10,.3,'coin'],[10,.62,'coin'],[11,.45,'heart']],title='In This Town, Every Word Costs $1',voice='am_puck',speed=.95,mood='sweet',cast=cast,lines=lines,shots=sh))
