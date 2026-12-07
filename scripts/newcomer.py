import json, statistics, collections
TAO_EUR=145.72
S={k:json.load(open(f'snap_{k}_2026-12-06.json')) for k in ['now','m3d','m7d','m14d']}
BL=7200
def stats_for(n):
    now=S['now']['subnets'].get(str(n)) 
    if not now: return None
    blk=now['block']; tempo=now['tempo']; tpd=7200/(tempo+1)
    N=len(now['hk']); vp=now['vp']
    miners=[i for i in range(N) if not vp[i]]
    conv=lambda e: e*tpd*now['price']*TAO_EUR
    ems=[now['em'][i] for i in miners]
    earn=[e for e in ems if e>0]
    medE=statistics.median(earn) if earn else 0
    tot=sum(ems)
    # age buckets
    bk=[(0,3),(3,7),(7,14),(14,30),(30,90),(90,10**6)]
    buckets={}
    for lo,hi in bk:
        idx=[i for i in miners if lo*BL<=blk-now['reg'][i]<hi*BL]
        e=[now['em'][i] for i in idx]
        pos=[x for x in e if x>0]
        buckets[f'{lo}-{hi if hi<10**5 else "inf"}d']=dict(n=len(idx),earning_share=(len(pos)/len(idx) if idx else None),
            median_eur_day=(conv(statistics.median(e)) if e else None),mean_eur_day=(conv(sum(e)/len(e)) if e else None),
            med_vs_subnet_median=(statistics.median(e)/medE if e and medE>0 else None))
    # emission share by age
    new14=[i for i in miners if blk-now['reg'][i]<14*BL]
    share_new14=sum(now['em'][i] for i in new14)/tot if tot>0 else None
    # cohorts
    coh={}
    nowhk={h:i for i,h in enumerate(now['hk'])}
    for k in ['m7d','m14d']:
        sn=S[k]['subnets'].get(str(n))
        if not sn: continue
        b0=sn['block']
        cohort=[i for i in range(len(sn['hk'])) if not sn['vp'][i] and b0-sn['reg'][i]<7*BL]
        if not cohort: coh[k]=dict(n=0); continue
        surv=0; earn_now=0; ge_med=0; earn_then=0
        for i in cohort:
            h=sn['hk'][i]
            if sn['em'][i]>0: earn_then+=1
            j=nowhk.get(h)
            if j is not None:
                surv+=1
                e=now['em'][j]
                if e>0: earn_now+=1
                if medE>0 and e>=medE: ge_med+=1
        coh[k]=dict(n=len(cohort),survived=surv/len(cohort),earning_then=earn_then/len(cohort),earning_now_of_cohort=earn_now/len(cohort),reached_median_of_cohort=ge_med/len(cohort))
    # concentration
    ms=sorted(ems,reverse=True)
    top=lambda k: sum(ms[:k])/tot if tot>0 else None
    e_ck=collections.defaultdict(float)
    for i in miners: e_ck[now['ck'][i]]+=now['em'][i]
    cks=sorted(e_ck.values(),reverse=True)
    # fraction of total emission (incl. validators) irrelevant
    ck10=sum(cks[:10])/tot if tot>0 else None
    # median age of top-20 earners
    t20=sorted(miners,key=lambda i:-now['em'][i])[:20]
    age_top20=statistics.median([(blk-now['reg'][i])/BL for i in t20]) if t20 else None
    # regs per day (immune-based) 
    regs_7d=len([i for i in miners if blk-now['reg'][i]<7*BL])
    return dict(netuid=n,miners=len(miners),earning=len(earn),median_earning_eur_day=conv(medE),
        top10_share=top(10),top20_share=top(20),top10_coldkey_share=ck10,unique_coldkeys=len(e_ck),
        buckets=buckets,share_emission_new14=share_new14,n_new14=len(new14),regs_last7d=regs_7d,
        cohorts=coh,median_age_days_top20=age_top20,pool_tao_day=tot*tpd*now['price'])
out={}
for n in S['now']['subnets']:
    r=stats_for(int(n)); 
    if r: out[n]=r
json.dump(out,open('newcomer_metrics_2026-12-06.json','w'),indent=1)
names={m['netuid']:m['subnet_name'] for m in json.load(open('taostats_subnet_meta_2026-12-06.json'))}
rows=[r for r in out.values() if r['pool_tao_day']>2 and r['earning']>=10]
rows.sort(key=lambda r:-r['pool_tao_day'])
print("net name pool earn | med€/d | top10 top20 | new<14d: n share_em | new0-7d earn% medratio | 7-14d earn% medratio | coh(m7d): n surv earnNow reachMed | coh(m14d) surv earnNow reachMed | age_top20")
def f(x,p=2): return '-' if x is None else f"{x:.{p}f}"
for r in rows:
    b=r['buckets']; a=[b['0-3d'],b['3-7d']]; 
    n07=a[0]['n']+a[1]['n']
    def mr(k): 
        x=b[k]; return f"{f(x['earning_share'])}/{f(x['med_vs_subnet_median'])}"
    c7=r['cohorts'].get('m7d',{}); c14=r['cohorts'].get('m14d',{})
    print(r['netuid'],names.get(int(r['netuid']),'')[:12],f(r['pool_tao_day'],1),r['earning'],'|',f(r['median_earning_eur_day']),'|',f(r['top10_share']),f(r['top20_share']),'|',r['n_new14'],f(r['share_emission_new14']),'|',mr('0-3d'),mr('3-7d'),'|',mr('7-14d'),'|',c7.get('n'),f(c7.get('survived')),f(c7.get('earning_now_of_cohort')),f(c7.get('reached_median_of_cohort')),'|',c14.get('n'),f(c14.get('survived')),f(c14.get('earning_now_of_cohort')),f(c14.get('reached_median_of_cohort')),'|',f(r['median_age_days_top20'],0))
