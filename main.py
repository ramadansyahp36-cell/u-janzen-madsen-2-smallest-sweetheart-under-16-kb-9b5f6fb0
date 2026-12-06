import json,glob,re,os
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=glob.glob(I+'/*')[0]
d=json.load(open(f))
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
g=d['message']
v={w.lower()for w in W(g)if len(w)>2}
R=[]
for u in[h[6:]for h in d['history']if h[0]=='u']:
 if any(w.lower()in v for w in W(u)if len(w)>2):R+=N(u)
R=[*dict.fromkeys(R)]
r=f"{d['name']}, {M[d['mood']]}! I'm here for you."
if R:r+=f" I remember {' and '.join(R)}."
json.dump({'reply':r,'remember':N(g) and[' '.join(N(g))]or[]},open(f[:-3].replace(I,O)+'.out','w'))
