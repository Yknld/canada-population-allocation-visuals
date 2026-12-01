import csv,struct,zlib,codecs,json,time
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
def lines(f):
 d=zlib.decompressobj(-15); decoder=codecs.getincrementaldecoder('utf-8-sig')(); pending=''
 while not d.eof:
  b=f.read(65536)
  if not b:
   for _ in range(60):
    time.sleep(1);b=f.read(65536)
    if b:break
   if not b:raise EOFError('Download has not reached needed records')
  text=decoder.decode(d.decompress(b));pending+=text
  parts=pending.splitlines(keepends=True);pending=''
  if parts and not parts[-1].endswith(('\n','\r')):pending=parts.pop()
  yield from parts
 if pending:yield pending
 f.seek(-len(d.unused_data),1)
def extract(id):
 with (BASE/'sources'/f'{id}.zip').open('rb') as f:
  while True:
   h=f.read(30);a=struct.unpack('<IHHHHHIIIHH',h);assert a[0]==0x04034b50
   name=f.read(a[-2]).decode();f.read(a[-1])
   if name==id+'.csv':break
   for _ in lines(f):pass
   if a[2]&8:
    sig=f.read(4);f.read(12 if sig==b'PK\x07\x08' else 8)
  selected=[]; geos=set()
  stream=lines(f)
  if id=='98100341':
   original=stream
   def filtered():
    yield next(original)
    for line in original:
     if 'Total - Religion' in line and 'Total - Age' in line and 'Total - Gender' in line and ('Asian origins' in line or 'Palestinian' in line):yield line
   stream=filtered()
  for r in csv.DictReader(stream):
   if not r.get('DGUID'):continue
   dg=r['DGUID']
   if dg!='2021A000011124' and not dg.startswith('2021A0002'):
    if len(geos)==14:break
    continue
   if any(not v.startswith('Total') for k,v in r.items() if ':' not in k and k.startswith(('Age (','Gender (','Generation status (','Single and multiple'))):continue
   if 'Statistics (3)' in r and r['Statistics (3)']!='Count':continue
   if id=='98100264' and (not r['Registered or Treaty Indian status (3)'].startswith('Total') or r['Residence by Indigenous geography (10)']!='Total - Residence on or off reserve'):continue
   if id in ['98100361','98100317'] and not r['Place of birth (290)'].startswith('Total'):continue
   if id=='98100317' and not r['Admission category and applicant type (7)'].startswith('Refugees'):continue
   if id=='98100341' and (r['Ethnic or cultural origin (530)'] not in ['Asian origins','Palestinian'] or r['Religion (25)']!='Total - Religion'):continue
   selected.append(r);geos.add(r['GEO'])
  assert len(geos)==14,(id,geos)
  (BASE/'sources'/f'{id}-selected.json').write_text(json.dumps(selected,indent=2))
  print(id,len(selected),'records',len(geos),'geographies',flush=True)
if __name__=='__main__':
 import sys
 for id in sys.argv[1:]:extract(id)
