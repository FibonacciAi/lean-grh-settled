import json,collections,re
d=json.load(open('map_data.json'))
s=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
t=open('template.html').read()
open('index.html','w').write(t.replace('__DATA__',s))
c=collections.Counter(p['s'] for p in d)
print(len(d),dict(c),'cond',len(d)-c['none'],'disputed',sum(p['d'] for p in d))
