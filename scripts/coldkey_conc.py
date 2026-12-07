import bittensor as bt, json, collections
s=bt.Subtensor(network='finney')
m=s.get_all_metagraphs_info()
f=lambda b: float(b.tao) if hasattr(b,'tao') else float(b)
out={}
for x in m:
    n=x.netuid
    if n==0: continue
    vp=list(x.validator_permit); em=[f(e) for e in x.emission]
    ck=list(x.coldkeys); N=x.num_uids
    miners=[i for i in range(N) if not vp[i]]
    tot=sum(em[i] for i in miners)
    c=collections.Counter(ck[i] for i in miners)
    e=collections.defaultdict(float)
    for i in miners: e[ck[i]]+=em[i]
    top=sorted(e.items(),key=lambda kv:-kv[1])
    ownerck=str(x.owner_coldkey)
    out[n]=dict(name=x.name,unique_coldkeys=len(c),top1_ck_uids=max(c.values()) if c else 0,
      top1_ck_emission_share=(top[0][1]/tot if tot>0 else None),
      top5_ck_emission_share=(sum(v for _,v in top[:5])/tot if tot>0 else None),
      owner_ck_emission_share=(e.get(ownerck,0)/tot if tot>0 else None),
      owner_ck_uids=c.get(ownerck,0),
      top3_ck_uids=sorted(c.values(),reverse=True)[:3])
json.dump(out,open('coldkey_concentration_2026-12-06.json','w'),indent=1)
for n in [24,101,83,33,79,13,22,5,28,7,32,67,50,62,61,92,45,105,41,123,58,53]:
    r=out[n]; print(n,r['name'][:12],'uniqCK',r['unique_coldkeys'],'topCK uids',r['top3_ck_uids'],'top1 em',None if r['top1_ck_emission_share'] is None else round(r['top1_ck_emission_share'],2),'top5',None if r['top5_ck_emission_share'] is None else round(r['top5_ck_emission_share'],2),'owner em',None if r['owner_ck_emission_share'] is None else round(r['owner_ck_emission_share'],2))
