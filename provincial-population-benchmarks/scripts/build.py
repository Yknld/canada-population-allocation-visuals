import csv,json,hashlib
from pathlib import Path
B=Path(__file__).resolve().parents[1]
T={i:json.loads((B/'sources'/f'{i}-selected.json').read_text()) for i in ['98100308','98100264','98100288','98100317','98100361','98100341']}
template=list(csv.DictReader((B/'sources'/'national-hierarchy-template.csv').open(encoding='utf-8-sig')))
def row(i,g,key=None,value=None):
 a=[r for r in T[i] if r['GEO']==g and (not key or r[key]==value) and (i!='98100341' or r['Religion (25)']=='Total - Religion')]
 assert len(a)==1,(i,g,key,value,len(a));return a[0]
def val(r,match):
 a=[v for k,v in r.items() if match in k];assert len(a)==1,(match,len(a))
 assert a[0].strip().isdigit(),('Suppressed or missing value',r['GEO'],match,a)
 return int(a[0])
def url(i):return f'https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid={i}01'
geos=[r['GEO'] for r in T['98100264'] if r['GEO']!='Canada']
outputs=[];raw=[];checks=[];top=[]
faith={'Muslim communities':'Muslim','Hindu communities':'Hindu','Sikh communities':'Sikh','Buddhist communities':'Buddhist','Jewish communities (religion-based measure)':'Jewish','Traditional Indigenous spirituality':'Traditional (North American Indigenous) spirituality','Other religious minority communities':'Other religions and spiritual traditions'}
for g in ['Canada']+geos:
 r=row('98100308',g,'Visible minority (15)','Total - Visible minority');den=val(r,':Total - Immigrant status');counts={};sources={};formulas={}
 def setv(name,count,i,formula):counts[name]=count;sources[name]=url(i);formulas[name]=formula
 setv('Indigenous Peoples',val(row('98100264',g),':Indigenous identity['),'98100264','Indigenous identity')
 for name,label in [('Racialized communities','Total visible minority population'),('Black communities','Black'),('Latin American communities','Latin American'),('Arab communities','Arab')]:setv(name,val(row('98100308',g,'Visible minority (15)',label),':Total - Immigrant status'),'98100308',label)
 setv('Other racialized communities',counts['Racialized communities']-counts['Black communities'],'98100308','Total visible minority population minus Black')
 for name,label in [('Asian communities','Asian origins'),('Palestinian communities','Palestinian')]:setv(name,val(row('98100341',g,'Ethnic or cultural origin (530)',label),':Total - Generation status'),'98100341',label+'; total religion; total single and multiple responses; total generation status')
 for name,label in faith.items():setv(name,val(row('98100288',g,'Religion (25)',label),':Total - Indigenous identity'),'98100288',label+'; total Indigenous identity')
 setv('Religious minority communities',sum(counts[n] for n in faith),'98100288','Sum of seven non-Christian religious affiliation categories')
 setv('Immigrants',val(r,':Immigrants['),'98100308','Immigrants')
 setv('Newcomers (recent-immigrant proxy)',val(r,':2016 to 2021['),'98100308','Immigrants admitted January 1 2016 to May 11 2021')
 setv('Non-permanent residents',val(r,':Non-permanent residents['),'98100308','Non-permanent residents')
 setv('Immigrants and temporary residents',counts['Immigrants']+counts['Non-permanent residents'],'98100308','Immigrants plus non-permanent residents')
 setv('Refugees (admitted 1980-2021)',val(row('98100317',g),':Total - Period of immigration'),'98100317','Refugee admission category; total admission period 1980-2021')
 setv('Asylum claimants',val(row('98100361',g),':Asylum claimants['),'98100361','Asylum claimants')
 setv('Other non-permanent residents (balancing remainder)',counts['Non-permanent residents']-counts['Asylum claimants'],'98100308','Non-permanent residents minus asylum claimants')
 sources['Other non-permanent residents (balancing remainder)']+=' ; '+url('98100361')
 assert all(v>=0 for v in counts.values())
 sums={}
 for t in template:sums[t['Parent group']]=sums.get(t['Parent group'],0)+counts[t['Group']]
 weights={'All scopes':1};result=[]
 for t in template:
  n=t['Group'];p=t['Parent group'];c=counts[n]
  w=c/sums[p] if sums[p] else None
  overall=weights[p]*w if weights[p] is not None and w is not None else None;weights[n]=overall
  notes=t['Important notes']
  if c==0:notes+=' Published rounded census zero; not evidence that nobody belongs to this community.'
  if w is None:notes+=' Parent child-count total is zero; weight unavailable.'
  result.append({'Province or territory':g,'Group':n,'Parent group':p,'Weight within parent':w,'Weight in location inventory':overall,'Final allocation row':t['Final allocation row'],'Population count':c,'Population percentage (2021)':c/den*100,'Population denominator':den,'Reference year':2021,'Source URL':sources[n],'Definition':t['Definition'],'Important notes':notes.strip()})
  raw.append({'Location':g,'Group':n,'Population count':c,'Population denominator':den,'Population percentage':c/den*100,'Source table URL':sources[n],'Source selection or calculation':formulas[n],'Denominator source':url('98100308'),'Population universe':'Persons in private households; 2021 Census 25% sample','Accessed date':'2026-12-01'})
 for p in sums:
  s=sum(r['Weight within parent'] or 0 for r in result if r['Parent group']==p)
  assert (abs(s-1)<1e-12 if sums[p] else s==0),(g,p,s)
  checks.append({'Location':g,'Check':'Sibling weights: '+p,'Sum':s,'Result':'PASS' if sums[p] else 'ZERO BASE'})
 leaf=sum(r['Weight in location inventory'] or 0 for r in result if r['Final allocation row']=='Yes');assert abs(leaf-1)<1e-12,(g,leaf)
 checks.append({'Location':g,'Check':'Final allocation total','Sum':leaf,'Result':'PASS'})
 if g!='Canada':
  outputs+=result;top += [r for r in result if r['Parent group']=='All scopes']
 else:national=result
def write(path,rr):
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
write(B/'data'/'province-territory-scope-weights.csv',outputs)
write(B/'data'/'broad-scope-summary.csv',top)
write(B/'data'/'canada-comparison.csv',national)
write(B/'sources'/'population-counts-and-sources.csv',raw)
write(B/'sources'/'validation-checks.csv',checks)
assert len(outputs)==13*23
(B/'data'/'weights.json').write_text(json.dumps(outputs))
print(json.dumps({'locations':len(geos),'rows':len(outputs),'checks':len(checks),'zeros':[(r['Province or territory'],r['Group']) for r in outputs if r['Population count']==0]}))
