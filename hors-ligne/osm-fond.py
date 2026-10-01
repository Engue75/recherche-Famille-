# Télécharge le fond OpenStreetMap de la zone (API officielle, 15 morceaux) et écrit data/osm-fond.json.
# Usage : python3 hors-ligne/osm-fond.py   (à relancer seulement pour rafraîchir le fond)
import xml.etree.ElementTree as ET, glob, json, collections, os, subprocess, tempfile, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP=tempfile.mkdtemp()
W,S_,E_,N=-7.415,52.550,-7.248,52.652
k=0
for i in range(5):
    for j in range(3):
        k+=1
        b=f"{W+(E_-W)*i/5:.4f},{S_+(N-S_)*j/3:.4f},{W+(E_-W)*(i+1)/5:.4f},{S_+(N-S_)*(j+1)/3:.4f}"
        subprocess.run(['curl','-4','-sf','-m','180','-A','grove-tullaghanbrogue-research/1.0 (personal)','-o',f'{TMP}/c{k}.xml',
                        'https://api.openstreetmap.org/api/0.6/map?bbox='+b],check=True)
        time.sleep(1)
nodes={}; ways={}; rels={}; places={}
for f in sorted(glob.glob(TMP+'/c*.xml')):
    for ev,el in ET.iterparse(f):
        if el.tag=='node':
            nodes[el.get('id')]=(float(el.get('lat')),float(el.get('lon')))
            t={x.get('k'):x.get('v') for x in el.findall('tag')}
            if 'place' in t and 'name' in t: places[el.get('id')]=(t['place'],t['name'])
            el.clear()
        elif el.tag=='way':
            ways[el.get('id')]=([n.get('ref') for n in el.findall('nd')],{x.get('k'):x.get('v') for x in el.findall('tag')}); el.clear()
        elif el.tag=='relation':
            rels[el.get('id')]=([(m.get('type'),m.get('ref'),m.get('role')) for m in el.findall('member')],{x.get('k'):x.get('v') for x in el.findall('tag')}); el.clear()
def cls(t):
    h=t.get('highway')
    if h:
        if h in('motorway','trunk','motorway_link','trunk_link'):return'r1'
        if h in('primary','secondary','primary_link','secondary_link'):return'r2'
        if h in('tertiary','unclassified','residential','living_street','tertiary_link'):return'r3'
        if h in('service','track'):return'r4'
        if h in('footway','path','bridleway','cycleway','steps','pedestrian'):return'r5'
        return None
    if t.get('railway') in('rail','abandoned','disused'):return'rail'
    w=t.get('waterway')
    if w in('river','canal'):return'river'
    if w in('stream','ditch','drain'):return'stream'
    if t.get('building'):return'bld'
    if t.get('natural')=='water' or t.get('landuse') in('reservoir','basin') or t.get('water'):return'water'
    if t.get('natural')=='wood' or t.get('landuse')=='forest':return'wood'
    if t.get('natural') in('scrub','wetland','heath'):return'scrub'
    lu=t.get('landuse')
    if lu in('residential','industrial','commercial','retail','farmyard','quarry','cemetery','railway','construction'):return'urban'
    if lu in('farmland','meadow','grass','orchard'):return'field'
    if t.get('barrier') in('hedge','wall','fence'):return'hedge'
    return None
AREA={'bld','water','wood','scrub','urban','field'}
out=collections.defaultdict(list)
def enc(ids):
    pts=[nodes[i] for i in ids if i in nodes]
    return [[round(a,5),round(b,5)] for a,b in pts]
def inb(pts):
    return any(S_-.01<a<N+.01 and W-.01<b<E_+.01 for a,b in pts)
used=set()
for rid,(mem,t) in rels.items():
    if t.get('type')!='multipolygon':continue
    c=cls(t)
    if c not in AREA:continue
    for typ,ref,role in mem:
        if typ=='way' and role=='outer' and ref in ways:
            p=enc(ways[ref][0])
            if len(p)>2 and inb(p): out[c].append(p); used.add(ref)
for wid,(ids,t) in ways.items():
    c=cls(t)
    if not c:continue
    p=enc(ids)
    if len(p)<2 or not inb(p):continue
    if c in('r1','r2','r3') and t.get('name'): out[c].append({'p':p,'n':t['name']} )
    else: out[c].append(p)
pl=[[round(nodes[i][0],5),round(nodes[i][1],5),k,n] for i,(k,n) in places.items() if S_<nodes[i][0]<N and W<nodes[i][1]<E_ and k in('city','town','village','hamlet','suburb','neighbourhood','locality','isolated_dwelling')]
out['place']=pl
# delta encode
def de(p):
    r=[];pa=pb=0
    for a,b in p:
        A=round(a*1e5);B=round(b*1e5);r+= [A-pa,B-pb];pa,pb=A,B
    return r
res={}
for k,v in out.items():
    if k=='place':res[k]=v;continue
    res[k]=[ ({'p':de(x['p']),'n':x['n']} if isinstance(x,dict) else de(x)) for x in v]
s=json.dumps(res,separators=(',',':'),ensure_ascii=False)
open(ROOT+'/data/osm-fond.json','w').write(s)
print({k:len(v) for k,v in res.items()}, len(s))
