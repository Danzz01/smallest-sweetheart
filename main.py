import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=re.compile(r'\w+')
def n(t):return[w for w in W.findall(t)if w[0].isupper()]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 if f[-3:]=='.in':
  d=json.load(open(I+'/'+f,encoding='utf-8'));g=d['message'];s={x.lower()for x in W.findall(g)if len(x)>2};r=[]
  for h in d['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if{x.lower()for x in W.findall(t)if len(x)>2}&s:r+=n(t)
  r=list(dict.fromkeys(r));p=f"{d['name']}, {M[d['mood']]}! sweetpea, "+(f'I remember {", ".join(r)}.'if r else'tell me more.')
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':list(dict.fromkeys(n(g)))[:10]})+'\n')
