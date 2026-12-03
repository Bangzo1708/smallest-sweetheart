import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
w=re.compile(r'[^\W_]+').findall
N=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
m=c['message'];g={x.lower()for x in w(m)if len(x)>2}
r=[]
for l in c['history']:
 if l[0]=='u'and any(len(x)>2and x.lower()in g for x in w(l[6:])):
  r+=[x for x in N(l[6:])if x not in r]
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':'Oh '+c['name']+', '+M[c['mood']]+'! '+('thinking of '+' '.join(r)+'.'if r else "I'm here."),'remember':N(m)})+'\n')
