import csv,json,sys
from collections import defaultdict
months=defaultdict(lambda:defaultdict(dict))
tables=defaultdict(dict)
with open(sys.argv[1] if len(sys.argv)>1 else 'release-2026-10/claude_ai.csv',newline='') as f:
 for row in csv.reader(f):
    d,_,g,lev,c,h,m,v,n,i=row
    if g=='geo_id':continue
    if c=='overall':
        if g in ('IND','GLOBAL') or (d=='2026-10-01' and (lev=='country' or g.startswith('IN-'))):
            months[d[:7]][g][m]=float(v)
    elif d=='2026-10-01' and (g in ('IND','GLOBAL') or g.startswith('IN-') and c=='request' and h=='2'):
        if m=='pct' or c=='request' and h=='2':
            t=tables[c+h].setdefault(i,{'name':n})
            t.setdefault(g,{})[m]=float(v)
data=dict(months=months,tables={k:[r for r in a.values() if 'IND' in r] for k,a in tables.items()})
assert len(months)==31
open('index.html','w').write(open('template.html').read().replace('DATA_HERE',json.dumps(data,separators=(',',':')).replace('<',r'\u003c')))
