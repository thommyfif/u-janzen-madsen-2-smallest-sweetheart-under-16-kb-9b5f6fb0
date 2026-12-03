import json,os,re
F=re.findall
W=lambda s:F(r'\w+',s)
N=lambda s:[x for x in W(s)if x[0].isupper()and x!='I']
i=[x for x in os.listdir('/input')if x[-3:]=='.in'][0]
c=json.load(open('/input/'+i))
m=c['message'];h=c['history'];n=c['name']
g={x.lower()for x in W(m)if len(x)>2}
u=[]
for l in h:
 if l[:6]=='user: ':
  t=l[6:]
  if any(len(x)>2 and x.lower()in g for x in W(t)):u.append(t)
r=list(dict.fromkeys(x for t in u for x in N(t)))
w={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}[c['mood']]
s=f"{n}, {w}! {' '.join(r)} always here with you"
p=[l[11:]for l in h if l[:11]=='companion: ']
if p and[x.lower()for x in W(s)]==[x.lower()for x in W(p[-1])]:s+=' again'
q=N(m)
d='/output/'+i[:-3]+'.out'
os.makedirs('/output',exist_ok=True)
os.chmod('/output',0o755)
open(d,'w').write(json.dumps({'reply':s,'remember':[' '.join(q)]if q else[]})+'\n')
os.chmod(d,0o644)
