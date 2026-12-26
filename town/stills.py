"""python3 stills.py EP [frac] : prints one time per shot, for film.mjs still"""
import json,sys
d='../episodes/'+sys.argv[1];f=float(sys.argv[2]) if len(sys.argv)>2 else .7;e=json.load(open(d+'/episode.json'));T=json.load(open(d+'/tl.json'))['T']
for s in e['shots']:
    q=T[s['line']];a=0 if s['line']==0 else q[1];x=s.get('from',0);t=min(1,s.get('to',1));print(round(a+(q[2]-a)*(x+(t-x)*f),2),end=' ')
