# Verify canonical solutions for all 24 level plans using documented rules.
LEVELS = []
def add(id, beams, objects, links, cages, goals, sol, living=None, slip=True):
    LEVELS.append(dict(id=id, beams=beams, objects=objects, living=living or [], links=links, cages=cages, goals=goals, sol=sol, slip=slip))
def B(i,fx,allowed=(0,),pivot=0): return (i,fx,list(allowed),pivot)
def O(i,b,s,m,sh=None,pinned=False,lift=False,allowed=None):
    return dict(id=i,beam=b,start=s,mass=m,pinned=pinned,canLift=lift,shards=sh or [],allowed=allowed if allowed is not None else list(range(-6,7)))
def SH(i,typ,d,req=False,opt=False,cage=None): return dict(id=i,type=typ,delta=d,required=req,optional=opt,cage=cage)
def L(i,beams,target='t'): return dict(id=i,beamIds=beams,target=target)
def LIV(i,b,base,anchors,sh=None): return dict(id=i,beam=b,base=base,anchorSlots=anchors,shards=sh or [],startAnchor=None)
def G(links=(),beams=(),shards=(),anyof=None): return dict(links=list(links),beams=list(beams),shards=list(shards),anyof=anyof)
def act(a, **kw): return (a, kw)

add('01-01',[B('B1',-1200)],[O('brass_block','B1',-2,200)],[L('L1',['B1'])],[],G(['L1']),[act('move',e='brass_block',slot=6)],slip=False)
add('01-02',[B('B1',800)],[O('music_box','B1',-1,100,[SH('music_box_s1','Burden',300,req=True)])],[L('L1',['B1'])],[],G(['L1'],shards=['music_box_s1']),[act('res',s='music_box_s1'),act('move',e='music_box',slot=-2)],slip=False)
add('01-03',[B('B1',-800)],[],[L('L1',['B1'])],[],G(['L1']),[act('invite',e='pip',anchor=4)],living=[LIV('pip','B1',200,[-4,4])],slip=False)
add('01-04',[B('B1',0,[0,1],0)],[O('stone','B1',-1,300,pinned=True),O('block','B1',4,200,pinned=True)],[L('L1',['B1'])],[],G(['L1']),[act('pivot',b='B1',p=1)])
add('01-05',[B('B1',-800),B('B2',-900),B('B3',-800)],[O('crate_b1','B1',0,200),O('crate_b2','B2',-1,300),O('crate_b3','B3',-2,200)],[L('L1',['B1','B2','B3'])],[],G(['L1']),[act('move',e='crate_b1',slot=4),act('move',e='crate_b2',slot=3),act('move',e='crate_b3',slot=4)])
add('01-06',[B('B1',-600),B('B2',800),B('B3',400)],[O('crate_b1','B1',1,300),O('crate_b2','B2',-2,200),O('lantern','B3',-2,200,[SH('lantern_s1','Radiant',-200,opt=True)],pinned=True,lift=True)],[],[],G(anyof=(['B1','B2','B3'],2)),[act('move',e='crate_b1',slot=2),act('move',e='crate_b2',slot=-4)],slip=False)
add('02-01',[B('B1',600),B('B2',-800)],[O('crate_b1','B1',-1,300),O('crate_b2','B2',2,200)],[L('L1',['B1','B2'])],[],G(['L1']),[act('move',e='crate_b1',slot=-2),act('move',e='crate_b2',slot=4)])
add('02-02',[B('B1',0)],[O('house','B1',-2,200,[SH('house_s1','Burden',200,req=True),SH('house_s2','Burden',200,opt=True)],pinned=True),O('crate','B1',1,400)],[L('L1',['B1'])],[],G(['L1'],shards=['house_s1']),[act('res',s='house_s1'),act('move',e='crate',slot=2)])
add('02-03',[B('B1',300)],[],[L('L1',['B1'])],[],G(['L1'],shards=['pip_s1']),[act('invite',e='pip',anchor=3),act('res',s='pip_s1')],living=[LIV('pip','B1',200,[-3,1,3],[SH('pip_s1','Radiant',-300,req=True)])])
add('02-04',[B('B1',300),B('B2',0)],[O('house','B2',-2,200,[SH('house_s1','Burden',200,req=True),SH('house_s2','Burden',200,opt=True)],pinned=True),O('crate_2','B2',1,400)],[L('L1',['B1','B2'])],[],G(['L1'],shards=['pip_s1','house_s1']),[act('invite',e='pip',anchor=3),act('res',s='pip_s1'),act('res',s='house_s1'),act('move',e='crate_2',slot=2)],living=[LIV('pip','B1',200,[-3,1,3],[SH('pip_s1','Radiant',-300,req=True)])])
add('02-05',[B('B1',-600),B('B2',800),B('B3',400)],[O('crate_b1','B1',1,300),O('crate_b2','B2',-2,200),O('house','B3',-2,200,[SH('house_s1','Burden',200,opt=True)],pinned=True)],[],[],G(anyof=(['B1','B2','B3'],2)),[act('move',e='crate_b1',slot=2),act('move',e='crate_b2',slot=-4)],slip=False)
add('02-06',[B('B1',800),B('B2',-800),B('B3',400)],[O('crate_b1','B1',0,400),O('crate_b2','B2',1,200),O('house','B3',-2,200,[SH('house_s1','Burden',200,req=True),SH('house_s2','Burden',200,opt=True)],pinned=True),O('crate_b3','B3',0,400)],[L('L1',['B1','B2','B3'])],[],G(['L1'],shards=['house_s1']),[act('move',e='crate_b1',slot=-2),act('move',e='crate_b2',slot=4),act('res',s='house_s1'),act('move',e='crate_b3',slot=1)])
add('03-01',[B('B0',-600),B('B1',800)],[O('crate_open','B0',1,300),O('ledger','B1',-2,200,[SH('ledger_s1','Burden',200,req=True,cage='C1'),SH('ledger_s2','Burden',100,opt=True,cage='C1')],pinned=True),O('crate_b','B1',0,200)],[L('L0',['B0'])],[dict(id='C1',link='L0',shards=['ledger_s1','ledger_s2'])],G(beams=['B0','B1'],shards=['ledger_s1']),[act('move',e='crate_open',slot=2),act('res',s='ledger_s1')])
add('03-02',[B('B1',0,[0,1],0)],[O('ledger','B1',-1,200,[SH('ledger_s1','Burden',200,req=True)],pinned=True),O('block','B1',5,200,pinned=True)],[L('L1',['B1'])],[],G(['L1'],shards=['ledger_s1']),[act('res',s='ledger_s1'),act('pivot',b='B1',p=1)])
add('03-03',[B('B0',800),B('B1',200)],[O('crate_a','B0',0,400),O('heavy_box','B1',-2,100,[SH('heavy_box_s1','Burden',300,req=True,cage='C1'),SH('heavy_box_s2','Burden',100,opt=True,cage='C1')],pinned=True),O('crate_b','B1',0,200)],[L('L0',['B0'])],[dict(id='C1',link='L0',shards=['heavy_box_s1','heavy_box_s2'])],G(['L0'],beams=['B1'],shards=['heavy_box_s1']),[act('move',e='crate_a',slot=-2),act('res',s='heavy_box_s1'),act('move',e='crate_b',slot=3)])
add('03-04',[B('B1',600),B('B2',300)],[O('ledger','B1',-2,300,[SH('ledger_s1','Burden',200,req=True)],pinned=True),O('crate_1','B1',0,200)],[L('L1',['B1','B2'])],[],G(['L1'],shards=['ledger_s1','pip_s1']),[act('res',s='ledger_s1'),act('move',e='crate_1',slot=2),act('invite',e='pip',anchor=3),act('res',s='pip_s1')],living=[LIV('pip','B2',200,[3],[SH('pip_s1','Radiant',-300,req=True)])])
add('03-05',[B('B1',-600),B('B2',800),B('B3',1000)],[O('crate_b1','B1',1,300),O('crate_b2','B2',-2,200),O('stone','B3',-2,500,[SH('stone_s1','Release',0,opt=True)],pinned=True)],[],[],G(anyof=(['B1','B2','B3'],2)),[act('move',e='crate_b1',slot=2),act('move',e='crate_b2',slot=-4)],slip=False)
add('03-06',[B('B0',800),B('B1',400),B('B2',300)],[O('crate_a','B0',0,400),O('truth_house','B1',-2,200,[SH('truth_house_s1','Burden',300,req=True,cage='C1'),SH('truth_house_s2','Burden',100,opt=True,cage='C1')],pinned=True),O('crate_b','B1',0,200)],[L('L0',['B0']),L('L1',['B0','B1','B2'])],[dict(id='C1',link='L0',shards=['truth_house_s1','truth_house_s2'])],G(['L1'],shards=['truth_house_s1','pip_s1']),[act('move',e='crate_a',slot=-2),act('res',s='truth_house_s1'),act('move',e='crate_b',slot=3),act('invite',e='pip',anchor=3),act('res',s='pip_s1')],living=[LIV('pip','B2',200,[3],[SH('pip_s1','Radiant',-300,req=True)])])
add('04-01',[B('B1',600)],[O('stone','B1',-2,500,[SH('stone_s1','Release',0,req=True)],pinned=True),O('crate','B1',0,200)],[L('L1',['B1'])],[],G(['L1'],shards=['stone_s1']),[act('res',s='stone_s1'),act('move',e='crate',slot=-3)])
add('04-02',[B('B1',600),B('B2',100)],[O('stone','B1',-3,500,[SH('stone_s1','Release',0,req=True)],pinned=True),O('crate_1','B1',-1,300),O('house','B2',-1,200,[SH('house_s1','Burden',300,req=True),SH('house_s2','Burden',200,opt=True)],pinned=True),O('crate_2','B2',0,200)],[L('L1',['B1','B2'])],[],G(['L1'],shards=['stone_s1','house_s1']),[act('res',s='stone_s1'),act('move',e='crate_1',slot=-2),act('res',s='house_s1'),act('move',e='crate_2',slot=2)])
add('04-03',[B('B1',300),B('B2',-900),B('B3',800)],[O('crate_b3','B3',0,400)],[L('L1',['B1','B2','B3'])],[],G(['L1'],shards=['pip_s1']),[act('invite',e='pip',anchor=3),act('res',s='pip_s1'),act('invite',e='tobin',anchor=3),act('move',e='crate_b3',slot=-2)],living=[LIV('pip','B1',200,[3],[SH('pip_s1','Radiant',-300,req=True)]),LIV('tobin','B2',300,[3])])
add('04-04',[B('B1',-600),B('B2',800),B('B3',1000)],[O('crate_b1','B1',1,300),O('crate_b2','B2',-2,200),O('stone','B3',-2,500,[SH('stone_s1','Release',0,opt=True)],pinned=True)],[],[],G(anyof=(['B1','B2','B3'],2)),[act('move',e='crate_b1',slot=2),act('move',e='crate_b2',slot=-4)],slip=False)
add('04-05',[B('B1',400),B('B2',600)],[O('house','B1',-2,200,[SH('house_s1','Burden',200,req=True),SH('house_s2','Burden',200,opt=True)],pinned=True),O('crate_1','B1',0,400),O('stone','B2',-3,500,[SH('stone_s1','Release',0,req=True)],pinned=True),O('crate_2','B2',-1,300)],[L('L1',['B1','B2'])],[],G(['L1'],shards=['house_s1','stone_s1']),[act('res',s='house_s1'),act('move',e='crate_1',slot=1),act('res',s='stone_s1'),act('move',e='crate_2',slot=-2)])
add('04-06',[B('B0',-600),B('B1',800),B('B2',200),B('B3',300)],[O('counterweight_a','B0',1,300),O('heart_house','B1',-2,200,[SH('heart_house_s1','Burden',200,req=True,cage='C1')],pinned=True),O('heart_stone','B2',-2,500,[SH('heart_stone_s2','Release',0,req=True,cage='C1')],pinned=True),O('crate_b','B2',0,200)],[L('L0',['B0']),L('L1',['B0','B1','B2'])],[dict(id='C1',link='L0',shards=['heart_house_s1','heart_stone_s2'])],G(['L1'],beams=['B3'],shards=['heart_house_s1','heart_stone_s2','pip_s1']),[act('move',e='counterweight_a',slot=2),act('res',s='heart_house_s1'),act('res',s='heart_stone_s2'),act('move',e='crate_b',slot=-1),act('invite',e='pip',anchor=3),act('res',s='pip_s1')],living=[LIV('pip','B3',200,[3],[SH('pip_s1','Radiant',-300,req=True)])])

