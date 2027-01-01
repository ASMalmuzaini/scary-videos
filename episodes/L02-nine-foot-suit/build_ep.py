"""Writes episode.json for L02. cues: (line id, word or fraction, sfx). Run: build_ep.py ; vo.py ; build_ep.py post ; audio.py"""
import json,os,re,sys
D=os.path.dirname(os.path.abspath(__file__)); LW='bm_lewis'; NL='af_sarah'; CR='bm_george'
L=[
['hook',"This suit was made for a man nine feet tall.",.8],
['fits',"It fits me perfectly.",1.6],
['street',"There's a tailor's shop, at the end of Needle Street. One window. One lamp. And a little bell above the door.",.6],
['name',"The name on the glass is Tobias Wren. That's the name I answer to.",.7],
['work',"Weddings in the spring. School coats in the autumn. And in the winter, funerals.",.7],
['crewe',"The shop used to belong to old Mister Crewe. He taught me everything. How to cut silk without waking it. How to thread a needle in the dark.",.6],
['rule',"And he had one rule. He made me say it every morning, like a prayer.",.5],
['rule2',"A tailor never writes down his own measure.",1.2,.8],
['why',"I asked him why. He said: because somebody might read it.",1.1],
['died',"Mister Crewe died last winter. He left me the shop, the good scissors, and one drawer that was always locked.",.8],
['under',"The first letter came on a Monday. No stamp. No name. Somebody had pushed it under the door, in the night.",.7],
['order',"One black suit, it said. Wool. Three buttons. And then, the measurements.",.6],
['nine',"Height. Nine feet, one inch.",1.1,.8],
['arms',"Arms. Fifty eight inches. Neck. Eleven.",1.0,.8],
['coins',"I thought it was for a circus. Or a joke. But there was money in the envelope. Old black coins, that smelled of wet earth.",.7],
['sew',"So I made it. It took me six nights. I had to stand on a ladder, to sew the collar.",.7],
['window',"On Sunday I hung it in the window. The sleeves touched the floor.",.8],
['gone',"In the morning, it was gone. The door was still locked. And there was another letter.",.8],
['big1',"Thank you. It is a little too big.",1.3,.72,LW],
['eight',"Height. Eight feet, four inches.",.8,.8],
['nell',"My wife, Nell, read it over my shoulder. And she laughed.",.4],
['nell2',"Well, nobody shrinks, Toby.",1.0,.9,NL],
['shrinks',"But he did. Every Monday, a new letter. Every Monday, a little smaller. Seven foot nine. Seven foot two. Six foot eight.",.7],
['same',"And at the bottom, always the same words. It is a little too big.",.9],
['pride',"I'll be honest. It hurt my pride. I'm a good tailor. My suits fit.",.9],
['snow',"Then, one Monday, it snowed. And there were footprints outside my door.",.7],
['prints',"They were bare. They were very long, and very narrow. And every step was a little shorter than the one before.",.9],
['around',"They didn't go back to the street. They went around the house. And they stopped, under the window where we sleep.",1.3],
['wait',"So the next Sunday, I didn't go to bed. I put out the lamp. I sat down on the floor, behind the door. And I waited.",.9],
['bell',"A little after two, the bell moved. It didn't ring. It only moved.",1.0],
['fingers',"And something came in, under the door. Fingers. Long, white ones. They were holding a letter.",.9],
['walk',"They put it down. But they didn't leave. They began to walk along the floor. One span. Two spans. Three. The way you measure cloth.",.9],
['shoe',"They stopped at my shoe.",1.4],
['lay',"One finger lay down, next to my foot. From the heel, to the toe. Then they slid back out, into the snow.",1.1],
['letter5',"I read the letter with a match. It was the same order. But there was a new line.",.5],
['size',"Shoes. Size nine.",.9,.8],
['mine',"I wear a size nine.",1.5,.8],
['drawer',"I took the good scissors, and I broke open Mister Crewe's drawer.",.6],
['forty',"It was full of letters. Forty years of them. The same black ink. The same words. And on the top, a note, for me.",.8],
['note1',"Tobias. He does not want a suit. He wants to fit.",.9,.82,CR],
['note2',"So make it too big. Every time. Never, ever, let it fit.",1.3,.82,CR],
['table',"I looked at the suit on my table. The last one. I had been so careful with it.",.9],
['tryon',"I don't know why I put it on. I told myself, it was only to check the sleeves.",1.0],
['mirror',"It fit me perfectly.",1.6,.8],
['closer',"He was never shrinking. He was getting closer. Every Monday, one step closer, to me.",.9],
['sewed',"I never wrote down my own measure. I didn't have to. I had been sewing it for him, for weeks.",1.2],
['curtain',"And then, in the mirror, I saw the fitting room. The curtain was closed. I never close the curtain.",1.0],
['feet',"There were two bare feet under it.",1.2],
['ready',"Is it ready?",1.3,.7,LW],
['lie',"I could hardly speak. I said, no. I'm sorry. It's still too big.",.9],
['right',"No. The suit is right.",.9,.7,LW],
['iam',"I am a little too big.",1.4,.68,LW],
['open',"And the curtain opened.",1.0],
['folded',"He had folded himself. Nine feet of him. Folded, and folded, and pinned, until he was the size of a man.",1.0],
['face',"He had no face. He only had chalk marks, where a face should go.",1.2],
['tape',"He took the tape from around my neck. Very gently. And he said:",.4],
['still',"Hold still.",1.4,.64,LW],
['run',"I ran to the door. But it was locked. I had locked it myself.",.7],
['scissors',"So I turned around, with the good scissors, and I cut the only thing that I could reach.",.7],
['thread',"I cut the thread, that held him together.",1.2],
['undone',"And he came undone. All of him. At once.",1.0],
['fill',"His back was against the ceiling. His knees were against the walls. And his hands were still coming, out of his sleeves.",.9],
['lamp',"Then, the lamp went out.",2.2],
['found',"Nell found me in the morning, on the floor of the shop. The door was open. There was snow on the boards.",.7],
['cold',"Toby. You're so cold.",.9,.86,NL],
['after',"That was January. There have been no more letters. It's spring now. It's weddings.",.8],
['well',"People are very kind. They say that I look well. They say that I stand up straighter than I used to.",.9],
['song',"Only Nell looks at me, sometimes, a little too long. Last week she asked me, what song did we dance to, at our wedding?",.8],
['inthere',"And I smiled. And I looked for it. I was sure that it was in there, somewhere.",1.4],
['form',"There's an old dress form at the back of the shop. It isn't for sale. It's just my height. And it has very sad shoulders.",.8],
['needle',"And at night, when the street is quiet, I can hear it. Trying to thread a needle, in the dark.",1.7],
['never',"You see, he was a good tailor. His suits were never too big.",1.0],
['iwas',"I was.",1.8,.7,LW],
['again',"This suit was made for a man nine feet tall.",.9,.74,LW],
['again2',"It only took a little folding.",1.6,.74,LW],
['wear',"But it's starting to go, at the seams. So may I ask you something? It's only for the letter.",1.0,.76,LW],
['last',"How tall are you?",3.6,.68,LW],
]
SIL=['bell','fingers','walk','shoe','lay','curtain','feet','ready','lie','right','iam','open','folded','face','tape','still','lamp','needle','iwas','last']
OUT=['street','snow','prints','around','gone']
CUES=[('hook',0,'scratch'),('street','bell','ding'),('crewe','cut','crunch'),('rule2',0,'boom'),('died','locked','lock'),('under','pushed','brush'),('order','one','scratch'),('nine','nine','boom'),
('coins','money','coin'),('sew','made','crunch'),('sew','ladder','creak'),('window','hung','swoosh'),('gone','gone','swoosh'),('gone','locked','lock'),('eight','eight','clunk'),('shrinks','seven','clunk'),('shrinks',('seven',1),'clunk'),('shrinks','six','clunk'),
('same','bottom','scratch'),('snow','footprints','boom'),('prints','very','crunch'),('prints','shorter','crunch'),('around','around','crunch'),('around','stopped','boom'),('wait','lamp','clunk'),('wait','waited','tick'),
('bell','moved','creak'),('bell',.8,'breath'),('fingers','something','brush'),('fingers','fingers','riser'),('walk','walk','pat'),('walk','one','pat'),('walk','two','pat'),('walk','three','pat'),('shoe',.0,'boom'),('shoe',.55,'beat'),
('lay','lay','brush'),('lay','slid','swoosh'),('letter5','match','brush'),('size','size','clunk'),('mine',.1,'boom'),('drawer','broke','crack'),('drawer','drawer','clunk'),('forty',0,'flutter'),('note2','never','beat'),
('tryon','put','swoosh'),('mirror',0,'boom'),('closer','one','clunk'),('sewed','sewing','scratch'),('curtain','curtain','creak'),('curtain',.85,'beat'),('feet',0,'boom'),('feet',.6,'beat'),('ready',.0,'whisper'),('ready',.7,'beat'),('right',0,'whisper'),('iam',0,'boom'),
('open',0,'swoosh'),('open',.5,'riser'),('folded',0,'sting'),('folded','folded','crunch'),('folded','pinned','crunch'),('face','chalk','scratch'),('tape','tape','brush'),('still',0,'boom'),('still',.5,'beat'),
('run',0,'steps'),('run','locked','lock'),('scissors','turned','swoosh'),('scissors','cut','riser'),('thread',0,'crunch'),('thread',.6,'crack'),('undone',0,'sting'),('undone','all','flutter'),('undone','once','boom'),('fill',0,'creak'),('fill','knees','creak'),('fill','hands','brush'),('fill','still','brush'),
('lamp','lamp','zap'),('lamp',.35,'boom'),('found',0,'ding'),('after','spring','bell'),('well',0,'ding'),('inthere','smiled','creak'),('inthere',.75,'beat'),('needle','hear','tick'),('needle',.7,'scratch'),('iwas',0,'boom'),('again','nine','creak'),('again2',0,'crunch'),('wear','seams','crack'),('last',0,'boom'),('last',.32,'beat'),('last',.5,'beat'),('last',.72,'sting')]
sfx=[]
if len(sys.argv)>1: # lengthen the pauses, then time the cues to the voice
    import numpy as np,soundfile as sf
    TL=json.load(open(D+'/tl.json')); T=TL['T']; v,sr=sf.read(D+'/vo0.wav'); K=1.55; out=[v[:int(T[0][1]*sr)]]; sh=0; N=[]
    for i,(s,a,b,e) in enumerate(T):
        x=(b-e)*(K-1); nx=T[i+1][1] if i+1<len(T) else len(v)/sr
        for w in TL['caps']:
            if w[3]==i: w[0]+=sh; w[1]+=sh
        N.append([s,a+sh,b+sh+x,e+sh]); out+=[v[int(a*sr):int(nx*sr)],np.zeros(int(x*sr))]; sh+=x
    for i in range(len(N)-1): N[i][2]=N[i+1][1]
    v=np.concatenate(out); sf.write(D+'/vo0.wav',v,sr); TL.update(T=N,end=len(v)/sr); N[-1][2]=TL['end']; json.dump(TL,open(D+'/tl.json','w')); print('TOTAL',TL['end'])
if os.path.exists(D+'/tl.json'):
    TL=json.load(open(D+'/tl.json')); T=TL['T']; ids=[q[0] for q in T]
    for i,w,n in CUES:
        if n=='bell': continue
        k=ids.index(i); a,b=T[k][1],T[k][2]
        if isinstance(w,(int,float)): f=w
        else:
            w,m=(w,0) if isinstance(w,str) else w; z=[q for q in TL['caps'] if q[3]==k and re.sub(r'\W','',q[2]).lower()==w]; f=(z[m][0]-a)/(b-a)
        sfx.append([k,f,n])
json.dump(dict(title='The Nine-Foot Suit',voice='am_fenrir',speed=.87,ambience='wind',quietcuts=1,gate=1,lines=L,sfx=sfx,shots=[dict(line=i,set='silent' if q[0] in SIL else 'out' if q[0] in OUT else 'room') for i,q in enumerate(L)]),open(D+'/episode.json','w'),indent=1)
print(len(L),'lines',sum(len(q[1].split()) for q in L),'words',len(sfx),'sfx')
