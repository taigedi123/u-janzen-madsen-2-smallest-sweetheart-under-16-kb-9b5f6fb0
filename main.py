import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
m={w.lower()for w in W(c['message'])if len(w)>2}
r=[]
for h in c['history']:
 if h[:6]=='user: 'and {w.lower()for w in W(h[6:])}&m:r+=N(h[6:])
r=[*dict.fromkeys(r)]
p=f"Oh {c['name']}, {M[c['mood']]}!"
if r:p+=' '+' '.join(r)
l=[h[11:]for h in c['history']if h[:11]=='companion: ']
if l and[w.lower()for w in W(p)]==[w.lower()for w in W(l[-1])]:p+=' indeed'
n=[*dict.fromkeys(N(c['message']))]
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':p,'remember':[' '.join(n)]if n else[]})+'\n')