def check(lv):
    beams={b[0]:dict(fx=b[1],allowed=b[2],pivot=b[3]) for b in lv['beams']}
    objs={o['id']:dict(o) for o in lv['objects']}
    livs={l['id']:dict(l) for l in lv['living']}
    links={l['id']:l for l in lv['links']}
    shards={}
    for o in objs.values():
        for s in o['shards']: shards[s['id']]=(o['id'],s)
    for l in livs.values():
        for s in l['shards']: shards[s['id']]=(l['id'],s)
    slots={oid:o['start'] for oid,o in objs.items()}
    anchors={lid:l['startAnchor'] for lid,l in livs.items()}
    revealed=set(); opened=set()
    def mass(oid):
        base=objs[oid]['mass'] if oid in objs else livs[oid]['base']
        owned=[shards[sid][1] for sid in revealed if shards[sid][0]==oid]
        if any(s['type']=='Release' for s in owned): return 0
        m=base+sum(s['delta'] for s in owned if s['type'] in ('Burden','Radiant'))
        lift=objs[oid]['canLift'] if oid in objs else True
        return max(-300,min(1200,m)) if lift else max(0,min(1200,m))
    def bres(bid):
        b=beams[bid]; t=b['fx']
        for oid,o in objs.items():
            if o['beam']==bid: t+=mass(oid)*(slots[oid]-b['pivot'])
        for lid,l in livs.items():
            if l['beam']==bid and anchors[lid] is not None: t+=mass(lid)*(anchors[lid]-b['pivot'])
        return t, abs(t)<=50
    def lactive(lid): return all(bres(b)[1] for b in links[lid]['beamIds'])
    def occ(bid,slot,ignore=None):
        return any(o['beam']==bid and slots[oid]==slot for oid,o in objs.items() if oid!=ignore) or any(l['beam']==bid and anchors[lid]==slot for lid,l in livs.items())
    def upd():
        for c in lv['cages']:
            if lactive(c['link']): opened.add(c['id'])
    upd()
    for a,kw in lv['sol']:
        if a=='res':
            sid=kw['s']; owner,s=shards[sid]
            if s.get('cage') and s['cage'] not in opened: return f"caged {sid} before {s['cage']}"
            if sid in revealed: return f"duplicate reveal {sid}"
            revealed.add(sid)
        elif a=='move':
            e=kw['e']; to=kw['slot']; o=objs[e]
            if o['pinned']: return f"moved pinned {e}"
            if to not in o['allowed'] or not (-6<=to<=6) or occ(o['beam'],to,ignore=e): return f"bad move {e}->{to}"
            slots[e]=to
        elif a=='pivot':
            b=kw['b']; p=kw['p']
            if p not in beams[b]['allowed']: return f"bad pivot {b}->{p}"
            beams[b]['pivot']=p
        elif a=='invite':
            e=kw['e']; an=kw['anchor']; l=livs[e]
            if an is not None and (an not in l['anchorSlots'] or occ(l['beam'],an)): return f"bad invite {e}->{an}"
            anchors[e]=an
        upd()
    g=lv['goals']; bad=[]
    for lid in g['links']:
        if not lactive(lid): bad.append(f"link {lid} inactive")
    for bid in g['beams']:
        if not bres(bid)[1]: bad.append(f"beam {bid} T={bres(bid)[0]}")
    for sid in g['shards']:
        if sid not in revealed: bad.append(f"shard {sid} unrevealed")
    if g['anyof']:
        bs,cnt=g['anyof']; got=sum(1 for b in bs if bres(b)[1])
        if got<cnt: bad.append(f"anyof got {got}/{cnt}")
    torques={b:f"{bres(b)[0]}" for b in beams}
    return None if not bad else "; ".join(bad)+f" torques={torques}"

fails=[]
for lv in LEVELS:
    r=check(lv)
    if r: fails.append((lv['id'],r))
print('levels checked:',len(LEVELS))
for f in fails: print('FAIL',f)
if not fails: print('ALL 24 CANONICAL SOLUTIONS BALANCE')
